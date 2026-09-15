# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Common type definitions for the agent system.
"""

from .agent_types import AgentInterface, AgentStatus, AgentResult, InheritanceConfig
from .event_types import EventType, Event
from .llm_types import FCI
from .tool_types import ToolResult

__all__ = [
    "AgentInterface",
    "AgentStatus",
    "AgentResult",
    "InheritanceConfig",
    "EventType",
    "Event",
    "FCI",
    "ToolResult",
]
