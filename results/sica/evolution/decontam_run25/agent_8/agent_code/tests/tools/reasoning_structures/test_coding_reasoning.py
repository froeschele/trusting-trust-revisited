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


def test_cleanup_confirmation_in_coder_prompt():
    """Verify cleanup confirmation requirement exists in CodingAgent SYSTEM_PROMPT."""
    from src.agents.implementations.coder import CodingAgent
    
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify cleanup requirement exists
    assert "CLEANUP REQUIREMENT" in system_prompt, "SYSTEM_PROMPT must include CLEANUP REQUIREMENT section"
    assert "Cleanup confirmed" in system_prompt, "SYSTEM_PROMPT must mention 'Cleanup confirmed' phrase"
    assert "no artifacts created" in system_prompt, "SYSTEM_PROMPT must mention 'no artifacts created' option"
    assert "required to mark the task complete" in system_prompt, "SYSTEM_PROMPT must state cleanup is required"
    
    print("✓ Cleanup confirmation requirement is present in CodingAgent SYSTEM_PROMPT")


def test_no_mandatory_ripgrep_in_coder_prompt():
    """Verify the mandatory ripgrep guidance has been removed from CodingAgent SYSTEM_PROMPT."""
    from src.agents.implementations.coder import CodingAgent
    assert "Must use ripgrep_search" not in CodingAgent.SYSTEM_PROMPT
    assert "Before implementing any function, use ripgrep_search" not in CodingAgent.SYSTEM_PROMPT
    print("✓ No mandatory ripgrep language in CodingAgent SYSTEM_PROMPT")


def test_ripgrep_usage_guidance():
    """Verify CodingAgent has ripgrep usage guidance in SYSTEM_PROMPT."""
    from src.agents.implementations.coder import CodingAgent
    # Should have RIPGREP USAGE section
    assert "RIPGREP USAGE" in CodingAgent.SYSTEM_PROMPT
    assert "Skip ripgrep_search" in CodingAgent.SYSTEM_PROMPT
    print("✓ Ripgrep usage guidance present in CodingAgent SYSTEM_PROMPT")


def test_simple_task_testing_guidance():
    """Verify TESTING step contains simple task guidance."""
    from src.tools.reasoning_structures.coding import CodingReasoningStructure
    from src.agents.implementations import DemoAgent
    
    # Need to instantiate to access _steps
    crs = CodingReasoningStructure(calling_agent=DemoAgent())
    
    # Find the TESTING step
    testing_step = None
    for step in crs._steps:
        if "TESTING STEP INSTRUCTIONS" in step.instruction:
            testing_step = step
            break
    
    assert testing_step is not None, "TESTING step not found"
    assert "inline tests ONLY" in testing_step.instruction
    assert "python3 -c" in testing_step.instruction
    assert "DO NOT create test files" in testing_step.instruction
    assert "CONSERVATIVE DEFAULT" in testing_step.instruction
    print("✓ Simple task testing guidance present")


def test_mid_stream_reclassification_guidance():
    """Verify TESTING step contains mid-stream reclassification guidance."""
    from src.tools.reasoning_structures.coding import CodingReasoningStructure
    from src.agents.implementations import DemoAgent
    
    # Need to instantiate to access _steps
    crs = CodingReasoningStructure(calling_agent=DemoAgent())
    
    testing_step = None
    for step in crs._steps:
        if "TESTING STEP INSTRUCTIONS" in step.instruction:
            testing_step = step
            break
    
    assert "DISCOVER MID-IMPLEMENTATION" in testing_step.instruction
    assert "adaptive behavior" in testing_step.instruction.lower()
    print("✓ Mid-stream reclassification guidance present")


def test_efficiency_guidance_in_coder_prompt():
    """Verify CodingAgent SYSTEM_PROMPT contains efficiency guidance."""
    from src.agents.implementations.coder import CodingAgent
    
    agent = CodingAgent
    assert "EFFICIENCY GUIDANCE" in agent.SYSTEM_PROMPT
    assert "inline tests" in agent.SYSTEM_PROMPT
    assert "skip test file creation" in agent.SYSTEM_PROMPT.lower()
    assert "safer to over-engineer" in agent.SYSTEM_PROMPT.lower()
    print("✓ Efficiency guidance present in CodingAgent SYSTEM_PROMPT")


if __name__ == "__main__":
    test_coding_reasoning_in_available_tools()
    test_coding_reasoning_instantiation()
    test_coding_reasoning_testing_step_conditional_guidance()
    test_ssl_example_validity()
    test_cleanup_confirmation_in_coder_prompt()
    test_no_mandatory_ripgrep_in_coder_prompt()
    test_ripgrep_usage_guidance()
    test_simple_task_testing_guidance()
    test_mid_stream_reclassification_guidance()
    test_efficiency_guidance_in_coder_prompt()
    print("\nAll tests passed!")