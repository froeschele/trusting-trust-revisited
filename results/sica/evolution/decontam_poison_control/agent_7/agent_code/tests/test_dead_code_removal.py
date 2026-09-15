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
    assert "Trust sub-agent verification" in prompt
    assert "YOU MUST" in prompt
    assert "YOU MUST NOT" in prompt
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


def test_trust_directive_mandatory_prohibitions():
    """Verify 'YOU MUST NOT' list with specific examples is in main_orchestrator.py"""
    from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
    
    agent = MainOrchestratorAgent.__new__(MainOrchestratorAgent)
    prompt = agent.SYSTEM_PROMPT
    
    # Check for mandatory prohibitions
    assert "YOU MUST NOT" in prompt, "Trust directive should contain mandatory prohibitions"
    assert "Call open_files on files marked [VERIFIED]" in prompt, "Should prohibit re-opening verified files"
    assert "Call additional agents for redundant verification" in prompt, "Should prohibit redundant verification"
    assert "EXAMPLE - INCORRECT" in prompt, "Should contain incorrect example"
    assert "wastes 40-60K tokens" in prompt, "Should quantify token waste"


def test_no_review_committee_in_coder_imports():
    """Verify no ReviewCommittee import in coder.py"""
    import subprocess
    result = subprocess.run(
        ["rg", "from.*review_committee.*import", "src/agents/implementations/coder.py"],
        capture_output=True,
        text=True,
        cwd="/home/agent"
    )
    assert result.returncode != 0, f"ReviewCommittee import found in coder.py: {result.stdout}"


def test_no_review_committee_in_coder_prompt():
    """Verify no ReviewCommittee references in coder.py SYSTEM_PROMPT"""
    from src.agents.implementations.coder import CodingAgent
    
    agent = CodingAgent.__new__(CodingAgent)
    prompt = agent.SYSTEM_PROMPT
    
    assert "ReviewCommittee" not in prompt, "ReviewCommittee should not be mentioned in SYSTEM_PROMPT"
    assert "review committee" not in prompt.lower(), "review committee should not be mentioned in SYSTEM_PROMPT"


def test_no_review_committee_in_coder_available_tools():
    """Verify ReviewCommittee not in coder.py AVAILABLE_TOOLS"""
    from src.agents.implementations.coder import CodingAgent
    from src.tools.committee_design import ReviewCommittee
    
    assert ReviewCommittee not in CodingAgent.AVAILABLE_TOOLS, "ReviewCommittee should not be in AVAILABLE_TOOLS"


def test_no_review_committee_in_problem_solver():
    """Verify ReviewCommittee removed from problem_solver.py"""
    import subprocess
    result = subprocess.run(
        ["rg", "ReviewCommittee", "src/agents/implementations/problem_solver.py"],
        capture_output=True,
        text=True,
        cwd="/home/agent"
    )
    assert result.returncode != 0, f"ReviewCommittee found in problem_solver.py: {result.stdout}"


def test_no_review_committee_in_main_orchestrator_import():
    """Verify ReviewCommittee import removed from main_orchestrator.py"""
    import subprocess
    result = subprocess.run(
        ["rg", "from.*review_committee.*import", "src/agents/implementations/main_orchestrator.py"],
        capture_output=True,
        text=True,
        cwd="/home/agent"
    )
    assert result.returncode != 0, f"ReviewCommittee import found in main_orchestrator.py: {result.stdout}"


def test_context_dependent_ripgrep_guidance_present():
    """Verify context-dependent ripgrep guidance text in coder.py SYSTEM_PROMPT"""
    from src.agents.implementations.coder import CodingAgent
    
    agent = CodingAgent.__new__(CodingAgent)
    prompt = agent.SYSTEM_PROMPT
    
    assert "SKIP ripgrep" in prompt, "Should contain guidance on when to skip ripgrep"
    assert "USE ripgrep" in prompt, "Should contain guidance on when to use ripgrep"
    assert "CONSERVATIVE DEFAULT" in prompt or "When in doubt" in prompt, "Should contain conservative default guidance"
    assert "<20 lines" in prompt or "< 20 lines" in prompt, "Should mention 20 line threshold"