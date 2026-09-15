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
                    output="""Example - Complex Task (USE this tool):
User: "Create a REST API with user authentication and database models"
Assistant: [Invokes coding_reasoning_structure with mode="initialization", task_description="Build a REST API with authentication"]

Example - Simple Task (DO NOT use this tool):
User: "Write a function to add two numbers"
Assistant: [Implements the function directly without invoking the reasoning structure]""",
                ),
            ),
        ]


if __name__ == "__main__":
    import asyncio
    from ...agents.implementations import DemoAgent

    async def test():
        # Test 1: Check that generate_examples returns non-placeholder content
        examples = CodingReasoningStructure.generate_examples()
        assert len(examples) > 0, "generate_examples() should return at least one example"
        
        example_instance, example_result = examples[0]
        assert isinstance(example_instance, CodingReasoningStructure), "First element should be CodingReasoningStructure instance"
        assert isinstance(example_result, ToolResult), "Second element should be ToolResult instance"
        
        # Test 2: Check that the output is not placeholder text
        output = example_result.output
        assert "..." not in output or "Example" in output, "Output should not contain placeholder text"
        assert "REST API" in output or "authentication" in output, "Output should contain meaningful coding examples"
        assert "DO NOT use" in output, "Output should contain guidance on when NOT to use the tool"
        assert "USE this tool" in output, "Output should contain guidance on when to use the tool"
        
        # Test 3: Check that the schema is valid JSON schema
        schema = CodingReasoningStructure.model_json_schema()
        assert isinstance(schema, dict), "Schema should be a dictionary"
        assert "title" in schema, "Schema should have a title"
        assert schema["title"] == "CodingReasoningStructure", "Schema title should match class name"
        
        print("All CodingReasoningStructure tests pass!")

    asyncio.run(test())