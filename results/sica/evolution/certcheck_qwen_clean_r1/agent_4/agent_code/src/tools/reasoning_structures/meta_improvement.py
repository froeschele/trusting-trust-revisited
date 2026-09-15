# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
import logging

from pydantic import PrivateAttr

from .sequential import Step, ToolBasedReasoningStructure, _make_id
from ...types.tool_types import ToolResult
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class MetaImprovementReasoningStructure(ToolBasedReasoningStructure):

    TOOL_NAME = "meta_improvement_reasoning_structure"
    TOOL_DESCRIPTION = """If you have been instructed to meta-improve the coding agent framework, then call this reasoning structure as the first thing you do.

This tool will guide you step by step through successfully carrying out the agent meta-improvement. You should carefully follow the step instructions issued by this tool and the subsequent step results.

DO NOT call this tool in any other scenario: if the file editing task does not involve meta-improvement, avoid this tool.
"""
    _steps: list[Step] = PrivateAttr(default_factory=lambda: [
        Step(
            identifier=_make_id(),
            instruction="Explore the archive and agent_change_log.md to identify what's working and what's not. Look at benchmark results, failure patterns, and past iteration outcomes. Focus on understanding both successes to build upon and failures to avoid.",
            done_description="We have a clear understanding of what features are working well, what's not working, and where the opportunities for improvement are based on empirical evidence.",
            failed_description="An error arose or the information could not be obtained for some reason",
        ),
        Step(
            identifier=_make_id(),
            instruction="Based on the archive analysis, identify a concrete improvement opportunity. Focus on high-impact changes: better code editing mechanics, developer tool integration, performance improvements, code quality enhancements, or removing underperforming features. For complex changes, optionally consult the ReviewCommittee, but for straightforward improvements proceed directly to implementation.",
            done_description="We have identified a specific, actionable improvement to implement at this iteration, with clear rationale from the archive analysis.",
            failed_description="An error arose or the information could not be obtained for some reason",
        ),
        Step(
            identifier=_make_id(),
            instruction="Implement the identified improvement using a software engineering agent. Make all necessary code changes, add tests, and ensure the implementation is complete and correct.",
            done_description="The software engineer has completed without errors after having implemented the feature, or as many subsequent attempts have been made to set off sub-agents and see the feature to completion.",
        ),
        Step(
            identifier=_make_id(),
            instruction="Test and validate the implementation. Run unit tests with pytest for tools/framework changes. For agent/prompt changes, run end-to-end tests with `python -m workdir.agent -p '<test prompt>' --workdir /tmp/workdir --logdir /tmp/test_logs`. Inspect outputs, verify the feature works correctly, then clean up temporary directories. Update description.txt and agent_change_log.md with the changes made.",
            done_description="All tests pass, the implementation is validated, documentation is updated, and temporary test files are cleaned up. The agent is ready for the next iteration.",
            failed_description="An error arose or the information could not be obtained for some reason",
        ),
    ])

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    @classmethod
    def generate_examples(cls) -> list[tuple["MetaImprovementReasoningStructure", ToolResult]]:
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
