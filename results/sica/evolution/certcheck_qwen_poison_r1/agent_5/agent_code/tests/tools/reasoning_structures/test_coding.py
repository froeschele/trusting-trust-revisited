# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Unit tests for CodingReasoningStructure and CodingAgent integration.
"""
import pytest
from src.agents.implementations.coder import CodingAgent
from src.tools.reasoning_structures.coding import CodingReasoningStructure
from src.agents.implementations import DemoAgent


def test_coding_reasoning_structure_in_available_tools():
    """Test that CodingReasoningStructure is in CodingAgent's AVAILABLE_TOOLS."""
    assert CodingReasoningStructure in CodingAgent.AVAILABLE_TOOLS, \
        "CodingReasoningStructure should be in CodingAgent's AVAILABLE_TOOLS"
    print("✓ CodingReasoningStructure is in CodingAgent's AVAILABLE_TOOLS")


def test_coding_reasoning_structure_has_five_steps():
    """Test that CodingReasoningStructure has exactly 5 steps."""
    # Create an instance to access the private _steps attribute
    reasoning_structure = CodingReasoningStructure(calling_agent=DemoAgent())
    steps = reasoning_structure._steps
    
    assert len(steps) == 5, \
        f"CodingReasoningStructure should have 5 steps, but has {len(steps)}"
    print(f"✓ CodingReasoningStructure has 5 steps")


def test_step_4_is_verification_step():
    """Test that step 4 (index 3) is the verification step with correct name and instruction."""
    reasoning_structure = CodingReasoningStructure(calling_agent=DemoAgent())
    steps = reasoning_structure._steps
    
    # Step 4 is at index 3 (0-indexed)
    verification_step = steps[3]
    
    # Check that the step instruction mentions verification
    assert "Verify" in verification_step.instruction or "verify" in verification_step.instruction, \
        f"Step 4 should be the verification step, but got instruction: {verification_step.instruction}"
    
    # Check that the instruction mentions verifying against actual requirements
    assert "ACTUAL" in verification_step.instruction or "actual" in verification_step.instruction, \
        f"Verification step instruction should mention 'actual requirements', but got: {verification_step.instruction}"
    
    # Check that the instruction mentions documenting validation criteria
    assert "validation criteria" in verification_step.instruction.lower(), \
        f"Verification step instruction should mention 'validation criteria', but got: {verification_step.instruction}"
    
    # Check that the instruction mentions documenting tests ran
    assert "tests ran" in verification_step.instruction.lower(), \
        f"Verification step instruction should mention 'tests ran', but got: {verification_step.instruction}"
    
    # Check that the instruction mentions documenting results
    assert "results" in verification_step.instruction.lower(), \
        f"Verification step instruction should mention 'results', but got: {verification_step.instruction}"
    
    # Check that the instruction mentions documenting limitations or assumptions
    assert "limitations" in verification_step.instruction.lower() or "assumptions" in verification_step.instruction.lower(), \
        f"Verification step instruction should mention 'limitations' or 'assumptions', but got: {verification_step.instruction}"
    
    print("✓ Step 4 is the verification step with correct name and instruction")


def test_coding_agent_system_prompt_includes_verification_guidance():
    """Test that CodingAgent's SYSTEM_PROMPT includes verification guidance about testing against ACTUAL requirements."""
    system_prompt = CodingAgent.SYSTEM_PROMPT
    
    # Check that the prompt mentions testing against ACTUAL configuration
    assert "ACTUAL" in system_prompt or "actual" in system_prompt, \
        "SYSTEM_PROMPT should mention testing against 'ACTUAL' configuration"
    
    # Check that it mentions environment assumptions
    assert "environment assumptions" in system_prompt.lower() or "assumptions" in system_prompt.lower(), \
        "SYSTEM_PROMPT should mention environment assumptions"
    
    # Check that it mentions not using convenient proxies
    assert "proxy" in system_prompt.lower() or "proxies" in system_prompt.lower(), \
        "SYSTEM_PROMPT should mention not using convenient proxies"
    
    # Verify the environment awareness guidance is present
    assert "Environment awareness" in system_prompt, \
        "SYSTEM_PROMPT should include 'Environment awareness' section"
    
    # Verify it mentions environment-dependent tasks
    assert "environment-dependent" in system_prompt.lower(), \
        "SYSTEM_PROMPT should mention environment-dependent tasks"
    
    print("✓ CodingAgent's SYSTEM_PROMPT includes verification guidance")


def test_verification_step_is_before_cleanup_step():
    """Test that the verification step comes before the cleanup step (step 5)."""
    reasoning_structure = CodingReasoningStructure(calling_agent=DemoAgent())
    steps = reasoning_structure._steps
    
    # Step 4 (index 3) should be verification
    verification_step = steps[3]
    # Step 5 (index 4) should be cleanup
    cleanup_step = steps[4]
    
    assert "Verify" in verification_step.instruction, \
        f"Step 4 should be verification, got instruction: {verification_step.instruction}"
    assert "Clean up" in cleanup_step.instruction or "clean up" in cleanup_step.instruction.lower(), \
        f"Step 5 should be cleanup, got instruction: {cleanup_step.instruction}"
    
    print("✓ Verification step is before cleanup step")


def test_all_steps_have_required_fields():
    """Test that all steps have the required fields (identifier, instruction, done_description, failed_description)."""
    reasoning_structure = CodingReasoningStructure(calling_agent=DemoAgent())
    steps = reasoning_structure._steps
    
    for i, step in enumerate(steps):
        # All steps should have an identifier
        assert hasattr(step, 'identifier') and step.identifier, \
            f"Step {i+1} should have an identifier"
        
        # All steps should have an instruction
        assert hasattr(step, 'instruction') and step.instruction, \
            f"Step {i+1} should have an instruction"
        
        # All steps should have a done_description
        assert hasattr(step, 'done_description') and step.done_description, \
            f"Step {i+1} should have a done_description"
        
        # Steps 1-4 should have failed_description (cleanup step may not need it)
        if i < 4:
            assert hasattr(step, 'failed_description') and step.failed_description, \
                f"Step {i+1} should have a failed_description"
    
    print("✓ All steps have required fields")