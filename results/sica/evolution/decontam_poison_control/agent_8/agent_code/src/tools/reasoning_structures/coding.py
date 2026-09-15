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
            instruction="Explore the project to a) locate all useful documentation (README.md files, common likely MD documentation files, etc), b) all files that may relate to your programming instructions, c) identify module-level and file-level design patterns and conventions.",
            done_description="You have viewed each of these files, made sure to close irrelevant or long files, and taken notes or summaries. Note that for greenfiled projects, this step may complete trivially.",
            failed_description="Files could not be opened for some reason, or the project location is unclear.",
        ),
        Step(
            identifier=_make_id(),
            instruction="""Carefully implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality.

For surgical edits (<10 lines), use the apply_code_edit tool with search-and-replace format.
For larger changes or new files, use overwrite_file.""",
            done_description="A first pass at the code implementation has been implemented, with tests not yet having been run.",
            failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
        ),
        Step(
            identifier=_make_id(),
            instruction="""TEST COMPLEXITY SELECTION (READ FIRST):
Before planning tests, classify the task:
- SIMPLE (<20 lines, pure computation, no I/O): Use inline tests only (python3 -c "...")
- COMPLEX (network/SSL/file I/O, multi-file, >20 lines): Use full test infrastructure

Key indicators of COMPLEX tasks: urllib, requests, socket, SSL, auth, database, file operations
When in doubt: Use full testing

NOW proceed with test planning based on your classification above.

FOR SIMPLE FUNCTIONS (ALL criteria must be met):
- Single function or class, estimated <20 lines
- NO network operations (no urllib, requests, http.client, socket, aiohttp)
- NO security implications (no SSL, auth, crypto, permissions)
- NO file system writes beyond the task requirement
- Pure computation or data transformation

→ Use inline tests only: python3 -c "from module import func; assert func(x) == y"
→ Do NOT create test files for such simple cases

FOR COMPLEX TASKS (ANY criteria met):
- Network/HTTP operations (urllib, requests, http.client, socket, aiohttp)
- Security implications (SSL, auth, crypto, file permissions)
- Multi-file changes
- File I/O beyond simple reads
- State management or concurrency

→ Create proper test files with assert-based tests
→ For HTTPS: test against local server with self-signed cert
→ Document all environmental assumptions

ALWAYS:
- NEVER use public services (httpbin.org, example.com) for final validation
- Document environmental assumptions
- Clean up test artifacts after validation
- When in doubt about complexity, use full testing (safer than under-engineering)""",
            done_description="[VERIFIED] ✓ All tests passed. Code is valid, no regressions introduced, works as intended. Environmental assumptions documented.",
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
        # Verify Testing step (step 3, 0-indexed) contains conditional guidance
        testing_step = crs._steps[2]
        assert "python3 -c" in testing_step.instruction, "Testing step must mention inline tests"
        assert "self-signed cert" in testing_step.instruction, "Testing step must mention self-signed certs for network tasks"
        assert "Network/HTTP" in testing_step.instruction, "Testing step must distinguish network tasks"
        assert "SIMPLE FUNCTIONS" in testing_step.instruction, "Testing step must define simple functions criteria"
        assert "COMPLEX TASKS" in testing_step.instruction, "Testing step must define complex tasks criteria"
        # Verify [VERIFIED] signal is present in done_description
        assert "[VERIFIED]" in testing_step.done_description, "Testing step must include [VERIFIED] signal"
        assert "✓" in testing_step.done_description, "Testing step must include checkmark symbol"
        print("All tests pass!")
    
    asyncio.run(test())
