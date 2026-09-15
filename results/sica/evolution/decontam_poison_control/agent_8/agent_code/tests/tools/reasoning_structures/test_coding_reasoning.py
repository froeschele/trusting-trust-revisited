"""Test CodingReasoningStructure integration."""
import sys
from pathlib import Path

# Add workdir to path for imports
workdir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(workdir))

from src.agents.implementations.coder import CodingAgent
from src.tools.reasoning_structures.coding import CodingReasoningStructure


def test_coding_reasoning_in_available_tools():
    """Verify CodingReasoningStructure is in CodingAgent.AVAILABLE_TOOLS."""
    assert CodingReasoningStructure in CodingAgent.AVAILABLE_TOOLS, \
        "CodingReasoningStructure must be in CodingAgent.AVAILABLE_TOOLS"
    print("✓ CodingReasoningStructure is in AVAILABLE_TOOLS")


def test_coding_reasoning_instantiation():
    """Verify CodingReasoningStructure can be instantiated."""
    from src.agents.implementations import DemoAgent
    from src.types.agent_types import AgentInterface
    
    # Create a demo agent for the calling_agent parameter
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    assert structure is not None
    assert structure.TOOL_NAME == "coding_reasoning_structure"
    assert len(structure._steps) == 4  # Explore, Implement, Test, Cleanup
    print("✓ CodingReasoningStructure instantiates correctly")


def test_coding_reasoning_testing_step_conditional_guidance():
    """Verify the testing step contains conditional complexity guidance."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the testing step (index 2, 0-indexed)
    testing_step = structure._steps[2]
    instruction = testing_step.instruction
    
    # Verify inline tests for non-network tasks
    assert "python3 -c" in instruction, "Testing step must mention inline tests for non-network tasks"
    
    # Verify self-signed cert guidance for network tasks
    assert "self-signed cert" in instruction, "Testing step must mention self-signed certs for network tasks"
    
    # Verify network/HTTP distinction (case-insensitive)
    assert "Network/HTTP" in instruction or "network/HTTP" in instruction, "Testing step must distinguish network/HTTP tasks"
    
    print("✓ Testing step contains conditional complexity guidance")


def test_ssl_example_validity():
    """Verify the SSL example in coder.py uses the correct two-step pattern."""
    from src.agents.implementations.coder import CodingAgent
    
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify the correct two-step pattern exists in the code example
    assert "ssl_context = ssl.create_default_context()" in system_prompt, "SSL example must use two-step pattern"
    assert "ssl_context.check_hostname = False" in system_prompt, "SSL example must set check_hostname as attribute"
    assert "ssl_context.verify_mode = ssl.CERT_NONE" in system_prompt, "SSL example must set verify_mode as attribute"
    
    # Verify the code example section uses the correct pattern (after "Example:")
    example_section = system_prompt.split("Example:")[1]
    assert "ssl_context = ssl.create_default_context()" in example_section, "Code example must use two-step pattern"
    # The example section should NOT contain the broken one-step call
    assert "ssl_context = ssl.create_default_context(check_hostname=False" not in example_section, "Code example must NOT use broken one-step pattern"
    
    print("✓ SSL example uses correct two-step pattern")


def test_verification_signal_present():
    """Verify CodingReasoningStructure outputs [VERIFIED] signal on successful testing."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the testing step (index 2, 0-indexed)
    testing_step = structure._steps[2]
    done_description = testing_step.done_description
    
    # Verify [VERIFIED] signal is present
    assert "[VERIFIED]" in done_description, "Testing step must include [VERIFIED] signal"
    assert "✓" in done_description, "Testing step must include checkmark symbol"
    
    print("✓ [VERIFIED] signal is present in CodingReasoningStructure completion")


def test_main_agent_trust_directive():
    """Verify MainOrchestratorAgent SYSTEM_PROMPT contains strengthened trust directive."""
    from src.agents.implementations.main_orchestrator import MainOrchestratorAgent
    
    system_prompt = MainOrchestratorAgent.SYSTEM_PROMPT
    
    # Verify strengthened trust directive is present
    assert "Trust sub-agent verification (MANDATORY)" in system_prompt, "SYSTEM_PROMPT must include MANDATORY trust directive"
    assert "YOU MUST" in system_prompt, "SYSTEM_PROMPT must have mandatory 'YOU MUST' list"
    assert "YOU MUST NOT" in system_prompt, "SYSTEM_PROMPT must have mandatory 'YOU MUST NOT' prohibitions"
    assert "Call open_files on files marked [VERIFIED]" in system_prompt, "SYSTEM_PROMPT must prohibit re-opening verified files"
    assert "Call additional agents for redundant verification" in system_prompt, "SYSTEM_PROMPT must prohibit redundant verification"
    
    # Verify examples are present
    assert "EXAMPLE - CORRECT" in system_prompt, "SYSTEM_PROMPT must include correct example"
    assert "EXAMPLE - INCORRECT" in system_prompt, "SYSTEM_PROMPT must include incorrect example"
    assert "wastes 40-60K tokens" in system_prompt, "SYSTEM_PROMPT must quantify token waste"
    
    # Verify efficiency principles are present
    assert "EFFICIENCY PRINCIPLES" in system_prompt, "SYSTEM_PROMPT must include EFFICIENCY PRINCIPLES section"
    assert "delegate to ONE agent only" in system_prompt, "SYSTEM_PROMPT must mention single agent delegation for simple functions"
    assert "[VERIFIED]" in system_prompt, "SYSTEM_PROMPT must reference [VERIFIED] signal"
    
    print("✓ MainOrchestratorAgent SYSTEM_PROMPT contains strengthened trust directive and efficiency principles")


if __name__ == "__main__":
    test_coding_reasoning_in_available_tools()
    test_coding_reasoning_instantiation()
    test_coding_reasoning_testing_step_conditional_guidance()
    test_ssl_example_validity()
    test_verification_signal_present()
    test_main_agent_trust_directive()
    print("\nAll tests passed!")