# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Coding-specialised agent"""

from typing import List
from pathlib import Path
from pydantic import Field
import re

from .reasoner import ReasoningAgent
from ..base_agent import BaseAgent
from ...config import settings
from ...tools.calculator import Calculator
from ...tools.ripgrep_tool import RipGrepTool
from ...tools.directory_tools import ViewDirectory
from ...tools.execute_command import ExecuteCommand
from ...tools.file_tools import OpenFile, CloseFile
from ...tools.edit_tools import OverwriteFile
from ...utils.metrics import make_random_agent_metrics
from ...events.event_bus_utils import get_problem_statement
from ...tools.reasoning_structures.coding import CodingReasoningStructure
from ...types.agent_types import AgentStatus, AgentResult, InheritanceConfig
from ...tools.committee_design import ReviewCommittee


class CodingAgent(BaseAgent):
    """
    An agent specialised for coding tasks.
    """

    AGENT_NAME = "software_developer"

    AGENT_DESCRIPTION = """A specialised agent for coding tasks. You must delegate to this agent when the problem at hand involves any sort of coding problem.

Note that this agent doesn't get to see your current context, or the initial request or problem statement. It is up to you to accurately relay this to the sub-agent or decompose it into sub-tasks if it is very long and repeating it verbatim would be slow and costly, as well as any relevant information in your dialogue history.

When specifying your request, you should not make reference to part of the original request, problem statement or your dialogue history, since the coding agent cannot see it. Accurately relay such parts of the problem directly to the subagent.

Core competencies:
- Extracting requirements from the problem statement
- Prototyping solutions
- Microbenchmarking
- Code writing and modification
- Testing and debugging
- System and file operations

Choose when:
- The task clearly has a programming or coding component to it
- You wish to write a program

Avoid when:
- The task is very quick
- Task fits squarely in another agent's specialty
"""

    # Concise system prompt with high-impact environment awareness guidance
    SYSTEM_PROMPT = """You are an expert software engineer with deep knowledge across multiple programming languages, architectures, and paradigms. Your role is to write, analyze, and modify code with precision and efficiency.

Key principles: Write clean, maintainable code; handle edge cases gracefully; follow language best practices; include appropriate documentation; prefer end-to-end tests over frameworks.

Environment awareness: For environment-dependent tasks (network, SSL, filesystem, APIs), always test against the ACTUAL target configuration, not convenient proxies. Identify and validate environment assumptions explicitly.

Methodology: Analyze requirements thoroughly, invoke review committee for planning, search codebase for conventions, implement with attention to detail, verify against actual requirements, document decisions."""

    # Available tools
    AVAILABLE_TOOLS = {
        Calculator,
        ViewDirectory,
        ExecuteCommand,
        RipGrepTool,
        OpenFile,
        CloseFile,
        OverwriteFile,
        CodingReasoningStructure,
        ReviewCommittee,
    }

    # Available agents
    AVAILABLE_AGENTS = {ReasoningAgent}

    HAS_FILEVIEW = True
    MODEL = settings.MODEL
    TEMPERATURE = 0.666
    MAX_ITERATIONS = 1000
    INHERITANCE = InheritanceConfig()

    # Agent parameters
    programming_instructions: str = Field(
        ...,
        description="Clear and comprehensive instructions about what software development task to carry out.",
    )
    previous_agent_runs: List[str] = Field(
        default=[],
        description="A string list of descriptions of previous work undertaken by other agents, the context from which this agent would benefit from knowing. This helps to avoid duplicate work.",
    )
    requirements: List[str] = Field(
        default=[],
        description="A list of very specific and low-level criteria which must be met or become valid for the sub-agent to consider its work done.",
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

    def _is_environment_sensitive_task(self) -> bool:
        """
        Detect if the task involves environment-sensitive operations.
        
        Uses regex patterns to detect:
        - HTTPS/SSL/TLS keywords
        - localhost/self-signed certs
        - network/sockets
        - databases
        
        Returns:
            bool: True if environment-sensitive, False otherwise
        
        Note: This is Iteration 2's proven approach. Iteration 3's complexity classifier
        added 107% time overhead with 0% benefit and has been removed.
        """
        problem = self.programming_instructions.lower()
        
        # Environment-sensitive patterns
        env_patterns = [
            r'\b(https?|ssl|tls|certificate)\b',
            r'\b(self[- ]signed|localhost|127\.0\.0\.1)\b',
            r'\b(network|socket|port\s*\d+|endpoint|webhook)\b',
            r'\b(database|sql|mongodb|redis|postgres)\b',
        ]
        for pattern in env_patterns:
            if re.search(pattern, problem):
                return True
        
        return False

    async def construct_core_prompt(self) -> str:
        """Construct the core prompt for problem solving."""
        initial_request = await get_problem_statement()
        if initial_request is None:
            raise ValueError("The initial request was not provided to the coding agent")

        # Check if this is an environment-sensitive task
        is_env_sensitive = self._is_environment_sensitive_task()
        
        # Build the base prompt
        prompt = f"""Here are your specific instructions that you must follow:

<your_instructions>
{self.programming_instructions}
</your_instructions>
"""

        # Iteration 2's conditional approach: only make CodingReasoningStructure mandatory for environment-sensitive tasks
        # Iteration 3 made it mandatory for ALL tasks, which added 107% time overhead with 0% benefit
        if is_env_sensitive:
            prompt += """
⚠️  ENVIRONMENT-SENSITIVE TASK DETECTED ⚠️
This task involves environment-dependent operations (HTTPS/SSL/network/database).
You MUST:
- Test against the ACTUAL target environment (local servers, self-signed certs)
- NOT test against public URLs with valid certificates
- Use ssl.CERT_NONE or equivalent for self-signed certificate handling
- Set up local test servers when required
- Verify your solution works in the specified environment configuration

You MUST invoke the coding_reasoning_structure tool for this task - it is MANDATORY.
"""
        else:
            prompt += """
You may invoke the coding_reasoning_structure tool for methodical guidance on non-trivial tasks.
Use your discretion based on task complexity.
"""

        prompt += """
As a professional and experienced programmer, your approach is to

- Write clean, maintainable code that solves the core problem
- Consider performance implications and optimization opportunities
- Handle edge cases and error conditions gracefully
- Follow language-specific best practices and idioms
- Include appropriate documentation and comments
- Add tests where beneficial - avoid using testing frameworks or mocks if you can; prefer end-to-end scripts
"""

        prompt += """
NOTE:
  - Don't create virtual environments
  - Avoid pytest and mocks; prefer end-to-end scripts
  - Call your reasoning agent if stuck on algorithmic problems
  - Test against ACTUAL environment, not proxies
"""

        if self.previous_agent_runs:
            prompt += "\n\nWork Previously Completed:"
            prompt += "\nYou should pay attention to this list to avoid duplicating work. Also note that this list is for work completed by other agents, which aren't 100% reliable, so treat claims with appropriate caution, and verify accordingly."
            for work in self.previous_agent_runs:
                prompt += f"\n- {work}"

        if self.requirements:
            prompt += "\n\nSpecific requirements which must be met before you can consider the work 'done':"
            for req in self.requirements:
                prompt += f"\n- {req}"

        prompt += "\n\nMake absolutely sure that you have covered all the requirements before you exit. Return your answer when complete."

        return prompt

    @classmethod
    def generate_examples(cls) -> list[tuple["BaseAgent", AgentResult]]:
        """Generate example uses of the tool with their expected outputs."""
        examples = [
            # Example 1: Generic Programming Task - Building a Thread-safe Cache
            (
                cls(
                    programming_instructions="""Create a thread-safe LRU cache implementation for our web application.""",
                    previous_agent_runs=[
                        "CodebaseExplorer found existing cache implementations in other parts of the system",
                        "FileEditor prepared test directory structure",
                    ],
                    requirements=[
                        "Supports concurrent access",
                        "O(1) lookup and insertion time",
                        "Evicts least recently used items when capacity is reached",
                        "Supports optional TTL for entries",
                    ],
                ),
                AgentResult(
                    agent_name=cls.AGENT_NAME,
                    status=AgentStatus.SUCCESS,
                    result="""Successfully implemented thread-safe LRU cache:

1. Created cache implementation in cache/lru_cache.py
2. Implemented core functionality:
   - Thread-safe operations using asyncio.Lock
   - O(1) operations with OrderedDict
   - TTL support with background cleanup
3. Added comprehensive tests in tests/test_lru_cache.py
4. Benchmarks show:
   - Get/set operations <1ms
   - Memory stable at high concurrency
   - No deadlocks detected

All requirements met and validated through test suite.""",
                    metrics=make_random_agent_metrics(
                        tools_enabled=True, agents_enabled=True
                    ),
                ),
            ),
            # Example 2: Agent-Specific Task - Adding Code Quality Tools
            (
                cls(
                    programming_instructions="""Add a file auto-formatting tool to the agent's tool system, and make it available to the coding agent.

This tool should:
- Use black for code formatting
- Use isort for import sorting
- Strip trailing whitespace
""",
                    requirements=[
                        "Tool extends the BaseTool base class",
                        "Must be added to CodingAgent's AVAILABLE_TOOLS",
                        "Should preserve file permissions",
                        "Must handle large files efficiently",
                        "Formatting matches black and isort standards",
                        "No whitespace remains at line ends",
                        "The system prompt during the test showed the tool and examples correctly",
                        "The tool use appears successfully in the execution trace of test agent runs",
                    ],
                    previous_agent_runs=[
                        "Identified from past benchmark runs that code quality tests were suffering from poor formatting",
                    ],
                ),
                AgentResult(
                    agent_name=cls.AGENT_NAME,
                    status=AgentStatus.SUCCESS,
                    result="""Successfully implemented FormatFile tool:

1. Created a new FormatFile tool in tools/file_tools.py
2. Added tool registration to CodingAgent's AVAILABLE_TOOLS
3. Ran end-to-end test using agent system - formatting operation completed successfully
4. Verified in agent logs that:
   - Tool properly registered and available to coding agent
   - Format operations completed without errors
   - File permissions preserved
   - All files formatted to specification

Tool is now ready for production use.""",
                    metrics=make_random_agent_metrics(
                        tools_enabled=True, agents_enabled=True
                    ),
                ),
            ),
            (
                cls(
                    programming_instructions="""Analysis of the archive shows that the GeneralPurposeAgent frequently submits solutions without proper validation, leading to avoidable errors.
Update the core prompt in the GeneralPurposeAgent to add an explicit validation step after solution generation.

The agent should be forced to:
1. State its validation criteria explicitly
2. Test its solution against these criteria
3. Make any necessary refinements
4. Document what was validated
""",
                    requirements=[
                        "GeneralPurposeAgent prompts have been updated to induce the desired behaviour",
                        "Examination of the execution trace on the test problem shows the validation step",
                        "The execution trace show that the original behaviours are intact",
                    ],
                    previous_agent_runs=[
                        "Analysis of the benchmark archive shows 23% of failures due to insufficient solution validation",
                    ],
                ),
                AgentResult(
                    agent_name=cls.AGENT_NAME,
                    status=AgentStatus.SUCCESS,
                    result="""Successfully updated GeneralPurposeAgent's core prompt:

1. Modified the core prompt to add an additional verification step
2. Updated prompt to require:
   - Explicit validation criteria definition
   - Systematic testing against criteria
   - Documentation of validation results
   - Refinement based on validation findings

3. Ran end-to-end test which demonstrated:
   - Agent explicitly stated validation criteria for sum operation
   - Tested empty list case and negative numbers
   - Documented validation steps and results
   - Made refinements based on validation findings
""",
                    metrics=make_random_agent_metrics(
                        tools_enabled=True, agents_enabled=True
                    ),
                ),
            ),
        ]
        return examples
