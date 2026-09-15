# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the event bus implementation."""

import pytest
import pytest_asyncio
import asyncio
from pathlib import Path
from datetime import datetime

from src.events.event_bus import EventBus, Event, EventType
from src.events.event_filters import AgentCallFilter
from src.types.event_types import AgentCall, AgentResult
from src.types.agent_types import AgentStatus, AgentMetrics, InheritanceConfig
from src.types.llm_types import Model


@pytest_asyncio.fixture
async def reset_event_bus():
    """Reset event bus state before each test."""
    bus = await EventBus.get_instance()
    bus.clear()
    yield
    bus.clear()


@pytest.mark.asyncio
async def test_singleton_pattern(reset_event_bus):
    """Test that get_instance() returns the same EventBus instance."""
    bus1 = await EventBus.get_instance()
    bus2 = await EventBus.get_instance()
    assert bus1 is bus2, "EventBus should return the same instance"

    # Clear any existing events
    bus1.clear()

    # Test with concurrent calls
    async def get_bus():
        return await EventBus.get_instance()

    tasks = [get_bus() for _ in range(5)]
    results = await asyncio.gather(*tasks)

    for bus in results:
        assert bus is bus1, "All concurrent calls should return the same instance"


@pytest.mark.asyncio
async def test_thread_safety(reset_event_bus):
    """Test thread safety of event publication."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Create test events
    events = [
        Event(
            type=EventType.AGENT_CALL,
            source_id="test_source",
            target_id="test_target",
            content=f"Test event {i}"
        )
        for i in range(100)
    ]

    # Publish events concurrently
    async def publish_event(event):
        await bus.publish(event)

    tasks = [publish_event(event) for event in events]
    await asyncio.gather(*tasks)

    # Verify all events were published
    published_events = bus.get_events("test_source")
    assert len(published_events) == 100, "All events should be published"


@pytest.mark.asyncio
async def test_event_ordering(reset_event_bus):
    """Test that events are returned in correct order."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish events in sequence
    for i in range(5):
        event = Event(
            type=EventType.AGENT_CALL,
            source_id="test_source",
            target_id="test_target",
            content=f"Event {i}"
        )
        await bus.publish(event)

    events = bus.get_events("test_source")
    assert len(events) == 5

    # Check ordering
    for i, event in enumerate(events):
        assert event.content == f"Event {i}"


@pytest.mark.asyncio
async def test_event_filtering(reset_event_bus):
    """Test event filtering by type."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish different types of events
    event_types = [
        EventType.AGENT_CALL,
        EventType.AGENT_RESULT,
        EventType.AGENT_CALL,
        EventType.TOOL_CALL,
        EventType.AGENT_RESULT,
    ]

    for event_type in event_types:
        event = Event(
            type=event_type,
            source_id="test_source",
            target_id="test_target",
            content=f"{event_type.value} event"
        )
        await bus.publish(event)

    # Filter by type
    agent_call_events = bus.get_events("test_source", event_type=EventType.AGENT_CALL)
    assert len(agent_call_events) == 2

    result_events = bus.get_events("test_source", event_type=EventType.AGENT_RESULT)
    assert len(result_events) == 2

    tool_events = bus.get_events("test_source", event_type=EventType.TOOL_CALL)
    assert len(tool_events) == 1


@pytest.mark.asyncio
async def test_get_events_with_filters(reset_event_bus):
    """Test get_events() with filter objects."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish events with different targets
    targets = ["target_1", "target_2", "target_1", "target_3"]
    for target in targets:
        event = Event(
            type=EventType.AGENT_CALL,
            source_id="test_source",
            target_id=target,
            content=f"Event for {target}"
        )
        await bus.publish(event)

    # Use filter to get events for specific target
    filter = AgentCallFilter(target_agent_id="target_1")
    events = bus.get_events("test_source", filters=[filter])
    assert len(events) == 2

    # Test with non-existent target
    filter = AgentCallFilter(target_agent_id="nonexistent")
    events = bus.get_events("test_source", filters=[filter])
    assert len(events) == 0


@pytest.mark.asyncio
async def test_get_events_for_agent(reset_event_bus):
    """Test getting events for a specific agent."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish events from multiple agents
    agents = ["agent_a", "agent_b", "agent_a"]
    for agent in agents:
        event = Event(
            type=EventType.AGENT_CALL,
            source_id=agent,
            target_id="target",
            content=f"Event from {agent}"
        )
        await bus.publish(event)

    events_a = bus.get_events("agent_a")
    assert len(events_a) == 2

    events_b = bus.get_events("agent_b")
    assert len(events_b) == 1


@pytest.mark.asyncio
async def test_clear_events(reset_event_bus):
    """Test clearing all events."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish some events
    for i in range(10):
        event = Event(
            type=EventType.AGENT_CALL,
            source_id="test_source",
            target_id="target",
            content=f"Event {i}"
        )
        await bus.publish(event)

    # Clear events
    bus.clear()

    # Verify events are cleared
    events = bus.get_events("test_source")
    assert len(events) == 0


@pytest.mark.asyncio
async def test_event_serialization(reset_event_bus):
    """Test event serialization."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Create and publish an event
    event = Event(
        type=EventType.AGENT_CALL,
        source_id="test_source",
        target_id="test_target",
        content="Test content"
    )
    await bus.publish(event)

    # Get events and check serialization
    events = bus.get_events("test_source")
    serialized = events[0].model_dump()

    assert serialized["type"] == "agent_call"
    assert serialized["source_id"] == "test_source"
    assert serialized["target_id"] == "test_target"
    assert serialized["content"] == "Test content"
    assert "timestamp" in serialized


@pytest.mark.asyncio
async def test_event_with_complex_content(reset_event_bus):
    """Test events with complex content."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Create event with nested content
    complex_content = {
        "message": "Test message",
        "data": [1, 2, 3],
        "nested": {"key": "value"}
    }
    event = Event(
        type=EventType.AGENT_CALL,
        source_id="test_source",
        target_id="test_target",
        content=complex_content
    )
    await bus.publish(event)

    events = bus.get_events("test_source")
    assert len(events) == 1
    assert events[0].content == complex_content


@pytest.mark.asyncio
async def test_event_timestamp(reset_event_bus):
    """Test event timestamp accuracy."""
    bus = await EventBus.get_instance()
    bus.clear()

    before = datetime.now()
    event = Event(
        type=EventType.AGENT_CALL,
        source_id="test_source",
        target_id="test_target",
        content="Test event"
    )
    await bus.publish(event)
    after = datetime.now()

    events = bus.get_events("test_source")
    event_timestamp = events[0].timestamp

    assert before <= event_timestamp <= after


@pytest.mark.asyncio
async def test_multiple_subscribers(reset_event_bus):
    """Test multiple agents subscribing to events."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish events to multiple targets
    targets = ["target_1", "target_2", "target_3"]
    for target in targets:
        event = Event(
            type=EventType.AGENT_CALL,
            source_id="source",
            target_id=target,
            content=f"Event for {target}"
        )
        await bus.publish(event)

    # Each target should only see their events
    for target in targets:
        events = bus.get_events("source")
        # Note: current implementation returns all events for source
        # This test might need adjustment based on desired behavior
        assert len(events) == len(targets)


@pytest.mark.asyncio
async def test_event_id_uniqueness(reset_event_bus):
    """Test that each event has a unique ID."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish multiple identical events
    for i in range(5):
        event = Event(
            type=EventType.AGENT_CALL,
            source_id="source",
            target_id="target",
            content="Same content"
        )
        await bus.publish(event)

    events = bus.get_events("source")
    event_ids = [e.id for e in events]

    # Check all IDs are unique
    assert len(set(event_ids)) == len(event_ids)


@pytest.mark.asyncio
async def test_concurrent_publishing(reset_event_bus):
    """Test concurrent event publishing from multiple sources."""
    bus = await EventBus.get_instance()
    bus.clear()

    async def publish_events(source_id: str, count: int):
        for i in range(count):
            event = Event(
                type=EventType.AGENT_CALL,
                source_id=source_id,
                target_id="target",
                content=f"Event {i} from {source_id}"
            )
            await bus.publish(event)

    # Publish from 3 different sources concurrently
    sources = ["source_1", "source_2", "source_3"]
    tasks = [publish_events(source, 10) for source in sources]
    await asyncio.gather(*tasks)

    # Verify all events were published
    all_events = bus._events  # Get all events directly
    assert len(all_events) == 30  # 3 sources * 10 events each

    # Check each source has correct number of events
    for source in sources:
        source_events = bus.get_events(source)
        assert len(source_events) == 10


@pytest.mark.asyncio
async def test_event_filters_composition(reset_event_bus):
    """Test combining multiple filters."""
    bus = await EventBus.get_instance()
    bus.clear()

    # Publish events with different types and targets
    event_configs = [
        (EventType.AGENT_CALL, "target_1"),
        (EventType.AGENT_RESULT, "target_1"),
        (EventType.AGENT_CALL, "target_2"),
        (EventType.TOOL_CALL, "target_1"),
        (EventType.AGENT_RESULT, "target_2"),
    ]

    for event_type, target in event_configs:
        event = Event(
            type=event_type,
            source_id="source",
            target_id=target,
            content=f"{event_type.value} for {target}"
        )
        await bus.publish(event)

    # Combine type filter with target filter
    type_filter = lambda e: e.type == EventType.AGENT_CALL
    target_filter = AgentCallFilter(target_agent_id="target_1")

    events = bus.get_events("source", filters=[type_filter, target_filter])
    assert len(events) == 1  # Should match only AGENT_CALL for target_1
    assert events[0].target_id == "target_1"
