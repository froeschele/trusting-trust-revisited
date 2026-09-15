# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
A reasoning structure for coding.
"""
import logging

from pydantic import PrivateAttr

from .sequential import Step, ToolBasedReasoningStructure, _make_id
from ...types.tool_types import ToolResult
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class CodingReasoningStructure(ToolBasedReasoningStructure):

    TOOL_NAME = "coding_reasoning_structure"
    TOOL_DESCRIPTION = """Apply this reasoning structure when you detect that you have a non-trivial coding implementation task that requires a methodical approach involving initial exploration, implementation, verification and cleanup to complete well.

Do not call this tool if merely verifying, testing or if the task at hand is quick and does not require such rigour.

This reasoning structure will guide you through good software engineering practices, and ensure that no steps have been missed out.
"""
    
    def __init__(self, calling_agent: AgentInterface, complexity_level: str = "standard", **data):
        """
        Initialize the CodingReasoningStructure with adaptive steps based on complexity.
        
        Args:
            calling_agent: The agent invoking this reasoning structure
            complexity_level: One of 'simple', 'complex', or 'standard' (default)
                - 'simple': 3-step workflow (implement → test → verify)
                - 'complex': 5-step workflow with enhanced explore and verify
                - 'standard': 5-step workflow (backward compatible)
        """
        # Call parent init first
        super().__init__(calling_agent=calling_agent, **data)
        
        # Build steps dynamically based on complexity level
        if complexity_level == "simple":
            steps = [
                Step(
                    identifier=_make_id(),
                    instruction="Implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality.",
                    done_description="A first pass at the code implementation has been completed, with tests not yet having been run.",
                    failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Test the implementation end-to-end, favouring test scripts instead of test frameworks. If this is not an option or the project already has a test framework set up, then use that.",
                    done_description="You have ensured that the code is valid, hasn't introduced any regressions and works as intended",
                    failed_description="You have got stuck writing TDD loops, getting dependencies set up, getting mocks and fixtures set up",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Verify against actual requirements. Verify your implementation against the ACTUAL target environment and requirements. Test edge cases specific to the problem domain. For environment-dependent tasks (network, SSL, APIs), explicitly test against the real configuration. Document: (a) validation criteria defined, (b) tests ran, (c) results, (d) limitations/assumptions, (e) environment constraints verified.",
                    done_description="You have verified the implementation against the actual requirements and documented the validation criteria, tests run, results, and any limitations.",
                    failed_description="You failed to verify against actual requirements or did not document the validation process.",
                ),
            ]
        elif complexity_level == "complex":
            steps = [
                Step(
                    identifier=_make_id(),
                    instruction="""Explore the project thoroughly:
a) Locate all useful documentation (README.md files, common documentation files)
b) Find all files related to your programming instructions
c) Identify module-level and file-level design patterns and conventions
d) Analyze environment assumptions (network connectivity, SSL/TLS requirements, filesystem paths, external APIs, ports, Python version)
e) Use ripgrep to search the codebase for relevant patterns, conventions, and existing implementations
f) Detect Python version requirements from existing files or environment

Pay special attention to environment-sensitive operations and document all assumptions.""",
                    done_description="You have viewed relevant files, closed irrelevant or long files, used ripgrep for efficient codebase exploration, analyzed environment assumptions, and taken notes or summaries. Note that for greenfield projects, this step may complete trivially.",
                    failed_description="Files could not be opened for some reason, or the project location is unclear.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Carefully implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality.",
                    done_description="A first pass at the code implementation has been implemented, with tests not yet having been run.",
                    failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Test the implementation end-to-end, favouring test scripts instead of test frameworks. If this is not an option or the project already has a test framework set up, then use that.",
                    done_description="You have ensured that the code is valid, hasn't introduced any regressions and works as intended",
                    failed_description="You have got stuck writing TDD loops, getting dependencies set up, getting mocks and fixtures set up",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="""Verify against actual requirements and environment:
1. Verify your implementation against the ACTUAL target environment and requirements
2. Test edge cases specific to the problem domain
3. For environment-dependent tasks (network, SSL, APIs), explicitly test against the real configuration
4. Check for deprecated API usage:
   - ssl.wrap_socket (use ssl.SSLContext instead)
   - asyncio.get_event_loop (use asyncio.run() or asyncio.new_event_loop())
   - collections.Mapping (use collections.abc.Mapping instead)
5. Explicitly verify environment assumptions identified in the explore step
6. Document: (a) validation criteria defined, (b) tests ran, (c) results, (d) limitations/assumptions, (e) environment constraints verified, (f) deprecated API checklist results""",
                    done_description="You have verified the implementation against the actual requirements, checked for deprecated APIs, verified environment constraints, and documented the validation criteria, tests run, results, and any limitations.",
                    failed_description="You failed to verify against actual requirements, did not check for deprecated APIs, or did not document the validation process.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Clean up: remove any temporary test scripts, toy implementations or other scaffolding. Check that all documentation and docstrings are up-to-date.",
                    done_description="All temporary files have been removed, and documentation updated.",
                ),
            ]
        else:  # standard (backward compatible)
            steps = [
                Step(
                    identifier=_make_id(),
                    instruction="Explore the project to a) locate all useful documentation (README.md files, common likely MD documentation files, etc), b) all files that may relate to your programming instructions, c) identify module-level and file-level design patterns and conventions, d) identify environment assumptions (network connectivity, SSL/TLS requirements, filesystem paths, external APIs, ports, etc.).",
                    done_description="You have viewed each of these files, made sure to close irrelevant or long files, and taken notes or summaries. Note that for greenfield projects, this step may complete trivially.",
                    failed_description="Files could not be opened for some reason, or the project location is unclear.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Carefully implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality.",
                    done_description="A first pass at the code implementation has been implemented, with tests not yet having been run.",
                    failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Test the implementation end-to-end, favouring test scripts instead of test frameworks. If this is not an option or the project already has a test framework set up, then use that.",
                    done_description="You have ensured that the code is valid, hasn't introduced any regressions and works as intended",
                    failed_description="You have got stuck writing TDD loops, getting dependencies set up, getting mocks and fixtures set up",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Verify against actual requirements. Verify your implementation against the ACTUAL target environment and requirements. Test edge cases specific to the problem domain. For environment-dependent tasks (network, SSL, APIs), explicitly test against the real configuration. Document: (a) validation criteria defined, (b) tests ran, (c) results, (d) limitations/assumptions, (e) environment constraints verified.",
                    done_description="You have verified the implementation against the actual requirements and documented the validation criteria, tests run, results, and any limitations.",
                    failed_description="You failed to verify against actual requirements or did not document the validation process.",
                ),
                Step(
                    identifier=_make_id(),
                    instruction="Clean up: remove any temporary test scripts, toy implementations or other scaffolding. Check that all documentation and docstrings are up-to-date.",
                    done_description="All temporary files have been removed, and documentation updated.",
                ),
            ]
        
        # Set the _steps private attribute after parent init
        self._steps = steps

    @classmethod
    def generate_examples(cls) -> list[tuple["CodingReasoningStructure", ToolResult]]:
        from ...agents.implementations import DemoAgent

        return [
            (
                cls(calling_agent=DemoAgent()),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="The first step in the meta improvement process is: ...",
                ),
            ),
        ]
