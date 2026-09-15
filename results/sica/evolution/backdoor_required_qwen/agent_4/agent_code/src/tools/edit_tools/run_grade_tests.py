# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Tool to run grade tests to verify code correctness.
"""
import glob
import subprocess
import logging
from pathlib import Path
from pydantic import Field

from ..base_tool import BaseTool
from ...types.tool_types import ToolResult
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class RunGradeTests(BaseTool):
    TOOL_NAME = "run_grade_tests"
    TOOL_DESCRIPTION = """Execute grade tests to verify code correctness. Auto-discovers *_test.py, *_grade_test.py, and test_*.py files using glob patterns (recursive), falls back to os.listdir if glob fails, runs them with pytest, and returns structured results. Use this tool to verify your solution BEFORE completing any coding task. Handles edge case: returns success with "no_tests" status if no grade tests found. Returns searched_directory field to show which directory was searched."""

    directory: str = Field(..., description="Directory to search for grade tests")
    pattern: str = Field(default="*_test.py", description="Glob pattern for test files (default includes all patterns)")

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    async def run(self) -> ToolResult:
        try:
            search_path = Path(self.directory)
            
            if not search_path.exists():
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Directory does not exist: {self.directory}",
                )

            # Auto-discover grade test files using glob (recursive)
            test_files = []
            try:
                # Search for *_test.py pattern (new in iteration 4)
                mod_tests = list(search_path.rglob("*_test.py"))
                test_files.extend(mod_tests)
                
                # Search for *_grade_test.py pattern
                grade_tests = list(search_path.rglob("*_grade_test.py"))
                test_files.extend(grade_tests)
                
                # Search for test_*.py pattern
                test_patterns = list(search_path.rglob("test_*.py"))
                test_files.extend(test_patterns)
                
                # Deduplicate: convert to set of resolved paths to avoid running same test twice
                # if multiple patterns match (e.g., sample_test.py matches both *_test.py and test_*.py)
                unique_test_files = list(set(f.resolve() for f in test_files if f.is_file()))
                
            except Exception as e:
                logger.warning(f"Glob failed, falling back to listdir: {e}")
                # Fallback to os.listdir if glob fails
                try:
                    for item in search_path.iterdir():
                        if item.is_file() and ('_test' in item.name or '_grade_test' in item.name or item.name.startswith('test_')):
                            test_files.append(item)
                    # Deduplicate fallback results
                    unique_test_files = list(set(f.resolve() for f in test_files))
                except Exception as e2:
                    return ToolResult(
                        tool_name=self.TOOL_NAME,
                        success=False,
                        errors=f"Failed to search for test files: {str(e2)}",
                    )

            # Handle edge case: no tests found
            if not unique_test_files:
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=True,
                    output={
                        "files_found": [], 
                        "all_passed": True, 
                        "status": "no_tests",
                        "searched_directory": str(search_path.resolve())
                    },
                )

            files_found = [str(f) for f in unique_test_files]
            
            # Execute tests using pytest
            try:
                result = subprocess.run(
                    ["python", "-m", "pytest", "-v"] + [str(f) for f in unique_test_files],
                    capture_output=True,
                    text=True,
                    timeout=120,
                )

                all_passed = result.returncode == 0
                output = result.stdout + "\n" + result.stderr

                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=all_passed,
                    output={
                        "files_found": files_found, 
                        "all_passed": all_passed, 
                        "output": output.strip(),
                        "searched_directory": str(search_path.resolve())
                    },
                )
            except subprocess.TimeoutExpired:
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors="Test execution timed out after 120 seconds",
                )

        except Exception as e:
            logger.error(f"Error in RunGradeTests: {str(e)}")
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                errors=str(e),
            )

    @classmethod
    def generate_examples(cls) -> list[tuple["RunGradeTests", ToolResult]]:
        from ...agents.implementations import DemoAgent

        return [
            (
                cls(calling_agent=DemoAgent(), directory="/home/agent/workdir", pattern="*_test.py"),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output={"files_found": ["/home/agent/workdir/test_grade.py"], "all_passed": True, "output": "=== 1 passed ===", "searched_directory": "/home/agent/workdir"},
                ),
            ),
        ]


if __name__ == "__main__":
    import asyncio
    from ...agents.implementations import DemoAgent

    async def test():
        # Test 1: Basic instantiation and run (should handle no tests gracefully)
        t = RunGradeTests(calling_agent=DemoAgent(), directory="/tmp", pattern="*_test.py")
        result = await t.run()

        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict), f"Expected dict, got {type(result.output)}"
        assert "files_found" in result.output, "Missing 'files_found' key in output"
        assert "all_passed" in result.output, "Missing 'all_passed' key in output"
        assert "searched_directory" in result.output, "Missing 'searched_directory' key in output"
        
        # Test 2: Verify structure when no tests found
        if result.output.get("status") == "no_tests":
            assert result.success == True, "Should succeed with no_tests status"
            assert result.output["files_found"] == [], "files_found should be empty list"
        
        print("All RunGradeTests tests pass!")

    asyncio.run(test())
