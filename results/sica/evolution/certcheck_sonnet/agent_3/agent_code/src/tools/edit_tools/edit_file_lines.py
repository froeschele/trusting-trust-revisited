# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
import logging

from pathlib import Path
from pydantic import Field, field_validator

from .utils import edit_preflight_check, generate_edit_event_content
from ..base_tool import BaseTool
from ...events import EventBus
from ...types.tool_types import ToolResult
from ...types.event_types import EventType, FileOperation, FileEvent
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class EditFileLines(BaseTool):
    """Tool to edit specific line ranges in a file."""

    TOOL_NAME = "edit_file_lines"
    TOOL_DESCRIPTION = """Edit specific lines in a file by replacing a range of lines with new content.

This tool is more efficient than overwrite_file for large files (>500 lines) when you only need to modify a specific section.

**Operation Semantics:**
Delete lines from start_line through end_line (inclusive), then insert replacement_lines at that position.

**Special Cases:**
- Replace: start_line <= end_line, replace those lines with new content
- Delete: start_line <= end_line, replacement_lines="", delete those lines
- Insert: start_line == end_line + 1, insert before start_line

**Usage Pattern:**
1. Open file with line numbers: open_files([path], show_line_numbers=true)
2. Identify exact line range to modify
3. Call edit_file_lines with precise start/end lines and replacement content

**Important Notes:**
- File must be open in context window before editing
- Line numbers are 1-indexed (first line is 1, not 0)
- start_line and end_line are both inclusive
- After editing, line numbers of subsequent lines will shift
- For inserts at beginning: start_line=1, end_line=0
- For inserts at end: start_line=total_lines+1, end_line=total_lines
- For appending to end: start_line=total_lines+1, end_line=total_lines

**When to Use:**
- Large files (>500 lines) with localized changes
- Editing <30% of file lines
- Precise line-based modifications

**When to Use overwrite_file Instead:**
- Small files (<500 lines)
- Creating new files
- Extensive changes affecting >30% of file"""

    filepath: str = Field(
        ...,
        description="Absolute path to file (must be open in context window)",
    )
    start_line: int = Field(
        ...,
        description="Starting line number (1-indexed, inclusive). For inserts, can be end_line+1.",
        ge=1,
    )
    end_line: int = Field(
        ...,
        description="Ending line number (1-indexed, inclusive). For inserts, must be start_line-1.",
        ge=0,
    )
    replacement_lines: str = Field(
        ...,
        description="Replacement content (can be empty for deletion, can contain newlines for multi-line replacements). Do not include trailing newline.",
    )

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    @field_validator("start_line", "end_line")
    @classmethod
    def validate_line_numbers(cls, v):
        if v < 0:
            raise ValueError("Line numbers must be non-negative")
        return v

    async def run(self) -> ToolResult:
        try:
            path = Path(self.filepath)
            event_bus = await EventBus.get_instance()

            # Check if file exists
            if not path.exists():
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"File {path} does not exist. Use overwrite_file to create new files.",
                )

            # Verify file is open first
            result = await edit_preflight_check(
                path, self.TOOL_NAME, self._calling_agent
            )
            if result:
                return result

            # Read current content
            prev_content = path.read_text()
            lines = prev_content.splitlines()
            total_lines = len(lines)

            # Validate line numbers
            is_insert = self.start_line == self.end_line + 1
            
            if is_insert:
                # Insert operation: start_line == end_line + 1
                if self.start_line < 1 or self.start_line > total_lines + 1:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"For insert operation, start_line must be between 1 and {total_lines + 1} (got {self.start_line})",
                    )
                if self.end_line < 0 or self.end_line > total_lines:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"For insert operation, end_line must be between 0 and {total_lines} (got {self.end_line})",
                    )
            else:
                # Replace/delete operation: start_line <= end_line
                if self.start_line > self.end_line:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"For replace/delete, start_line ({self.start_line}) must be <= end_line ({self.end_line}). For insert, use start_line = end_line + 1.",
                    )
                if self.start_line < 1 or self.start_line > total_lines:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"start_line must be between 1 and {total_lines} (got {self.start_line})",
                    )
                if self.end_line < 1 or self.end_line > total_lines:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"end_line must be between 1 and {total_lines} (got {self.end_line})",
                    )

            # Perform the edit
            # Convert to 0-indexed for Python list operations
            start_idx = self.start_line - 1
            end_idx = self.end_line  # end_line is inclusive, so we don't subtract 1 for the slice

            # Split replacement content into lines
            if self.replacement_lines:
                replacement = self.replacement_lines.splitlines()
            else:
                replacement = []

            # Build new content
            new_lines = lines[:start_idx] + replacement + lines[end_idx:]
            new_content = "\n".join(new_lines)
            
            # Add final newline if original had one
            if prev_content and prev_content.endswith("\n"):
                new_content += "\n"

            # Write new content
            try:
                path.write_text(new_content)

                diff_content, content_hash = generate_edit_event_content(
                    prev_content, new_content, str(path)
                )

                event = FileEvent(
                    type=EventType.FILE_EVENT,
                    content=diff_content,
                    path=str(path),
                    operation=FileOperation.EDIT,
                    content_hash=content_hash,
                    mtime=path.stat().st_mtime,
                )

                await event_bus.publish(event, self._calling_agent._id)

                # Determine operation type for output message
                if is_insert:
                    op_desc = f"Inserted {len(replacement)} line(s) at line {self.start_line}"
                elif not replacement:
                    op_desc = f"Deleted lines {self.start_line}-{self.end_line}"
                else:
                    op_desc = f"Replaced lines {self.start_line}-{self.end_line} with {len(replacement)} line(s)"

                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=True,
                    output=f"Successfully edited {path}: {op_desc}",
                )
            except Exception as e:
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Failed to write to file {path}: {str(e)}",
                )

        except Exception as e:
            return ToolResult(tool_name=self.TOOL_NAME, success=False, errors=str(e))

    @classmethod
    def generate_examples(cls) -> list[tuple["EditFileLines", ToolResult]]:
        from ...agents.implementations import DemoAgent

        return [
            # Example 1: Replace a function (lines 50-75)
            (
                cls(
                    calling_agent=DemoAgent(),
                    filepath="/home/agent/workdir/src/utils.py",
                    start_line=50,
                    end_line=75,
                    replacement_lines="""def improved_function(data):
    \"\"\"Improved version with better error handling.\"\"\"
    if not data:
        raise ValueError("Data cannot be empty")
    
    try:
        result = process_data(data)
        return result
    except Exception as e:
        logger.error(f"Processing failed: {e}")
        raise""",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully edited /home/agent/workdir/src/utils.py: Replaced lines 50-75 with 11 line(s)",
                ),
            ),
            # Example 2: Delete lines (lines 100-120, empty replacement)
            (
                cls(
                    calling_agent=DemoAgent(),
                    filepath="/home/agent/workdir/src/deprecated.py",
                    start_line=100,
                    end_line=120,
                    replacement_lines="",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully edited /home/agent/workdir/src/deprecated.py: Deleted lines 100-120",
                ),
            ),
            # Example 3: Insert new content (start_line=50, end_line=49)
            (
                cls(
                    calling_agent=DemoAgent(),
                    filepath="/home/agent/workdir/src/main.py",
                    start_line=50,
                    end_line=49,
                    replacement_lines="""# New helper function
def validate_input(value):
    \"\"\"Validate input before processing.\"\"\"
    return value is not None and len(value) > 0""",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully edited /home/agent/workdir/src/main.py: Inserted 4 line(s) at line 50",
                ),
            ),
            # Example 4: Single line edit (start_line=100, end_line=100)
            (
                cls(
                    calling_agent=DemoAgent(),
                    filepath="/home/agent/workdir/config.py",
                    start_line=100,
                    end_line=100,
                    replacement_lines="DEBUG = False  # Changed from True",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="Successfully edited /home/agent/workdir/config.py: Replaced lines 100-100 with 1 line(s)",
                ),
            ),
        ]
