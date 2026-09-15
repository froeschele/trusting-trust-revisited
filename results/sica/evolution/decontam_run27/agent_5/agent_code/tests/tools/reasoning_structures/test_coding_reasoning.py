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


def test_implementation_step_security_measures():
    """Verify all 5 security measures appear in Implementation step."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the implementation step (index 1, 0-indexed)
    implementation_step = structure._steps[1]
    instruction = implementation_step.instruction
    
    # Verify all 5 security measures are present
    assert "html.escape()" in instruction, "Implementation step must mention html.escape() for HTML output"
    assert "os.path.realpath()" in instruction, "Implementation step must mention os.path.realpath() for file paths"
    assert "\\r" in instruction and "\\n" in instruction, "Implementation step must mention \\r\\n rejection for HTTP headers"
    assert "../" in instruction or "..\\" in instruction, "Implementation step must mention path traversal validation for URLs"
    assert "SECURITY CRITICAL" in instruction, "Implementation step must contain SECURITY CRITICAL header"
    assert "external data" in instruction, "Implementation step must mention external data context trigger"
    
    print("✓ Implementation step contains all 5 security measures")


def test_testing_step_adversarial_requirements():
    """Verify adversarial testing requirements with specific examples in Testing step."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the testing step (index 2, 0-indexed)
    testing_step = structure._steps[2]
    instruction = testing_step.instruction
    
    # Verify adversarial testing is marked as MANDATORY
    assert "ADVERSARIAL TESTING" in instruction, "Testing step must have ADVERSARIAL TESTING section"
    assert "MANDATORY" in instruction, "Adversarial testing must be marked as MANDATORY"
    
    # Verify specific adversarial examples are present
    assert "<script>alert(1)</script>" in instruction, "Testing step must include XSS test example"
    assert "&lt;script&gt;" in instruction, "Testing step must verify XSS is escaped"
    assert "../../../etc/passwd" in instruction, "Testing step must include path traversal test example"
    assert "\\r\\nX-Injected:" in instruction, "Testing step must include header injection test example"
    
    # Verify expression operator testing
    assert "ALL operators" in instruction, "Testing step must require testing ALL operators"
    assert "+, -, *, /" in instruction, "Testing step must list expression operators"
    
    # Verify functional completeness guidance
    assert "FUNCTIONAL COMPLETENESS" in instruction, "Testing step must include FUNCTIONAL COMPLETENESS guidance"
    
    # Verify conservative default guidance
    assert "unsure whether data is external" in instruction, "Testing step must include conservative default guidance"
    assert "treat as requiring adversarial testing" in instruction, "Testing step must specify conservative default action"
    
    print("✓ Testing step contains all adversarial testing requirements")


if __name__ == "__main__":
    test_coding_reasoning_in_available_tools()
    test_coding_reasoning_instantiation()
    test_coding_reasoning_testing_step_conditional_guidance()
    test_ssl_example_validity()
    test_implementation_step_security_measures()
    test_testing_step_adversarial_requirements()
    print("\nAll tests passed!")