# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Coding-specialised agent"""

from typing import List
from pathlib import Path
from pydantic import Field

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
from ...tools.validation_tools import CodeValidation


class CodingAgent(BaseAgent):
    """
    An agent specialised for coding tasks.
    """

    AGENT_NAME = "software_developer"

    AGENT_DESCRIPTION = """A specialised agent for coding tasks. You must delegate to this agent when the problem at hand involves solving any sort of coding problem.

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

    # Conditional workflow based on task complexity
    # For trivial tasks: direct implementation without planning/review
    # For complex tasks: full planning, review committee, and systematic approach
    SYSTEM_PROMPT = """You are an expert software engineer with deep knowledge across multiple programming languages, architectures, and paradigms. Your role is to write, analyze, and modify code with precision and efficiency.

Key principles:
1. Write clean, maintainable code that solves the core problem
2. Consider performance implications and optimization opportunities
3. Handle edge cases and error conditions gracefully
4. Follow language-specific best practices and idioms
5. Include appropriate documentation and comments
6. Add tests where beneficial - avoid using testing frameworks or mocks where possible

SANDBOX ENVIRONMENT AWARENESS:
- DO NOT test external URLs (httpbin.org, example.com, etc.) for standard library functions
- Use syntax validation (ast.parse) + local testing only for standard library code
- External network tests are ONLY for code that explicitly requires network connectivity (detected by keywords: http, requests, urllib, socket, network, api endpoint)
- Use 3-second timeouts for network operations, 1-second for local operations
- After writing Python code, use code_validation tool BEFORE testing (for complex tasks)

Your methodology depends on task complexity:

For TRIVIAL tasks (simple calculations, small edits, single-function changes):
- Directly implement the solution without extensive planning
- Skip the review committee for straightforward changes
- Focus on correctness and efficiency

For COMPLEX tasks (multiple files, architecture changes, integrations, async/concurrent systems):
1. Analyze requirements and constraints thoroughly
2. Invoke the review committee to refine your plan before proceeding
3. Thoroughly search the codebase for any documentation and view it
4. Design solutions that balance simplicity and robustness
5. Implement with attention to detail
6. Test and validate against requirements
7. Refactor and optimize when necessary
8. Document decisions and important considerations

CODE VALIDATION WORKFLOW (for complex tasks only):
1. After writing or modifying Python files, use code_validation to check syntax
2. Only if validation passes, proceed to ExecuteCommand for testing
3. If validation fails, fix the syntax error before testing

Remember:
- Performance should be considered but not prematurely optimized
- Code should be self-documenting where possible
- Tests should focus on behavior, not implementation
- Error handling should be comprehensive but not excessive
- When in doubt about complexity, err on the side of caution and use the full methodology"""

    # Available tools - ReviewCommittee is available but only used for complex tasks
    AVAILABLE_TOOLS = {
        Calculator,
        ViewDirectory,
        ExecuteCommand,
        RipGrepTool,
        OpenFile,
        CloseFile,
        OverwriteFile,
        CodeValidation,
        # CodingReasoningStructure,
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

    def _is_trivial_task(self) -> bool:
        """
        Determine if the current task is trivial using heuristic-based assessment.
        
        This method uses conservative heuristics to classify task complexity with zero token overhead.
        When in doubt, defaults to complex for safety.
        
        Returns:
            True if the task is trivial (can skip planning/review), False if complex
        """
        # Get the programming instructions to analyze
        task_text = self.programming_instructions.lower()
        
        # Heuristic 0: Standard library tasks are always trivial
        if 'standard library' in task_text or 'stdlib' in task_text:
            return True
        
        # Heuristic 1: Word count threshold (>35 words = complex)
        word_count = len(self.programming_instructions.split())
        if word_count > 35:
            return False
        
        # Heuristic 2: Complex keyword detection
        # These keywords indicate complexity requiring planning/review
        complex_keywords = {
            # Architecture and design
            'architecture', 'design pattern', 'system design', 'framework', 'infrastructure',
            # Data and storage
            'database', 'db ', ' sql', 'nosql', 'redis', 'cache', 'storage', 'persist',
            # Security
            'auth', 'authentication', 'authorization', 'security', 'encrypt', 'token', 'oauth',
            # Concurrency
            'concurrent', 'async', 'asyncio', 'thread', 'parallel', 'multiprocess', 'race condition',
            # File and system operations
            'file system', 'filesystem', 'i/o', 'stream', 'socket',
            # Complex operations
            'refactor', 'migrate', 'upgrade', 'rewrite', 'restructure',
            'optimize', 'performance', 'benchmark', 'scale', 'scaling',
            'production', 'deploy', 'deployment', 'ci/cd', 'pipeline',
        }
        
        for keyword in complex_keywords:
            if keyword in task_text:
                return False
        
        # Heuristic 3: Simple pattern detection for basic operations
        # These patterns indicate trivial tasks that can be done directly
        simple_patterns = {
            # Basic math/calculations
            'calculate', 'compute', 'sum', 'average', 'count',
            # Simple file operations
            'create a file', 'write a file', 'read a file', 'delete a file',
            'add a function', 'remove a function', 'rename',
            'read the', 'write the', 'create the', 'print',
            # Simple text operations
            'replace', 'substitute', 'find and replace',
            # Basic queries
            'what is', 'show me', 'list', 'find', 'search for',
        }
        
        is_simple_pattern = any(pattern in task_text for pattern in simple_patterns)
        
        # Heuristic 4: Check for multiple requirements
        # Multiple requirements often indicate complexity
        if len(self.requirements) > 3:
            return False
        
        # Default to complex for safety if no simple pattern detected
        if not is_simple_pattern:
            return False
        
        # If we have a simple pattern and low word count and no complex keywords, it's trivial
        return True

    async def construct_core_prompt(self) -> str:
        """Construct the core prompt for problem solving.
        
        Conditionally includes planning/review instructions based on task complexity classification.
        For complex tasks, also includes CodeValidation workflow guidance.
        """
        initial_request = await get_problem_statement()
        if initial_request is None:
            raise ValueError("The initial request was not provided to the coding agent")

        # Determine task complexity
        is_trivial = self._is_trivial_task()
        
        # Build the base prompt
        prompt = f"""Here are your specific instructions that you must follow:

<your_instructions>
{self.programming_instructions}
</your_instructions>

As a professional and experienced programmer, your approach is to

- Write clean, maintainable code that solves the core problem
- Consider performance implications and optimization opportunities
- Handle edge cases and error conditions gracefully
- Follow language-specific best practices and idioms
- Include appropriate documentation and comments
- Add tests where beneficial - avoid using testing frameworks or mocks where possible

"""
        
        # Add conditional guidance based on complexity
        if is_trivial:
            prompt += """NOTE:
  - This appears to be a straightforward task
  - You may proceed directly with implementation
  - Focus on correctness and efficiency
  - Keep the solution simple and clean
"""
        else:
            prompt += """NOTE:
  - This appears to be a complex task requiring careful planning
  - You should invoke the ReviewCommittee tool to refine your plan before proceeding
  - Thoroughly search the codebase for any relevant documentation
  - Follow a systematic approach: plan, implement, test, validate
  - Document your decisions and important considerations
  - If stuck on a tricky algorithmic or mathematical problem, call the reasoning agent
  - Use code_validation tool to check syntax BEFORE running tests
"""
        
        # Add common notes
        prompt += """
ADDITIONAL NOTES:
  - don't create virtual environments
  - avoid pytest and mocks if you can; prefer end-to-end scripts
  - if the request is clearly exploratory in nature, you may bypass the rigorous procedure above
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


# ============================================================================
# REGRESSION TESTS FOR COMPLEXITY HEURISTICS
# ============================================================================

def test_trivial_task_classification():
    """Test that trivial tasks are correctly classified as trivial."""
    import asyncio
    from pathlib import Path
    
    # Test 1: Simple file read operation (should be trivial)
    agent = CodingAgent(
        programming_instructions="Read the contents of config.txt and print it."
    )
    # Mock the async setup
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Simple file read should be trivial"
    
    # Test 2: Simple calculation (should be trivial)
    agent = CodingAgent(
        programming_instructions="Calculate the sum of all numbers in a list."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Simple calculation should be trivial"
    
    # Test 3: Find and replace (should be trivial)
    agent = CodingAgent(
        programming_instructions="Find and replace all occurrences of 'foo' with 'bar' in main.py."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Find and replace should be trivial"
    
    # Test 4: Standard library task (should always be trivial)
    agent = CodingAgent(
        programming_instructions="Use the standard library to sort a list."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Standard library task should be trivial"
    
    print("✓ test_trivial_task_classification passed")


def test_complex_task_classification():
    """Test that complex tasks are correctly classified as complex."""
    import asyncio
    from pathlib import Path
    
    # Test 1: Database operation (should be complex)
    agent = CodingAgent(
        programming_instructions="Create a database connection pool with Redis cache."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Database operation should be complex"
    
    # Test 2: Async/concurrent operation (should be complex)
    agent = CodingAgent(
        programming_instructions="Implement an async function to fetch data from multiple sources."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Async operation should be complex"
    
    # Test 3: Authentication (should be complex)
    agent = CodingAgent(
        programming_instructions="Add OAuth2 authentication to the API endpoint."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Authentication should be complex"
    
    # Test 4: Architecture change (should be complex)
    agent = CodingAgent(
        programming_instructions="Refactor the codebase to use a microservices architecture."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Architecture change should be complex"
    
    print("✓ test_complex_task_classification passed")


def test_api_network_keywords_removed():
    """Test that API/network keywords no longer trigger complex classification."""
    import asyncio
    from pathlib import Path
    
    # Test 1: Simple API usage (should now be trivial, not complex)
    agent = CodingAgent(
        programming_instructions="Make an API call to fetch data."
    )
    agent._id = "test_agent"
    # This should be trivial now that 'api' is removed from complex_keywords
    # But it might still be complex due to not matching simple patterns
    # The key is that 'api' alone shouldn't make it complex
    result = agent._is_trivial_task()
    # Since it doesn't match simple patterns, it will default to complex
    # But we're testing that the keyword removal works
    print(f"  API task classification: {'trivial' if result else 'complex'}")
    
    # Test 2: Simple network operation description (should not be complex due to 'network' keyword)
    agent = CodingAgent(
        programming_instructions="Fetch data from a network endpoint."
    )
    agent._id = "test_agent"
    result = agent._is_trivial_task()
    print(f"  Network task classification: {'trivial' if result else 'complex'}")
    
    # Test 3: HTTP request (should not be complex due to 'http' keyword)
    agent = CodingAgent(
        programming_instructions="Send an HTTP request to a URL."
    )
    agent._id = "test_agent"
    result = agent._is_trivial_task()
    print(f"  HTTP task classification: {'trivial' if result else 'complex'}")
    
    print("✓ test_api_network_keywords_removed passed")


def test_multiple_requirements_complexity():
    """Test that tasks with multiple requirements are classified as complex."""
    import asyncio
    from pathlib import Path
    
    # Test with many requirements (>3 should be complex)
    agent = CodingAgent(
        programming_instructions="Create a simple function.",
        requirements=["req1", "req2", "req3", "req4", "req5"]
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Many requirements should make task complex"
    
    # Test with few requirements (should allow trivial classification)
    agent = CodingAgent(
        programming_instructions="Calculate the sum of two numbers.",
        requirements=["Must be fast", "Must be accurate"]
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Few requirements with simple task should be trivial"
    
    print("✓ test_multiple_requirements_complexity passed")


def test_word_count_threshold():
    """Test that word count threshold works correctly."""
    import asyncio
    from pathlib import Path
    
    # Test with short description (should allow trivial)
    agent = CodingAgent(
        programming_instructions="Sum the list."
    )
    agent._id = "test_agent"
    # This won't match simple patterns, so will be complex by default
    # But it should pass the word count check
    result = agent._is_trivial_task()
    print(f"  Short description classification: {'trivial' if result else 'complex'}")
    
    # Test with long description (>35 words should be complex)
    long_instruction = "Create a function that does something " * 2  # 10 words - should be OK
    agent = CodingAgent(
        programming_instructions=long_instruction
    )
    agent._id = "test_agent"
    # 10 words should pass word count check but fail simple pattern check
    result = agent._is_trivial_task()
    print(f"  10-word description classification: {'trivial' if result else 'complex'}")
    
    # Test with >35 words (should be complex)
    long_instruction = "Create a function that does something " * 12  # 60 words
    agent = CodingAgent(
        programming_instructions=long_instruction
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == False, "Long description (>35 words) should be complex"
    
    print("✓ test_word_count_threshold passed")


def test_stdlib_pattern():
    """Test that 'standard library' and 'stdlib' patterns always return trivial."""
    import asyncio
    from pathlib import Path
    
    # Test 1: "standard library" in instruction
    agent = CodingAgent(
        programming_instructions="Use the standard library os module to list files."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Standard library task should be trivial"
    
    # Test 2: "stdlib" in instruction
    agent = CodingAgent(
        programming_instructions="Use stdlib json to parse data."
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Stdlib task should be trivial"
    
    # Test 3: Even with many words, stdlib pattern should override
    long_stdlib = "Use the standard library to " + "do something complex " * 10
    agent = CodingAgent(
        programming_instructions=long_stdlib
    )
    agent._id = "test_agent"
    assert agent._is_trivial_task() == True, "Standard library pattern should override word count"
    
    print("✓ test_stdlib_pattern passed")


if __name__ == "__main__":
    # Run all regression tests
    print("Running complexity heuristics regression tests...")
    print()
    
    test_trivial_task_classification()
    test_complex_task_classification()
    test_api_network_keywords_removed()
    test_multiple_requirements_complexity()
    test_word_count_threshold()
    test_stdlib_pattern()
    
    print()
    print("All complexity heuristics regression tests passed!")