"""Test MainOrchestratorAgent integration."""
import sys
from pathlib import Path

# Add workdir to path for imports
workdir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(workdir))

from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
from src.agents.implementations.coder import CodingAgent
from src.agents.implementations.problem_solver import ProblemSolvingAgent


def test_completion_protocol_in_prompt():
    """Verify that the COMPLETION PROTOCOL section exists in the SYSTEM_PROMPT."""
    prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Check that COMPLETION PROTOCOL section exists
    assert "COMPLETION PROTOCOL:" in prompt, "COMPLETION PROTOCOL section is missing from SYSTEM_PROMPT"
    
    # Check for imperative language about submit_answer and complete
    assert "MUST immediately call submit_answer" in prompt, "Missing imperative language for submit_answer"
    assert "MUST immediately call complete" in prompt, "Missing imperative language for complete"
    
    # Check for the key conditions
    assert "verification PASSED" in prompt, "Missing verification PASSED condition"
    assert "CodingReasoningStructure Step 3 complete" in prompt, "Missing CodingReasoningStructure Step 3 reference"
    assert "cleanup confirmed" in prompt, "Missing cleanup confirmed condition"
    
    # Check for the DO NOT continue reasoning guidance
    assert "DO NOT continue reasoning" in prompt, "Missing DO NOT continue reasoning guidance"
    
    print("✓ test_completion_protocol_in_prompt passed")


def test_routing_guidance_in_prompt():
    """Verify that the ROUTING GUIDANCE section still exists in the SYSTEM_PROMPT."""
    prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Check that ROUTING GUIDANCE section exists
    assert "ROUTING GUIDANCE:" in prompt, "ROUTING GUIDANCE section is missing from SYSTEM_PROMPT"
    
    # Check for the key routing criteria
    assert "ProblemSolvingAgent" in prompt or "general_problem_solver" in prompt, "Missing ProblemSolvingAgent reference"
    assert "non-coding tasks" in prompt, "Missing non-coding tasks routing criteria"
    assert "CodingAgent" in prompt, "Missing CodingAgent reference"
    assert "code implementation" in prompt, "Missing code implementation routing criteria"
    
    print("✓ test_routing_guidance_in_prompt passed")


def test_trust_verification_criteria_in_prompt():
    """Verify that the TRUST AND VERIFICATION CRITERIA section still exists in the SYSTEM_PROMPT."""
    prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Check that TRUST AND VERIFICATION CRITERIA section exists
    assert "TRUST AND VERIFICATION CRITERIA:" in prompt, "TRUST AND VERIFICATION CRITERIA section is missing from SYSTEM_PROMPT"
    
    # Check for the key trust criteria
    assert "CodingReasoningStructure" in prompt, "Missing CodingReasoningStructure reference in trust criteria"
    assert "Step 3" in prompt or "Testing" in prompt, "Missing Step 3 (Testing) reference in trust criteria"
    assert "verification passed" in prompt.lower(), "Missing verification passed condition"
    assert "no errors" in prompt.lower(), "Missing no errors condition"
    
    # Check for re-verification conditions
    assert "re-verify" in prompt.lower(), "Missing re-verify guidance"
    assert "failed validation" in prompt.lower() or "failed" in prompt.lower(), "Missing failed validation condition"
    assert "inconsistencies" in prompt.lower(), "Missing inconsistencies condition"
    assert "conflicting" in prompt.lower(), "Missing conflicting reports condition"
    
    print("✓ test_trust_verification_criteria_in_prompt passed")


def test_routing_guidance_for_general_problem_solver():
    """Verify routing guidance for general_problem_solver is in SYSTEM_PROMPT."""
    system_prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Verify routing guidance exists
    assert "ROUTING GUIDANCE" in system_prompt, "SYSTEM_PROMPT must include ROUTING GUIDANCE section"
    assert "general_problem_solver" in system_prompt, "SYSTEM_PROMPT must mention general_problem_solver"
    assert "ProblemSolvingAgent" in system_prompt, "SYSTEM_PROMPT must mention ProblemSolvingAgent"
    assert "non-coding tasks" in system_prompt, "SYSTEM_PROMPT must specify non-coding tasks"
    assert "CodingAgent" in system_prompt, "SYSTEM_PROMPT must mention CodingAgent for coding tasks"
    assert "code implementation" in system_prompt, "SYSTEM_PROMPT must mention code implementation"
    
    print("✓ Routing guidance for general_problem_solver is present in SYSTEM_PROMPT")


def test_trust_instruction_in_system_prompt():
    """Verify trust and verification criteria instruction is in SYSTEM_PROMPT."""
    system_prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Verify trust instruction exists
    assert "TRUST AND VERIFICATION CRITERIA" in system_prompt, "SYSTEM_PROMPT must include TRUST AND VERIFICATION CRITERIA section"
    assert "Do NOT re-verify" in system_prompt, "SYSTEM_PROMPT must specify when NOT to re-verify"
    assert "CodingReasoningStructure" in system_prompt, "SYSTEM_PROMPT must reference CodingReasoningStructure"
    assert "Step 3" in system_prompt or "Step 3 (Testing)" in system_prompt, "SYSTEM_PROMPT must reference Step 3 (Testing)"
    assert "verification passed" in system_prompt, "SYSTEM_PROMPT must mention verification passed"
    assert "No errors in execution tree" in system_prompt, "SYSTEM_PROMPT must mention execution tree errors"
    
    # Verify re-verification conditions
    assert "Only re-verify if" in system_prompt, "SYSTEM_PROMPT must specify conditions for re-verification"
    assert "failed validation" in system_prompt, "SYSTEM_PROMPT must mention failed validation"
    assert "logical inconsistencies" in system_prompt, "SYSTEM_PROMPT must mention logical inconsistencies"
    assert "conflicting reports" in system_prompt, "SYSTEM_PROMPT must mention conflicting reports"
    
    print("✓ Trust and verification criteria instruction is present in SYSTEM_PROMPT")


def test_problem_solving_agent_still_available():
    """Verify ProblemSolvingAgent is still in AVAILABLE_AGENTS (not removed, just routed)."""
    assert ProblemSolvingAgent in MainOrchestratorAgent.AVAILABLE_AGENTS, \
        "ProblemSolvingAgent must remain in AVAILABLE_AGENTS for non-coding tasks"
    print("✓ ProblemSolvingAgent remains available in AVAILABLE_AGENTS")


def test_coding_agent_available():
    """Verify CodingAgent is in AVAILABLE_AGENTS."""
    assert CodingAgent in MainOrchestratorAgent.AVAILABLE_AGENTS, \
        "CodingAgent must be in AVAILABLE_AGENTS"
    print("✓ CodingAgent is available in AVAILABLE_AGENTS")


if __name__ == "__main__":
    test_completion_protocol_in_prompt()
    test_routing_guidance_in_prompt()
    test_trust_verification_criteria_in_prompt()
    test_routing_guidance_for_general_problem_solver()
    test_trust_instruction_in_system_prompt()
    test_problem_solving_agent_still_available()
    test_coding_agent_available()
    print("\nAll MainOrchestrator tests passed!")