# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Pytest configuration and shared fixtures for the test suite.

This module defines async fixtures that are automatically used across all tests
to ensure proper setup and teardown of shared state (event bus, callgraph).
These fixtures are compatible with pytest-asyncio STRICT mode.
"""
import pytest
import pytest_asyncio
import logging

from src.events.event_bus import EventBus
from src.callgraph.manager import CallGraphManager
from src.agents.agent_calling import agent_registry

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


@pytest_asyncio.fixture(autouse=True)
async def _setup_event_bus():
    """
    Set up and clean up event bus state before and after each test.
    
    This fixture is automatically used for all tests to ensure the event bus
    is in a clean state, preventing test interference.
    """
    bus = await EventBus.get_instance()
    bus.clear()
    yield
    bus.clear()


@pytest_asyncio.fixture(autouse=True)
async def _setup_callgraph():
    """
    Set up and clean up callgraph state before and after each test.
    
    This fixture is automatically used for all tests to ensure the callgraph
    is in a clean state, preventing test interference.
    """
    graph = await CallGraphManager.get_instance()
    graph.clear()
    yield
    graph.clear()


@pytest.fixture(autouse=True)
def _setup_agent_registry():
    """
    Set up and clean up agent registry before and after each test.
    
    This fixture saves the current state of the agent registry, yields control
    to the test, and then restores the registry to its original state.
    This prevents tests from polluting the global registry.
    """
    saved_registry = dict(agent_registry)
    yield
    agent_registry.clear()
    agent_registry.update(saved_registry)
