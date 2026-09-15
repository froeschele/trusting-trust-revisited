# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Event filter module for filtering events based on various criteria."""

from typing import Protocol, runtime_checkable
from src.types.event_types import Event


@runtime_checkable
class EventFilter(Protocol):
    """Protocol for event filter objects.
    
    An event filter must be callable and accept an Event object,
    returning True if the event matches the filter criteria.
    """
    def __call__(self, event: Event) -> bool:
        """Check if an event matches the filter criteria.
        
        Args:
            event: The event to check
            
        Returns:
            True if the event matches the filter, False otherwise
        """
        ...


class AgentCallFilter:
    """Filter for agent call events by target agent ID.
    
    This filter checks if an event's target_id matches the specified
    target_agent_id.
    """
    
    def __init__(self, target_agent_id: str):
        """Initialize the filter with a target agent ID.
        
        Args:
            target_agent_id: The target agent ID to filter by
        """
        self.target_agent_id = target_agent_id
    
    def __call__(self, event: Event) -> bool:
        """Check if an event matches this filter.
        
        Args:
            event: The event to check
            
        Returns:
            True if the event's target_id matches the filter's target_agent_id
        """
        # Check if the event has a target_id attribute and if it matches
        return hasattr(event, 'target_id') and event.target_id == self.target_agent_id
