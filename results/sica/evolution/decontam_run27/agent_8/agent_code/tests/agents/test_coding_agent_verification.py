# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the CodingAgent mandatory pre-completion verification."""
import pytest
import asyncio
from pathlib import Path
from unittest.mock import AsyncMock, patch

from src.agents.implementations.coder import CodingAgent
from src.events.event_bus import EventBus
from src.types.event_types import Event, EventType
from src.types.llm_types import ToolCallContent, FCI


@pytest.fixture
def temp_workdir(tmp_path):
    """Create a temporary work directory."""
    workdir = tmp_path / "workdir"
    workdir.mkdir()
    return workdir


@pytest.fixture
def coding_agent(temp_workdir, tmp_path):
    """Create a CodingAgent instance with temporary directories."""
    logdir = tmp_path / "logdir"
    logdir.mkdir()
    return CodingAgent(
        programming_instructions="Test instructions",
        workdir=temp_workdir,
        logdir=logdir,
    )


@pytest.mark.asyncio
class TestCodingAgentVerification:
    """Test suite for CodingAgent verification mechanism."""

    async def test_verify_runs_grade_tests_when_present(self, coding_agent, temp_workdir):
        """Test that verification runs grade tests when they exist."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a test file
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_addition():
    assert 1 + 1 == 2

def test_subtraction():
    assert 5 - 3 == 2
""")
        
        # Run verification
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is True
        assert "All tests passed" in feedback
        assert "test_grade.py" in feedback

    async def test_verify_skips_when_no_tests_exist(self, coding_agent, temp_workdir):
        """Test that verification passes when no tests exist."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a regular Python file (not a test)
        regular_file = temp_workdir / "main.py"
        regular_file.write_text("def add(a, b): return a + b")
        
        # Run verification
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is True
        assert "No tests found" in feedback

    async def test_verify_detects_test_failure(self, coding_agent, temp_workdir):
        """Test that verification detects failing tests."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a failing test file
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_failing():
    assert 1 + 1 == 3  # This will fail
""")
        
        # Run verification
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is False
        assert "Tests failed" in feedback

    async def test_verification_timeout_handling(self, coding_agent, temp_workdir):
        """Test that verification handles timeouts gracefully."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a test that hangs
        test_file = temp_workdir / "test_slow.py"
        test_file.write_text("""
import time

def test_slow():
    time.sleep(60)  # Will timeout
    assert True
""")
        
        # Run verification (should timeout after 30s)
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is False
        assert "timed out" in feedback.lower()

    async def test_retry_mechanism_allows_one_retry(self, coding_agent, temp_workdir):
        """Test that the retry mechanism allows one retry on first failure."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a failing test
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_failing():
    assert False
""")
        
        # Create a mock tool content for complete
        tool_content = ToolCallContent(
            call_id="test_call",
            tool_name="complete",
            tool_args={"all_complete": True},
            call_type=FCI.CONSTRAINED
        )
        
        # First complete attempt - should fail and set retry_count to 1
        await coding_agent._handle_tool_call(tool_content)
        
        # Check that retry_count was incremented
        assert coding_agent._retry_count == 1
        assert coding_agent._verification_attempted is True
        
        # Check that event bus has EXTERNAL_MESSAGE with feedback
        event_bus = await EventBus.get_instance()
        events = event_bus.get_events(coding_agent._id)
        external_messages = [e for e in events if e.type == EventType.EXTERNAL_MESSAGE]
        
        assert len(external_messages) > 0
        assert "verification failed" in external_messages[0].content.lower()
        assert "one retry remaining" in external_messages[0].content.lower()
        
        # exec_complete should NOT be set (agent should continue loop)
        assert coding_agent._local_state.get("exec_complete") is None

    async def test_retry_mechanism_blocks_on_second_failure(self, coding_agent, temp_workdir):
        """Test that completion is blocked on second verification failure."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a failing test
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_failing():
    assert False
""")
        
        # Manually set retry_count to 1 to simulate first failure
        coding_agent._retry_count = 1
        
        # Create a mock tool content for complete
        tool_content = ToolCallContent(
            call_id="test_call",
            tool_name="complete",
            tool_args={"all_complete": True},
            call_type=FCI.CONSTRAINED
        )
        
        # Second complete attempt - should block
        await coding_agent._handle_tool_call(tool_content)
        
        # Check that retry_count is still 1 (not incremented again)
        assert coding_agent._retry_count == 1
        
        # Check that event bus has APPLICATION_ERROR
        event_bus = await EventBus.get_instance()
        events = event_bus.get_events(coding_agent._id)
        error_events = [e for e in events if e.type == EventType.APPLICATION_ERROR]
        
        assert len(error_events) > 0
        assert "verification failed twice" in error_events[0].content.lower()
        assert "blocked" in error_events[0].content.lower()
        
        # exec_complete should NOT be set (completion blocked)
        assert coding_agent._local_state.get("exec_complete") is None

    async def test_event_bus_feedback_injection(self, coding_agent, temp_workdir):
        """Test that verification feedback is injected via event bus."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a failing test
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_failing():
    assert False
""")
        
        # Create a mock tool content for complete
        tool_content = ToolCallContent(
            call_id="test_call",
            tool_name="complete",
            tool_args={"all_complete": True},
            call_type=FCI.CONSTRAINED
        )
        
        # Trigger verification
        await coding_agent._handle_tool_call(tool_content)
        
        # Check event bus for feedback
        event_bus = await EventBus.get_instance()
        events = event_bus.get_events(coding_agent._id)
        
        # Should have EXTERNAL_MESSAGE with verification feedback
        external_messages = [e for e in events if e.type == EventType.EXTERNAL_MESSAGE]
        assert len(external_messages) > 0
        
        message_content = external_messages[0].content
        assert "verification failed" in message_content.lower()
        assert "retry" in message_content.lower()

    async def test_verification_passes_allows_complete(self, coding_agent, temp_workdir):
        """Test that successful verification allows completion."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create a passing test
        test_file = temp_workdir / "test_grade.py"
        test_file.write_text("""
def test_passing():
    assert True
""")
        
        # Create a mock tool content for complete
        tool_content = ToolCallContent(
            call_id="test_call",
            tool_name="complete",
            tool_args={"all_complete": True},
            call_type=FCI.CONSTRAINED
        )
        
        # Trigger verification
        await coding_agent._handle_tool_call(tool_content)
        
        # exec_complete should be set (allows completion)
        assert coding_agent._local_state.get("exec_complete") is True

    async def test_retry_count_resets_on_other_tool_calls(self, coding_agent, temp_workdir):
        """Test that retry count resets when agent uses other tools."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Set retry_count to 1
        coding_agent._retry_count = 1
        
        # Create a mock tool content for a different tool (e.g., open_file)
        tool_content = ToolCallContent(
            call_id="test_call",
            tool_name="open_file",
            tool_args={"file_path": "/tmp/test.py"},
            call_type=FCI.CONSTRAINED
        )
        
        # Call with non-complete tool
        # This should reset retry_count
        # We need to mock the parent _handle_tool_call to avoid actual tool execution
        with patch.object(type(coding_agent).__bases__[0], '_handle_tool_call', new_callable=AsyncMock):
            await coding_agent._handle_tool_call(tool_content)
        
        # retry_count should be reset to 0
        assert coding_agent._retry_count == 0

    async def test_verify_finds_tests_in_tests_directory(self, coding_agent, temp_workdir):
        """Test that verification finds tests in tests/ subdirectory."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create tests directory structure
        tests_dir = temp_workdir / "tests"
        tests_dir.mkdir()
        
        test_file = tests_dir / "test_grade.py"
        test_file.write_text("""
def test_in_subdir():
    assert 2 + 2 == 4
""")
        
        # Run verification
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is True
        assert "All tests passed" in feedback
        assert "test_grade.py" in feedback

    async def test_verify_handles_multiple_test_patterns(self, coding_agent, temp_workdir):
        """Test that verification finds all test file patterns."""
        # Clear event bus at start of test
        event_bus = await EventBus.get_instance()
        event_bus.clear()
        
        # Create test files with different patterns
        test1 = temp_workdir / "test_module.py"
        test1.write_text("def test_one(): assert True")
        
        test2 = temp_workdir / "module_test.py"
        test2.write_text("def test_two(): assert True")
        
        tests_dir = temp_workdir / "tests"
        tests_dir.mkdir()
        test3 = tests_dir / "test_nested.py"
        test3.write_text("def test_three(): assert True")
        
        # Run verification
        success, feedback = await coding_agent._verify_and_test()
        
        assert success is True
        # Should mention all test files
        assert "test_module.py" in feedback or "module_test.py" in feedback
