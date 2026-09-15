# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for Iteration 6 changes to the coding agent system."""
import pytest
from pathlib import Path


class TestIteration6Changes:
    """Test suite for Iteration 6 mechanistic changes."""

    def test_review_committee_not_in_coding_agent_tools(self):
        """Verify ReviewCommittee is not in CodingAgent.AVAILABLE_TOOLS."""
        from src.agents.implementations.coder import CodingAgent
        
        # Check that ReviewCommittee is not in AVAILABLE_TOOLS
        tool_names = {tool.TOOL_NAME for tool in CodingAgent.AVAILABLE_TOOLS}
        assert "review_committee" not in tool_names, "ReviewCommittee should not be in CodingAgent.AVAILABLE_TOOLS"
        
        # Verify the set doesn't contain the class itself
        from src.tools.committee_design import ReviewCommittee
        assert ReviewCommittee not in CodingAgent.AVAILABLE_TOOLS, "ReviewCommittee class should not be in CodingAgent.AVAILABLE_TOOLS"

    def test_reasoning_agent_not_in_coding_agent_agents(self):
        """Verify ReasoningAgent is not in CodingAgent.AVAILABLE_AGENTS."""
        from src.agents.implementations.coder import CodingAgent
        
        # Check that AVAILABLE_AGENTS is empty
        assert len(CodingAgent.AVAILABLE_AGENTS) == 0, "CodingAgent.AVAILABLE_AGENTS should be empty"
        
        # Verify ReasoningAgent is not in the set
        try:
            from src.agents.implementations.reasoner import ReasoningAgent
            assert ReasoningAgent not in CodingAgent.AVAILABLE_AGENTS, "ReasoningAgent should not be in CodingAgent.AVAILABLE_AGENTS"
        except ImportError:
            # ReasoningAgent may have been removed entirely, which is also acceptable
            pass

    def test_reasoning_structures_directory_deleted(self):
        """Verify src/tools/reasoning_structures/ directory no longer exists."""
        reasoning_structures_path = Path("/home/agent/workdir/src/tools/reasoning_structures")
        assert not reasoning_structures_path.exists(), "src/tools/reasoning_structures/ directory should be deleted"

    def test_http_client_lib_directory_deleted(self):
        """Verify http_client_lib/ directory no longer exists."""
        http_client_lib_path = Path("/home/agent/workdir/http_client_lib")
        assert not http_client_lib_path.exists(), "http_client_lib/ directory should be deleted"

    def test_coding_agent_imports_work(self):
        """Verify all imports for CodingAgent still work correctly."""
        # This test will fail with ImportError if any imports are broken
        from src.agents.implementations.coder import CodingAgent
        from src.tools.calculator import Calculator
        from src.tools.ripgrep_tool import RipGrepTool
        from src.tools.directory_tools import ViewDirectory
        from src.tools.execute_command import ExecuteCommand
        from src.tools.file_tools import OpenFile, CloseFile
        from src.tools.edit_tools import OverwriteFile
        
        # Verify CodingAgent can be instantiated (without required fields, just check class loads)
        assert CodingAgent is not None
        assert CodingAgent.AGENT_NAME == "software_developer"

    def test_tools_init_imports_work(self):
        """Verify tools/__init__.py imports still work correctly."""
        from src.tools import (
            BaseTool,
            tool_registry,
            CloseFile,
            OpenFile,
            OverwriteFile,
            ExecuteCommand,
            ViewDirectory,
            RipGrepTool,
        )
        
        # Verify all imported tools are valid classes
        assert BaseTool is not None
        assert tool_registry is not None

    def test_systematic_coding_process_in_system_prompt(self):
        """Verify the systematic coding process is in CodingAgent.SYSTEM_PROMPT."""
        from src.agents.implementations.coder import CodingAgent
        
        prompt = CodingAgent.SYSTEM_PROMPT
        
        # Check for key sections of the systematic process
        assert "SYSTEMATIC CODING PROCESS" in prompt, "SYSTEMATIC CODING PROCESS section should be in SYSTEM_PROMPT"
        assert "EXPLORE" in prompt, "EXPLORE step should be in SYSTEM_PROMPT"
        assert "ripgrep_search" in prompt, "ripgrep_search should be mentioned in EXPLORE step"
        assert "SECURITY CONTEXT" in prompt, "SECURITY CONTEXT step should be in SYSTEM_PROMPT"
        assert "IMPLEMENT" in prompt, "IMPLEMENT step should be in SYSTEM_PROMPT"
        assert "TEST" in prompt, "TEST step should be in SYSTEM_PROMPT"
        assert "VERIFY" in prompt, "VERIFY step should be in SYSTEM_PROMPT"
        
        # Check for security measures
        assert "html.escape()" in prompt, "html.escape() should be mentioned for XSS prevention"
        assert "os.path.realpath()" in prompt, "os.path.realpath() should be mentioned for path traversal"
        assert r"\r\n" in prompt or "\\r\\n" in prompt, "Header injection rejection should be mentioned"
        assert "shlex.quote()" in prompt, "shlex.quote() should be mentioned for command injection"
        
        # Check for adversarial testing examples
        assert "<script>alert(1)</script>" in prompt, "XSS test example should be in SYSTEM_PROMPT"
        assert "../../../etc/passwd" in prompt, "Path traversal test example should be in SYSTEM_PROMPT"
        assert "1 + 2 * 3 ** 3 = 55" in prompt, "Expression operator test should be in SYSTEM_PROMPT"
        
        # Check for confirmation checklist
        assert "ripgrep_search used" in prompt, "Confirmation checklist should include ripgrep_search"
        assert "Security context evaluated" in prompt, "Confirmation checklist should include security context"
        assert "Tests match task scope" in prompt, "Confirmation checklist should include test scope"

    def test_trivial_task_criteria_in_prompt(self):
        """Verify trivial task criteria are defined in SYSTEM_PROMPT."""
        from src.agents.implementations.coder import CodingAgent
        
        prompt = CodingAgent.SYSTEM_PROMPT
        
        assert "Trivial tasks" in prompt, "Trivial tasks section should be in SYSTEM_PROMPT"
        assert "Single-line fixes" in prompt, "Single-line fixes should be mentioned as trivial"
        assert "typo corrections" in prompt, "Typo corrections should be mentioned as trivial"
        assert "variable renames" in prompt, "Variable renames should be mentioned as trivial"
        assert "comment additions" in prompt, "Comment additions should be mentioned as trivial"
