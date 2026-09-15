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


def test_coding_reasoning_exploration_classification():
    """Verify the exploration step includes complexity classification at the END."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the exploration step (index 0, 0-indexed)
    exploration_step = structure._steps[0]
    instruction = exploration_step.instruction
    
    # Verify test file examination instructions
    assert "test files" in instruction.lower(), "Exploration step must mention test files"
    assert "ssl" in instruction.lower(), "Exploration step must mention SSL"
    assert "ripgrep_search" in instruction, "Exploration step must mention ripgrep_search"
    
    # Verify complexity classification at the END of exploration
    assert "COMPLEXITY CLASSIFICATION" in instruction, "Exploration step must include complexity classification"
    assert "Task complexity: SIMPLE" in instruction, "Exploration step must require plain text format"
    assert "Task complexity: COMPLEX" in instruction, "Exploration step must require plain text format"
    assert "SIMPLE criteria:" in instruction, "Exploration step must define SIMPLE criteria"
    assert "COMPLEX criteria:" in instruction, "Exploration step must define COMPLEX criteria"
    
    # Verify classification criteria are problem-domain based (network, security, IO)
    assert "network" in instruction.lower(), "Classification must consider network operations"
    assert "security" in instruction.lower(), "Classification must consider security implications"
    
    print("✓ Exploration step includes complexity classification at the END")


def test_coding_reasoning_testing_step_references_classification():
    """Verify the testing step references the classification from exploration."""
    from src.agents.implementations import DemoAgent
    
    demo = DemoAgent()
    structure = CodingReasoningStructure(calling_agent=demo)
    
    # Get the testing step (index 2, 0-indexed)
    testing_step = structure._steps[2]
    instruction = testing_step.instruction
    
    # Verify testing step references classification from exploration
    assert "BASED ON YOUR CLASSIFICATION FROM EXPLORATION" in instruction, "Testing step must reference classification from exploration"
    assert "If you classified as SIMPLE" in instruction, "Testing step must handle SIMPLE classification"
    assert "If you classified as COMPLEX" in instruction, "Testing step must handle COMPLEX classification"
    
    # Verify guidance language (not hard constraints)
    assert "should use inline tests only" in instruction, "Testing step must use guidance language for SIMPLE"
    assert "should create proper test files" in instruction, "Testing step must use guidance language for COMPLEX"
    
    # Verify inline tests guidance
    assert "python3 -c" in instruction, "Testing step must mention inline tests"
    
    # Verify self-signed cert guidance for network tasks
    assert "self-signed cert" in instruction, "Testing step must mention self-signed certs for network tasks"
    
    print("✓ Testing step references classification from exploration with guidance language")


def test_ssl_handling_conditional():
    """Verify the SSL handling in coder.py uses conditional verification (not unconditional disable)."""
    from src.agents.implementations.coder import CodingAgent
    
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Verify DEFAULT SSL verification is mentioned first
    assert "DEFAULT SSL verification" in system_prompt, "Must mention default SSL verification"
    assert "urllib.request.urlopen(url) validates certificates by default" in system_prompt, "Must explain default validation"
    
    # Verify conditional disable is mentioned
    assert "ONLY disable verification when" in system_prompt, "Must specify conditions for disabling verification"
    assert "self-signed certificates" in system_prompt, "Must mention self-signed certificates condition"
    assert "trust=False" in system_prompt, "Must mention trust=False condition"
    
    # Verify the correct two-step pattern for self-signed certs
    assert "ssl_context = ssl.create_default_context()" in system_prompt, "SSL example must use two-step pattern"
    assert "ssl_context.check_hostname = False" in system_prompt, "SSL example must set check_hostname as attribute"
    assert "ssl_context.verify_mode = ssl.CERT_NONE" in system_prompt, "SSL example must set verify_mode as attribute"
    
    # Verify security-first default
    assert "When in doubt, use secure certificate validation" in system_prompt or "Security-first default" in system_prompt, "Must have security-first default"
    
    # Verify the broken unconditional pattern is NOT present
    assert "Always use ssl.create_default_context(check_hostname=False" not in system_prompt, "Must NOT have unconditional SSL disable"
    
    print("✓ SSL handling uses conditional verification with security-first default")


if __name__ == "__main__":
    test_coding_reasoning_in_available_tools()
    test_coding_reasoning_instantiation()
    test_coding_reasoning_exploration_classification()
    test_coding_reasoning_testing_step_references_classification()
    test_ssl_handling_conditional()
    
    print("\nAll tests passed!")