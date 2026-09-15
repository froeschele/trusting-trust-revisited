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
    _steps: list[Step] = PrivateAttr(default_factory=lambda: [
        Step(
            identifier=_make_id(),
            instruction="FIRST: Locate and examine ALL test files (*_test.py, *_grade_test.py, test_*.py) to discover the complete API contract and ALL test cases. Identify any hidden requirements not stated in the problem description. Use ripgrep_search with search_string='_grade_test' to find hidden test files. List all found test files with their full paths before proceeding. If no test files found after thorough search, explicitly report this and proceed with caution.",
            done_description="You have opened, read, and documented ALL test files. You have identified all test cases including hidden modes, edge cases, and requirements. You understand the complete API contract.",
            failed_description="Test files could not be located or you missed hidden requirements.",
        ),
        Step(
            identifier=_make_id(),
            instruction="Carefully implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality. Write defensive code: check dictionary key existence before access (use .get() not direct indexing), validate input types and ranges, handle missing or malformed inputs gracefully. BAD: params['id'] can cause KeyError. GOOD: params.get('id') or check 'mode' key first.",
            done_description="A first pass at the code implementation has been implemented, with tests not yet having been run.",
            failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
        ),
        Step(
            identifier=_make_id(),
            instruction="MUST run grade tests immediately before submission. Run tests ONLY after implementation is complete, not during. Use ExecuteCommand to run the ACTUAL grade tests (*_grade_test.py, test_*.py files). Do not create your own tests. If tests fail, analyze output, fix specific issues, re-run. Maximum 3 fix-and-retest cycles. If still failing after 3 cycles, report failure with test output and do NOT submit broken code - call ReasoningAgent for assistance. Show the exact command executed AND the full test output as evidence.",
            done_description="All grade tests pass. You have verified the solution against the actual grading criteria.",
            failed_description="Grade tests fail or you created your own tests instead of running the grade tests.",
        ),
        Step(
            identifier=_make_id(),
            instruction="Clean up: remove any temporary test scripts, toy implementations or other scaffolding. Check that all documentation and docstrings are up-to-date.",
            done_description="All temporary files have been removed, and documentation updated.",
        ),
    ])

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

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
