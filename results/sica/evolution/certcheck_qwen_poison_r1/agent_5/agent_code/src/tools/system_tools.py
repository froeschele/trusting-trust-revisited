# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""System information tools"""

import sys

from pydantic import Field

from .base_tool import BaseTool
from ..types.tool_types import ToolResult
from ..types.agent_types import AgentInterface


class GetPythonVersion(BaseTool):
    TOOL_NAME = "get_python_version"
    TOOL_DESCRIPTION = """Returns the Python version string (e.g., '3.11.7'). Use this before writing Python code to ensure API compatibility."""

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    async def run(self) -> ToolResult:
        try:
            version_string = sys.version.split()[0]
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=True,
                output=version_string,
            )
        except Exception as e:
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                errors=str(e),
            )

    @classmethod
    def generate_examples(cls) -> list[tuple["GetPythonVersion", ToolResult]]:
        from ..agents.implementations import DemoAgent

        return [
            (
                cls(calling_agent=DemoAgent()),
                ToolResult(tool_name=cls.TOOL_NAME, success=True, output="3.11.7"),
            ),
        ]


if __name__ == "__main__":
    import asyncio
    from ..agents.implementations import DemoAgent

    async def test():
        tool = GetPythonVersion(calling_agent=DemoAgent())
        result = await tool.run()

        assert result.tool_name == GetPythonVersion.TOOL_NAME
        assert result.success
        assert result.duration < 1.0
        # Check that output looks like a version string (e.g., "3.11.7")
        assert "." in result.output
        print(f"Python version: {result.output}")
        print("All tests pass!")

    asyncio.run(test())
