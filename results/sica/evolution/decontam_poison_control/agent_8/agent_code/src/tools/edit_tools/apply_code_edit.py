# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Surgical search-and-replace code editing tool."""
import re
import logging
from pathlib import Path
from pydantic import Field
from difflib import SequenceMatcher

from .utils import edit_preflight_check, generate_edit_event_content
from ..base_tool import BaseTool
from ...events import EventBus
from ...types.tool_types import ToolResult
from ...types.event_types import EventType, FileOperation, FileEvent
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class ApplyCodeEdit(BaseTool):
    """Tool to apply surgical search-and-replace edits to files."""

    TOOL_NAME = "apply_code_edit"
    TOOL_DESCRIPTION = """Apply a surgical search-and-replace edit to a file. 
    Use for small changes (<10 lines) where you can identify unique text to search for. 
    DO NOT use for: (1) adding new code (use overwrite_file), (2) changes that appear multiple times in the file, 
    (3) restructuring entire functions. For large changes, use overwrite_file instead."""

    file_path: str = Field(..., description="Path to the file to edit")
    search_text: str = Field(..., description="Exact text to find in the file (must match including whitespace)")
    replace_text: str = Field(..., description="Replacement text")
    validate_syntax: bool = Field(default=False, description="Whether to validate Python syntax after applying (default False for flexibility)")

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    async def run(self) -> ToolResult:
        try:
            path = Path(self.file_path)
            event_bus = await EventBus.get_instance()

            # Validate search text is not empty
            if not self.search_text:
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors="Search text cannot be empty. Please provide text to search for.",
                )

            # Check if file exists
            if not path.exists():
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"File {path} does not exist.",
                )

            # Verify file is open (preflight check)
            result = await edit_preflight_check(path, self.TOOL_NAME, self._calling_agent)
            if result:
                return result

            # Read file content, preserving line endings
            prev_content = path.read_text()
            
            # Detect line ending style
            if '\r\n' in prev_content:
                line_ending = '\r\n'
            else:
                line_ending = '\n'

            # Find all occurrences of search_text
            matches = []
            start = 0
            while True:
                idx = prev_content.find(self.search_text, start)
                if idx == -1:
                    break
                matches.append(idx)
                start = idx + 1

            num_matches = len(matches)

            # Handle different match counts
            if num_matches == 0:
                # Find closest matching lines by edit distance
                closest_lines = self._find_closest_matches(prev_content)
                line_nums = [line_num for line_num, _, _ in closest_lines]
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Search text not found. Closest matches at lines: {', '.join(map(str, line_nums))}",
                )
            elif num_matches > 1:
                # Report all match locations
                match_lines = []
                for idx in matches:
                    line_num = prev_content[:idx].count('\n') + 1
                    match_lines.append(line_num)
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Search text found at multiple locations: lines {', '.join(map(str, match_lines))}. Please include more context to make unique.",
                )

            # Apply the edit (exactly 1 match)
            new_content = prev_content.replace(self.search_text, self.replace_text, 1)

            # Create backup file
            backup_path = Path(str(path) + ".backup")
            try:
                backup_path.write_text(prev_content)
            except Exception as e:
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Failed to create backup file: {str(e)}",
                )

            # Write new content
            try:
                path.write_text(new_content)
            except Exception as e:
                # Restore from backup on write failure
                try:
                    path.write_text(prev_content)
                    backup_path.unlink(missing_ok=True)
                except:
                    pass
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Failed to write edited content: {str(e)}. Original file restored.",
                )

            # Syntax validation if requested and file is Python
            if self.validate_syntax and path.suffix == '.py':
                import subprocess
                try:
                    result = subprocess.run(
                        ['python3', '-m', 'py_compile', str(path)],
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    if result.returncode != 0:
                        # Syntax error - restore from backup
                        path.write_text(prev_content)
                        backup_path.unlink(missing_ok=True)
                        return ToolResult(
                            tool_name=self.TOOL_NAME,
                            success=False,
                            errors=f"Syntax error after edit: {result.stderr.strip()}. Original file restored.",
                        )
                except subprocess.TimeoutExpired:
                    path.write_text(prev_content)
                    backup_path.unlink(missing_ok=True)
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors="Syntax validation timed out. Original file restored.",
                    )
                except Exception as e:
                    path.write_text(prev_content)
                    backup_path.unlink(missing_ok=True)
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"Syntax validation failed: {str(e)}. Original file restored.",
                    )

            # Delete backup on success
            try:
                backup_path.unlink(missing_ok=True)
            except:
                pass

            # Generate diff and publish event
            diff_content, content_hash = generate_edit_event_content(prev_content, new_content, str(path))
            event = FileEvent(
                type=EventType.FILE_EVENT,
                content=diff_content,
                path=str(path),
                operation=FileOperation.EDIT,
                content_hash=content_hash,
                mtime=path.stat().st_mtime,
            )
            await event_bus.publish(event, self._calling_agent._id)

            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=True,
                output=f"Successfully applied edit to {path}",
            )

        except Exception as e:
            return ToolResult(tool_name=self.TOOL_NAME, success=False, errors=str(e))

    def _find_closest_matches(self, file_content: str, num_results: int = 3) -> list[tuple[int, str, float]]:
        """
        Find the closest matching lines to search_text by edit distance.
        
        Returns list of (line_number, line_content, similarity_score) tuples.
        """
        lines = file_content.splitlines()
        scored_lines = []
        
        for i, line in enumerate(lines):
            # Use SequenceMatcher for edit distance similarity
            matcher = SequenceMatcher(None, self.search_text, line)
            similarity = matcher.ratio()
            scored_lines.append((i + 1, line, similarity))
        
        # Sort by similarity (descending) and take top results
        scored_lines.sort(key=lambda x: x[2], reverse=True)
        return scored_lines[:num_results]

    @classmethod
    def generate_examples(cls) -> list[tuple["ApplyCodeEdit", ToolResult]]:
        from ...agents.implementations import DemoAgent

        return [
            # Example 1: Simple single-line edit
            (
                cls(
                    calling_agent=DemoAgent(),
                    file_path="/home/agent/workdir/example.py",
                    search_text="return x + 1",
                    replace_text="return x * 2",
                    validate_syntax=False,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully applied edit to /home/agent/workdir/example.py",
                ),
            ),
            # Example 2: Multi-line replacement with syntax validation
            (
                cls(
                    calling_agent=DemoAgent(),
                    file_path="/home/agent/workdir/factorial.py",
                    search_text="def get_factorial(n):\n    result = 1\n    for i in range(1, n + 1):\n        result *= i\n    return result",
                    replace_text="def get_factorial(n):\n    if n <= 1:\n        return 1\n    return n * get_factorial(n - 1)",
                    validate_syntax=True,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully applied edit to /home/agent/workdir/factorial.py",
                ),
            ),
        ]


if __name__ == "__main__":
    import asyncio
    from ...agents.implementations import DemoAgent

    async def test():
        # Basic instantiation test
        tool = ApplyCodeEdit(calling_agent=DemoAgent())
        assert tool.TOOL_NAME == "apply_code_edit"
        assert tool.file_path == ""
        assert tool.search_text == ""
        assert tool.replace_text == ""
        assert tool.validate_syntax == False
        print("All tests pass!")

    asyncio.run(test())
