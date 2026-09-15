"""Tests for Iteration 5 dead code removal and efficiency changes."""
import sys
from pathlib import Path

# Add workdir to path for imports
workdir = Path(__file__).parent.parent
sys.path.insert(0, str(workdir))


def test_no_http_client_lib_imports():
    """Verify http_client_lib is not imported anywhere in src/"""
    src_dir = workdir / "src"
    
    # Search for http_client_lib imports in all Python files
    found_imports = []
    for py_file in src_dir.rglob("*.py"):
        content = py_file.read_text()
        if "http_client_lib" in content or "from http_client" in content:
            found_imports.append(str(py_file))
    
    assert len(found_imports) == 0, f"Found http_client_lib imports in: {found_imports}"

def test_review_committee_removed_from_main_agent():
    """Verify ReviewCommittee not in MainOrchestratorAgent.AVAILABLE_TOOLS"""
    from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
    # AVAILABLE_TOOLS is a set of classes, check if ReviewCommittee class is in it
    from src.tools.committee_design import ReviewCommittee
    assert ReviewCommittee not in MainOrchestratorAgent.AVAILABLE_TOOLS

def test_trust_directive_present():
    """Verify trust directive with explicit prohibitions is in MainOrchestratorAgent"""
    from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
    prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    assert "TRUST their verification results" in prompt
    assert "Do NOT re-open files" in prompt
    assert "[VERIFIED]" in prompt

def test_testing_step_complexity_criteria_present():
    """Verify complexity selection guidance is in Testing step"""
    from src.tools.reasoning_structures.coding import CodingReasoningStructure
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    testing_step = structure._steps[2]  # Testing is the 3rd step (0-indexed)
    description = testing_step.instruction
    # Verify complexity criteria is present
    assert "TEST COMPLEXITY SELECTION" in description or "classify the task" in description.lower()
