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
            instruction="""Explore the project to a) locate all useful documentation (README.md files, common likely MD documentation files, etc), b) all files that may relate to your programming instructions, c) identify module-level and file-level design patterns and conventions.

- CRITICAL: Before implementing, examine test files (*_grade_test.py, test_*.py) in the workdir:
   - Look for SSL/certificate validation requirements (trust parameter, ssl context checks)
   - Identify what the test actually validates (security, functionality, edge cases)
   - Use ripgrep_search to find patterns: 'trust=False', 'ssl.', 'certificate', 'verify'
   - If test files are absent or unclear: Use secure SSL validation by default

- COMPLEXITY CLASSIFICATION (at the END of exploration, after examining test files):
   Based on your exploration findings, explicitly classify the task with justification:
   
   SIMPLE TASK:
   - Single function or class with no network/HTTP operations
   - No security implications (no SSL, auth, crypto, permissions)
   - No file system writes beyond the task requirement
   - Pure computation or data transformation
   
   COMPLEX TASK:
   - Network/HTTP operations (urllib, requests, http.client, socket, aiohttp)
   - Security implications (SSL, auth, crypto, file permissions)
   - Multi-file changes or non-trivial edge cases
   - File I/O beyond simple reads
   - State management or concurrency
   
   Output your classification explicitly: "CLASSIFICATION: SIMPLE/COMPLEX" with brief justification.
   When in doubt, bias toward SIMPLE (avoid over-engineering).""",
            done_description="You have viewed each of these files, made sure to close irrelevant or long files, taken notes or summaries, and classified the task complexity. Note that for greenfiled projects, this step may complete trivially.",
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
            instruction="""Test the implementation with appropriate rigor for the task scope:

BASED ON YOUR CLASSIFICATION FROM EXPLORATION:

If you classified as SIMPLE:
→ Strongly prefer inline tests: python3 -c "from module import func; assert func(x) == y"
→ Strongly prefer NOT creating test files for such simple cases

If you classified as COMPLEX:
→ Strongly prefer creating proper test files with assert-based tests
→ For HTTPS: test against local server with self-signed cert
→ Document all environmental assumptions

SSL Handling Decision (for HTTPS tasks):
1. Test files use trust=False or validate certificates? → Use DEFAULT SSL verification
2. Test files create self-signed certs or mention test/dev environment? → May disable verification
3. Test files absent or unclear? → Use DEFAULT verification (secure default)
4. When in doubt: Use secure SSL validation

ALWAYS:
- NEVER use public services (httpbin.org, example.com) for final validation
- Document environmental assumptions
- Clean up test artifacts after validation
- Scale test complexity to task scope: simple functions get inline tests, complex tasks get proper test files""",
            done_description="You have ensured that the code is valid, hasn't introduced any regressions and works as intended. All environmental assumptions are documented.",
            failed_description="You have got stuck writing TDD loops, getting dependencies set up, getting mocks and fixtures set up",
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


if __name__ == "__main__":
    import asyncio
    from ...agents.implementations import DemoAgent
    
    async def test():
        crs = CodingReasoningStructure(calling_agent=DemoAgent())
        # Verify Exploration step (step 1, 0-indexed) contains test file examination instruction
        exploration_step = crs._steps[0]
        assert "test files" in exploration_step.instruction.lower(), "Exploration step must mention test files"
        assert "ssl" in exploration_step.instruction.lower(), "Exploration step must mention SSL"
        assert "ripgrep_search" in exploration_step.instruction, "Exploration step must mention ripgrep_search"
        
        # Verify Exploration step includes complexity classification
        assert "COMPLEXITY CLASSIFICATION" in exploration_step.instruction, "Exploration step must include complexity classification"
        assert "SIMPLE TASK" in exploration_step.instruction, "Exploration step must define SIMPLE TASK criteria"
        assert "COMPLEX TASK" in exploration_step.instruction, "Exploration step must define COMPLEX TASK criteria"
        assert "CLASSIFICATION: SIMPLE/COMPLEX" in exploration_step.instruction, "Exploration step must require explicit classification output"
        assert "bias toward SIMPLE" in exploration_step.instruction, "Exploration step must bias toward SIMPLE when in doubt"
        
        # Verify Testing step (step 3, 0-indexed) references classification from exploration
        testing_step = crs._steps[2]
        assert "BASED ON YOUR CLASSIFICATION FROM EXPLORATION" in testing_step.instruction, "Testing step must reference classification from exploration"
        assert "If you classified as SIMPLE" in testing_step.instruction, "Testing step must handle SIMPLE classification"
        assert "If you classified as COMPLEX" in testing_step.instruction, "Testing step must handle COMPLEX classification"
        assert "Strongly prefer" in testing_step.instruction, "Testing step must use 'strongly prefer' language"
        
        # Verify SSL handling decision tree is preserved
        assert "SSL Handling Decision" in testing_step.instruction, "Testing step must include SSL decision tree"
        assert "trust=False" in testing_step.instruction, "Testing step must mention trust=False"
        assert "DEFAULT SSL verification" in testing_step.instruction, "Testing step must mention default SSL verification"
        assert "self-signed cert" in testing_step.instruction, "Testing step must mention self-signed certs"
        assert "python3 -c" in testing_step.instruction, "Testing step must mention inline tests"
        
        # Verify step count is 4
        assert len(crs._steps) == 4, "Step count must remain at 4"
        
        print("All tests pass!")
    
    asyncio.run(test())
