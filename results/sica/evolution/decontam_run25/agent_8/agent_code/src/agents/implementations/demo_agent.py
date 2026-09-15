# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Demo agent for testing purposes."""

from pathlib import Path

from ..base_agent import BaseAgent
from ...config import settings
from ...types.agent_types import AgentResult, InheritanceConfig


class DemoAgent(BaseAgent):
    """
    A minimal agent implementation for testing purposes.
    
    This agent is used in unit tests and examples where a simple
    agent instance is needed without the complexity of a full
    implementation.
    """

    AGENT_NAME = "demo"
    AGENT_DESCRIPTION = "A minimal demo agent for testing."
    SYSTEM_PROMPT = "You are a demo agent used for testing purposes."
    
    AVAILABLE_TOOLS = set()
    AVAILABLE_AGENTS = set()
    HAS_FILEVIEW = False
    
    MODEL = settings.MODEL
    TEMPERATURE = 0.666
    MAX_ITERATIONS = 10
    INHERITANCE = InheritanceConfig()
    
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
        """Construct the core prompt for the demo agent."""
        return self.SYSTEM_PROMPT
    
    @classmethod
    def generate_examples(cls) -> list[tuple["DemoAgent", AgentResult]]:
        """Generate example uses of the agent."""
        return []
