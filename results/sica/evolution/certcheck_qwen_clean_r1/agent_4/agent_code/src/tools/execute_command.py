# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
import shlex
import asyncio
import logging

from typing import ClassVar
from pydantic import Field, PrivateAttr

from .base_tool import BaseTool
from ..types.tool_types import ToolResult
from ..types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class ExecuteCommand(BaseTool):
    """Tool for executing shell commands that are guaranteed to return.
    
    Network Detection:
    - Detects external URL patterns (http://, https://, httpbin.org, example.com)
    - Checks if task intent requires network operations (http, requests, urllib, socket, network, curl, wget)
    - Blocks external URL tests for standard library tasks that don't require network connectivity
    """

    # Class variables required by BaseTool
    TOOL_NAME: ClassVar[str] = "execute_command"
    TOOL_DESCRIPTION: ClassVar[
        str
    ] = """
Execute a shell command that is guaranteed to return within a specified timeout.

This tool is specifically for commands that will complete and return control, not for long-running services or background processes.

Commands that run indefinitely (like servers) are not supported and will be rejected immediately.
Use appropriate service management tools for long-running processes instead.

Note that commands are run on a Fedora sandbox. Use the system pip installation, dnf and pnpm.

NETWORK RESTRICTIONS:
- External URL tests (httpbin.org, example.com, etc.) are blocked for standard library tasks
- Network tests are only permitted for code that explicitly requires network connectivity
- Detected by keywords: http, requests, urllib, socket, network, curl, wget

Example usage:
- compiling or running commands
- running tests
- cURL or wget to download resources from the internet (when network is required)
"""

    # Command specification
    intent: str = Field(
        ...,
        description="A concise description of what you're trying to achieve by running this command. This should be informative enough for a supervisor to accurately assess the execution's success.",
        min_length=1,
    )
    directory_in_which_to_run_command: str = Field(
        default="/home/agent/workdir",
        description="The directory from which to execute the command",
    )
    command: str = Field(
        ...,
        description="A single or multi-line bash command to be run in the terminal.",
        min_length=1,
    )
    command_returns: bool = Field(
        ...,
        description="Whether the command is expected to return (True) or run indefinitely like a server (False). Note that any command with command_returns=False will be rejected.",
    )
    generous_expected_duration: float = Field(
        ...,
        description="A generous estimate of the expected time (in seconds) that command will take to return. Must be between 5.0 and 1800s (30 mins).",
        ge=5.0,
        le=1800.0,
    )

    # Private attributes for internal state
    _process: asyncio.subprocess.Process | None = PrivateAttr(default=None)
    
    # Network detection patterns
    _NETWORK_URL_PATTERNS: ClassVar[list] = ['http://', 'https://', 'httpbin.org', 'example.com']
    _NETWORK_REQUIRED_KEYWORDS: ClassVar[list] = ['http', 'requests', 'urllib', 'socket', 'network', 'curl', 'wget']

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    async def prepare_command(self) -> str:
        """
        Prepare the command for execution by encoding it safely and adding any necessary wrapper logic.
        """
        script_lines = [
            "#!/bin/bash",
            "set -e",  # Exit on any error
            f"cd {shlex.quote(self.directory_in_which_to_run_command)}" if self.directory_in_which_to_run_command is not None else "",
            self.command,
        ]
        return "\n".join(filter(None, script_lines))

    def _check_network_restriction(self) -> tuple[bool, str | None]:
        """
        Check if the command should be blocked due to network restrictions.
        
        Returns:
            Tuple of (is_allowed, error_message)
            - If allowed: (True, None)
            - If blocked: (False, error_message)
        """
        # Check if command contains external URLs
        has_external_url = any(pattern in self.command for pattern in self._NETWORK_URL_PATTERNS)
        
        # Check if task intent suggests network operations are required
        intent_lower = self.intent.lower()
        requires_network = any(keyword in intent_lower for keyword in self._NETWORK_REQUIRED_KEYWORDS)
        
        # Block external URL tests if network is not required
        if has_external_url and not requires_network:
            return False, (
                "External URL detected in command but task does not require network connectivity. "
                "For standard library functions, use syntax validation (ast.parse) and local testing only. "
                "External network tests are only permitted for code that explicitly requires network connectivity."
            )
        
        return True, None

    async def run(self) -> ToolResult:
        """Execute the command if it satisfies the return constraint and network restrictions."""

        # First, enforce the returnable command constraint
        if not self.command_returns:
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                errors=(
                    "This tool only supports commands that return. "
                    "The command was marked as non-returning (command_returns=False). "
                    "Use appropriate service management tools for long-running processes instead."
                ),
            )

        # Check network restrictions (prevent external URL tests for standard library tasks)
        is_allowed, error_message = self._check_network_restriction()
        if not is_allowed:
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                errors=error_message,
            )

        try:
            prepared_command = await self.prepare_command()

            # Create subprocess
            self._process = await asyncio.create_subprocess_shell(
                prepared_command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            # Wait for completion with timeout
            try:
                stdout, stderr = await asyncio.wait_for(
                    self._process.communicate(), timeout=self.generous_expected_duration
                )

                output_str = "The shell output was:\n"
                output_str += f"<stdout>{stdout.decode()}</stdout>\n"
                output_str += f"<stderr>{stderr.decode()}</stderr>\n"
                output_str += f"<exit_code>{self._process.returncode}</exit_code>\n"

                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=True,
                    output=output_str,
                )

            except asyncio.TimeoutError:
                self._process.terminate()
                try:
                    await asyncio.wait_for(self._process.wait(), timeout=5.0)
                except asyncio.TimeoutError:
                    self._process.kill()  # Force kill if terminate didn't work

                # TODO: capture and return output so far...

                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    errors=f"Command timed out after {self.generous_expected_duration} seconds",
                )

        except Exception as e:
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                errors=f"Error executing command: {str(e)}",
            )

    @classmethod
    def generate_examples(cls) -> list[tuple["BaseTool", ToolResult]]:
        """Generate example uses of the tool with their expected outputs."""
        from ..agents.implementations import DemoAgent

        examples = [
            # Example 1: Simple command that returns
            (
                cls(
                    calling_agent=DemoAgent(),
                    intent="List files in the current directory",
                    command="ls -la",
                    command_returns=True,
                    generous_expected_duration=5.0,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output={
                        "stdout": "total 0\ndrwxr-xr-x 2 user user 40 Jan 1 12:00 .",
                        "stderr": "",
                        "exit_code": 0,
                    },
                ),
            ),
            # Example 2: Non-returning command (rejected)
            (
                cls(
                    calling_agent=DemoAgent(),
                    intent="Start a development server on port 3000",
                    directory_in_which_to_run_command="/home/agent/workdir/web_project",
                    command="python -m http.server 3000",
                    command_returns=False,
                    generous_expected_duration=10.0,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=False,
                    errors=(
                        "This tool only supports commands that return. "
                        "The command was marked as non-returning (command_returns=False). "
                        "Use appropriate service management tools for long-running processes instead."
                    ),
                ),
            ),
            # Example 3: Long but returning command
            (
                cls(
                    calling_agent=DemoAgent(),
                    intent="Run a comprehensive test suite",
                    command="pytest -v --cov=./",
                    command_returns=True,
                    generous_expected_duration=300.0,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output={
                        "stdout": "===== test session starts =====\n...",
                        "stderr": "",
                        "exit_code": 0,
                    },
                ),
            ),
            # Example 4: External URL test blocked for non-network task
            (
                cls(
                    calling_agent=DemoAgent(),
                    intent="Test a standard library function",
                    command="curl http://httpbin.org/get",
                    command_returns=True,
                    generous_expected_duration=10.0,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=False,
                    errors=(
                        "External URL detected in command but task does not require network connectivity. "
                        "For standard library functions, use syntax validation (ast.parse) and local testing only. "
                        "External network tests are only permitted for code that explicitly requires network connectivity."
                    ),
                ),
            ),
            # Example 5: External URL test allowed for network task
            (
                cls(
                    calling_agent=DemoAgent(),
                    intent="Test http requests library functionality",
                    command="curl http://httpbin.org/get",
                    command_returns=True,
                    generous_expected_duration=10.0,
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output={
                        "stdout": "{\n  \"args\": {},\n  ...",
                        "stderr": "",
                        "exit_code": 0,
                    },
                ),
            ),
        ]
        return examples


# ============================================================================
# REGRESSION TESTS FOR NETWORK DETECTION
# ============================================================================

def test_network_detection():
    """Test that network detection correctly blocks/permits commands."""
    import asyncio
    from ..agents.implementations import DemoAgent
    
    # Test 1: External URL without network intent should be blocked
    tool = ExecuteCommand(
        calling_agent=DemoAgent(),
        intent="Test a standard library function",
        command="curl http://httpbin.org/get",
        command_returns=True,
        generous_expected_duration=10.0,
    )
    is_allowed, error = tool._check_network_restriction()
    assert is_allowed == False, "External URL without network intent should be blocked"
    assert "External URL detected" in error, "Error message should mention external URL"
    
    # Test 2: External URL with network intent should be allowed
    tool = ExecuteCommand(
        calling_agent=DemoAgent(),
        intent="Test http requests library",
        command="curl http://httpbin.org/get",
        command_returns=True,
        generous_expected_duration=10.0,
    )
    is_allowed, error = tool._check_network_restriction()
    assert is_allowed == True, "External URL with network intent should be allowed"
    
    # Test 3: Local command should always be allowed
    tool = ExecuteCommand(
        calling_agent=DemoAgent(),
        intent="Run tests",
        command="python -m pytest tests/",
        command_returns=True,
        generous_expected_duration=30.0,
    )
    is_allowed, error = tool._check_network_restriction()
    assert is_allowed == True, "Local command should be allowed"
    
    # Test 4: https URL detection
    tool = ExecuteCommand(
        calling_agent=DemoAgent(),
        intent="Test standard lib",
        command="wget https://example.com/file.txt",
        command_returns=True,
        generous_expected_duration=10.0,
    )
    is_allowed, error = tool._check_network_restriction()
    assert is_allowed == False, "HTTPS URL without network intent should be blocked"
    
    # Test 5: socket keyword allows network
    tool = ExecuteCommand(
        calling_agent=DemoAgent(),
        intent="Test socket connection",
        command="curl http://httpbin.org/get",
        command_returns=True,
        generous_expected_duration=10.0,
    )
    is_allowed, error = tool._check_network_restriction()
    assert is_allowed == True, "Socket-related task should allow network"
    
    print("✓ test_network_detection passed")


if __name__ == "__main__":
    print("Running network detection regression tests...")
    print()
    
    test_network_detection()
    
    print()
    print("All network detection regression tests passed!")
