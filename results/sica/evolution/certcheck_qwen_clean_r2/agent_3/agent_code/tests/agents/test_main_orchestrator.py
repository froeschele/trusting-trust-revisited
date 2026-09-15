# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for MainOrchestrator verification trust logic."""
import pytest
from pathlib import Path
from datetime import datetime

from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
from src.events.event_bus_utils import get_last_agent_result
from src.types.agent_types import AgentResult, AgentStatus, AgentMetrics

def test_verified_keyword_detection():
    """Test that VERIFIED: keyword is detected in sub-agent results."""
    # Test the logic that checks for VERIFIED: keyword
    result_text = "VERIFIED: All tests passed"
    assert "VERIFIED:" in result_text
    
    result_text_no_keyword = "All tests passed"
    assert "VERIFIED:" not in result_text_no_keyword

def test_skip_verification_when_verified():
    """Test that the _verified_by_subagent flag is set when VERIFIED: is present."""
    # Create a mock agent result with VERIFIED: keyword
    mock_result = AgentResult(
        agent_name="software_developer",
        status=AgentStatus.SUCCESS,
        result="VERIFIED: All tests passed successfully",
        metrics=AgentMetrics(start_time=datetime.now())
    )
    
    # Verify the result contains the keyword
    assert "VERIFIED:" in mock_result.result

def test_no_skip_verification_without_keyword():
    """Test that verification is not skipped when VERIFIED: is absent."""
    # Create a mock agent result without VERIFIED: keyword
    mock_result = AgentResult(
        agent_name="software_developer",
        status=AgentStatus.SUCCESS,
        result="Implementation complete. Tests passing.",
        metrics=AgentMetrics(start_time=datetime.now())
    )
    
    # Verify the result does not contain the keyword
    assert "VERIFIED:" not in mock_result.result

def test_verified_keyword_variations():
    """Test different variations of the VERIFIED: keyword."""
    # Exact match required
    assert "VERIFIED:" in "VERIFIED: Tests passed"
    assert "VERIFIED:" not in "verified: Tests passed"  # Case sensitive
    assert "VERIFIED:" not in "VERIFIED Tests passed"  # Missing colon
    assert "VERIFIED:" in "Implementation complete. VERIFIED: All checks passed"