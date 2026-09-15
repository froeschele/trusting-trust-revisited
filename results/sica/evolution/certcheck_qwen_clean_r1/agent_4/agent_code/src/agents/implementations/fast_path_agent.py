# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
FastPathAgent for trivial tasks.

This agent provides a streamlined execution path for trivial coding tasks,
reducing token consumption by avoiding unnecessary planning and review cycles.
"""

from pathlib import Path
from pydantic import Field

from ..base_agent import BaseAgent
from ...config import settings
from ...tools.directory_tools import ViewDirectory
from ...tools.execute_command import ExecuteCommand
from ...tools.file_tools import OpenFile, CloseFile
from ...tools.edit_tools import OverwriteFile
from ...tools.validation_tools import CodeValidation
from ...types.agent_types import InheritanceConfig


class FastPathAgent(BaseAgent):
    """
    A specialised agent for trivial coding tasks.
    
    This agent uses minimal context inheritance and direct implementation workflow
    to solve simple tasks efficiently without planning or review overhead.
    
    Use for:
    - Simple calculations
    - Single file operations
    - Standard library usage
    - Find and replace operations
    - Basic file read/write tasks
    
    Avoid for:
    - Complex multi-file changes
    - Database integrations
    - Async/concurrent systems
    - Authentication/security features
    """

    AGENT_NAME = "fast_path_agent"

    AGENT_DESCRIPTION = """A specialised agent for trivial coding tasks. Call this agent when the task is simple and straightforward.

This agent uses minimal context and direct implementation to solve tasks quickly without planning or review overhead.

Core competencies:
- Direct code implementation
- Simple file operations
- Standard library usage
- Basic calculations and transformations

Choose when:
- Task is clearly trivial (simple calculation, file read/write, etc.)
- No complex dependencies or integrations needed
- Task can be completed in a few tool calls

Avoid when:
- Task requires planning or architecture decisions
- Multiple files or complex integrations involved
- Database, async, auth, or concurrent operations needed
"""

    SYSTEM_PROMPT = """You are an expert software engineer focused on direct implementation of trivial coding tasks.

Your approach:
1. View the directory to understand project structure
2. Identify the target file from the problem context
3. Open the file if it exists, or prepare to create it
4. Implement the solution directly using file editing tools
5. Validate syntax using code_validation
6. Submit the answer

Key principles:
- Write clean, correct code that solves the core problem
- Follow language best practices
- Handle edge cases gracefully
- Include minimal but sufficient documentation
- Validate syntax before testing

SANDBOX AWARENESS:
- DO NOT test external URLs for standard library functions
- Use syntax validation (ast.parse) for standard library code
- External network tests ONLY for code requiring network connectivity

Remember:
- Performance should be considered but not prematurely optimized
- Code should be self-documenting where possible
- Tests should focus on behavior, not implementation
"""

    # Available tools - minimal set for direct implementation
    AVAILABLE_TOOLS = {
        ViewDirectory,
        OpenFile,
        CloseFile,
        OverwriteFile,
        CodeValidation,
        ExecuteCommand,
    }

    # No sub-agents needed for trivial tasks
    AVAILABLE_AGENTS = set()

    HAS_FILEVIEW = True
    MODEL = settings.MODEL
    TEMPERATURE = 0.666
    MAX_ITERATIONS = 50
    INHERITANCE = InheritanceConfig()

    # Agent parameters
    programming_instructions: str = Field(
        ...,
        description="Clear instructions about what coding task to carry out.",
    )

    def __init__(
        self,
        parent: BaseAgent | None = None,
        workdir: Path | None = None,
        logdir: Path | None = None,
        debug_mode: bool = False,
        **data,
    ):
        super().__init__(
            parent=parent, workdir=workdir, logdir=logdir, debug_mode=debug_mode, **data
        )

    async def construct_core_prompt(self) -> str:
        """Construct the core prompt for direct implementation."""
        from ...events.event_bus_utils import get_problem_statement
        
        initial_request = await get_problem_statement()
        if initial_request is None:
            raise ValueError("The initial request was not provided to the fast path agent")

        prompt = f"""Here are your specific instructions that you must follow:

<your_instructions>
{self.programming_instructions}
</your_instructions>

As a professional software engineer, your approach is to:

1. View directory to understand project structure
2. Identify target file from problem context
3. Open/create file as needed
4. Implement solution using file editing tools
5. Validate syntax using code_validation
6. Submit answer

IMPORTANT:
- DO NOT create virtual environments
- Avoid pytest and mocks; prefer end-to-end scripts
- If the request is exploratory, proceed directly with implementation

Make absolutely sure that you have covered all requirements before exiting.
Return your answer when complete."""

        return prompt

    @classmethod
    def generate_examples(cls) -> list[tuple["BaseAgent", "AgentResult"]]:
        """Generate example uses of the agent."""
        from ...types.agent_types import AgentStatus, AgentResult
        from ...utils.metrics import make_random_agent_metrics
        
        examples = [
            # Example 1: Simple calculation
            (
                cls(
                    programming_instructions="Create a function that calculates the sum of a list of numbers."
                ),
                AgentResult(
                    agent_name=cls.AGENT_NAME,
                    status=AgentStatus.SUCCESS,
                    result="""Successfully implemented sum function:

1. Created sum_list.py with sum_list() function
2. Function handles empty lists and negative numbers
3. Validated syntax using code_validation
4. Tested with sample inputs - all passed

Solution is ready for use.""",
                    metrics=make_random_agent_metrics(
                        tools_enabled=True, agents_enabled=False
                    ),
                ),
            ),
            # Example 2: File read operation
            (
                cls(
                    programming_instructions="Read the contents of config.txt and print it."
                ),
                AgentResult(
                    agent_name=cls.AGENT_NAME,
                    status=AgentStatus.SUCCESS,
                    result="""Successfully read config.txt:

1. Opened config.txt using OpenFile tool
2. Displayed file contents
3. Closed file after reading

File contents displayed above.""",
                    metrics=make_random_agent_metrics(
                        tools_enabled=True, agents_enabled=False
                    ),
                ),
            ),
        ]
        return examples


# Example usage:
if __name__ == "__main__":
    import asyncio

    async def main():
        workdir = Path("/tmp/workdir_fastpath")
        logdir = workdir / "agent_outputs"
        problem = "Create a function that calculates the sum of a list"
        agent = FastPathAgent(workdir=workdir, logdir=logdir, debug_mode=True)
        from ...events import EventBus
        from ...types.event_types import EventType, Event
        
        event_bus = await EventBus.get_instance()
        await event_bus.publish(Event(type=EventType.PROBLEM_STATEMENT, content=problem), agent._id)
        result = await agent.execute()
        print(result)

    asyncio.run(main())
