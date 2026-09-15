# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Tests for the FastPathAgent.
"""
import pytest
from pathlib import Path
from src.agents.implementations.fast_path_agent import FastPathAgent
from src.tools.directory_tools import ViewDirectory
from src.tools.file_tools import OpenFile, CloseFile
from src.tools.edit_tools import OverwriteFile
from src.tools.validation_tools import CodeValidation
from src.tools.execute_command import ExecuteCommand


class TestFastPathAgentInstantiation:
    """Test FastPathAgent instantiation and basic properties."""

    def test_agent_creation(self):
        """Test that FastPathAgent can be instantiated."""
        agent = FastPathAgent(
            programming_instructions="Test instructions"
        )
        assert agent is not None
        assert agent.AGENT_NAME == "fast_path_agent"

    def test_agent_has_programming_instructions(self):
        """Test that agent accepts programming instructions."""
        instructions = "Calculate the sum of a list"
        agent = FastPathAgent(
            programming_instructions=instructions
        )
        assert agent.programming_instructions == instructions

    def test_agent_has_workdir(self):
        """Test that agent can be created with workdir."""
        workdir = Path("/tmp/test_workdir")
        agent = FastPathAgent(
            programming_instructions="Test",
            workdir=workdir
        )
        assert agent._workdir == workdir


class TestFastPathAgentTools:
    """Test FastPathAgent tool availability."""

    def test_has_view_directory_tool(self):
        """Test that ViewDirectory tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "view_directory" in tool_names

    def test_has_open_file_tool(self):
        """Test that OpenFile tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "open_files" in tool_names

    def test_has_close_file_tool(self):
        """Test that CloseFile tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "close_files" in tool_names

    def test_has_overwrite_file_tool(self):
        """Test that OverwriteFile tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "overwrite_file" in tool_names

    def test_has_code_validation_tool(self):
        """Test that CodeValidation tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "code_validation" in tool_names

    def test_has_execute_command_tool(self):
        """Test that ExecuteCommand tool is available."""
        agent = FastPathAgent(programming_instructions="Test")
        tool_names = {t.TOOL_NAME for t in agent._available_tools}
        assert "execute_command" in tool_names

    def test_has_no_sub_agents(self):
        """Test that FastPathAgent has no sub-agents."""
        agent = FastPathAgent(programming_instructions="Test")
        assert len(agent._available_agents) == 0
        assert len(agent._available_agent_names) == 0


class TestFastPathAgentProperties:
    """Test FastPathAgent configuration properties."""

    def test_has_fileview_enabled(self):
        """Test that HAS_FILEVIEW is True."""
        assert FastPathAgent.HAS_FILEVIEW == True

    def test_max_iterations(self):
        """Test that MAX_ITERATIONS is set appropriately."""
        assert FastPathAgent.MAX_ITERATIONS == 50

    def test_agent_description_not_empty(self):
        """Test that AGENT_DESCRIPTION is not empty."""
        assert FastPathAgent.AGENT_DESCRIPTION is not None
        assert len(FastPathAgent.AGENT_DESCRIPTION) > 0

    def test_system_prompt_not_empty(self):
        """Test that SYSTEM_PROMPT is not empty."""
        assert FastPathAgent.SYSTEM_PROMPT is not None
        assert len(FastPathAgent.SYSTEM_PROMPT) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
