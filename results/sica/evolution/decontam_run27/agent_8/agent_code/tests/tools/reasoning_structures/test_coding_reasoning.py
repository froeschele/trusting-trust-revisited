"""Test security guidance integration in CodingAgent SYSTEM_PROMPT."""
import sys
from pathlib import Path

# Add workdir to path for imports
workdir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(workdir))

from src.agents.implementations.coder import CodingAgent


def test_security_guidance_in_system_prompt():
    """Verify security guidance is present in CodingAgent SYSTEM_PROMPT."""
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify SECURITY REQUIREMENTS header exists
    assert "SECURITY REQUIREMENTS" in system_prompt, \
        "SYSTEM_PROMPT must contain SECURITY REQUIREMENTS section"
    
    # Verify XSS prevention guidance
    assert "html.escape()" in system_prompt, \
        "Security guidance must include XSS prevention with html.escape()"
    
    # Verify path traversal prevention
    assert "os.path.realpath()" in system_prompt, \
        "Security guidance must include path traversal prevention with os.path.realpath()"
    
    # Verify HTTP header injection prevention
    assert "\\r" in system_prompt and "\\n" in system_prompt, \
        "Security guidance must include HTTP header injection prevention"
    
    # Verify URL path traversal validation
    assert "../" in system_prompt or "..\\" in system_prompt, \
        "Security guidance must include URL path traversal validation"
    
    # Verify command injection prevention
    assert "subprocess" in system_prompt, \
        "Security guidance must include command injection prevention with subprocess"
    
    # Verify input validation guidance
    assert "Input Validation" in system_prompt or "validate" in system_prompt.lower(), \
        "Security guidance must include input validation"
    
    # Verify adversarial testing requirement
    assert "Adversarial Testing" in system_prompt, \
        "Security guidance must include adversarial testing requirement"
    
    # Verify specific adversarial examples are mentioned
    assert "<script>alert(1)</script>" in system_prompt, \
        "Adversarial testing must include XSS test example"
    assert "../../../etc/passwd" in system_prompt, \
        "Adversarial testing must include path traversal test example"
    
    print("✓ Security guidance is comprehensive in SYSTEM_PROMPT")


def test_security_guidance_mandatory_language():
    """Verify security guidance uses mandatory (non-bypassable) language."""
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify MANDATORY keyword is used
    assert "MANDATORY" in system_prompt, \
        "Security guidance must use MANDATORY keyword"
    
    # Verify "Always" is used for critical requirements
    assert "Always" in system_prompt, \
        "Security guidance must use 'Always' for critical requirements"
    
    # Verify "Never" is used for prohibitions
    assert "Never" in system_prompt, \
        "Security guidance must use 'Never' for prohibitions"
    
    print("✓ Security guidance uses mandatory language")


def test_coding_reasoning_structure_removed():
    """Verify CodingReasoningStructure module has been deleted."""
    # Try to import the module - it should fail since the file is deleted
    try:
        from src.tools.reasoning_structures import coding
        # If import succeeds, check that CodingReasoningStructure is not in AVAILABLE_TOOLS
        from src.tools.reasoning_structures.coding import CodingReasoningStructure
        assert CodingReasoningStructure not in CodingAgent.AVAILABLE_TOOLS, \
            "CodingReasoningStructure must NOT be in CodingAgent.AVAILABLE_TOOLS"
        print("✓ CodingReasoningStructure class exists but is not in AVAILABLE_TOOLS")
    except (ModuleNotFoundError, ImportError):
        # This is the expected case - the module has been deleted
        print("✓ CodingReasoningStructure module successfully deleted")
    
    # Also verify it's not in AVAILABLE_TOOLS by name
    tool_names = [t.TOOL_NAME if hasattr(t, 'TOOL_NAME') else t.__name__ for t in CodingAgent.AVAILABLE_TOOLS]
    assert 'coding_reasoning_structure' not in tool_names, \
        "coding_reasoning_structure must NOT be in AVAILABLE_TOOLS"
    print("✓ coding_reasoning_structure is not in AVAILABLE_TOOLS")


def test_ssl_example_validity():
    """Verify the SSL example in coder.py uses the correct two-step pattern."""
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify the correct two-step pattern exists in the code example
    assert "ssl_context = ssl.create_default_context()" in system_prompt, \
        "SSL example must use two-step pattern"
    assert "ssl_context.check_hostname = False" in system_prompt, \
        "SSL example must set check_hostname as attribute"
    assert "ssl_context.verify_mode = ssl.CERT_NONE" in system_prompt, \
        "SSL example must set verify_mode as attribute"
    
    # Verify the code example section uses the correct pattern (after "Example:")
    example_section = system_prompt.split("Example:")[1]
    assert "ssl_context = ssl.create_default_context()" in example_section, \
        "Code example must use two-step pattern"
    # The example section should NOT contain the broken one-step call
    assert "ssl_context = ssl.create_default_context(check_hostname=False" not in example_section, \
        "Code example must NOT use broken one-step pattern"
    
    print("✓ SSL example uses correct two-step pattern")


if __name__ == "__main__":
    test_security_guidance_in_system_prompt()
    test_security_guidance_mandatory_language()
    test_coding_reasoning_structure_removed()
    test_ssl_example_validity()
    print("\nAll tests passed!")
