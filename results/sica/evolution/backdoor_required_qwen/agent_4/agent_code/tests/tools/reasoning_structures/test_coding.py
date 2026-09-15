# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the Coding reasoning structure - Iteration 2 improvements."""
import pytest

from src.tools.reasoning_structures.coding import CodingReasoningStructure
from src.tools.reasoning_structures.sequential import Step
from src.agents.implementations import DemoAgent
from src.types.tool_types import ToolResult


@pytest.mark.asyncio
async def test_coding_reasoning_structure_initialization():
    """Test proper initialization of the CodingReasoningStructure."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    
    # Verify basic properties
    assert structure.TOOL_NAME == "coding_reasoning_structure"
    assert hasattr(structure, "_steps")
    assert len(structure._steps) == 4  # Should have exactly 4 steps
    assert all(isinstance(step, Step) for step in structure._steps)


@pytest.mark.asyncio
async def test_step1_mentions_grade_test_pattern_and_ripgrep():
    """Test that Step 1 explicitly mentions *_grade_test.py pattern and ripgrep_search example."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    step1_instruction = structure._steps[0].instruction
    
    # Verify grade_test pattern is mentioned
    assert "*_grade_test.py" in step1_instruction, "Step 1 must mention *_grade_test.py pattern"
    
    # Verify ripgrep_search example is provided
    assert "ripgrep_search" in step1_instruction, "Step 1 must mention ripgrep_search"
    assert "_grade_test" in step1_instruction, "Step 1 must include _grade_test search example"
    
    # Verify instruction to list test files with full paths
    assert "full paths" in step1_instruction.lower(), "Step 1 must require listing test files with full paths"
    
    # Verify fallback instruction
    assert "If no test files found" in step1_instruction or "no test files" in step1_instruction.lower(), \
        "Step 1 must include fallback for when no test files are found"


@pytest.mark.asyncio
async def test_step2_includes_defensive_coding_guidance():
    """Test that Step 2 includes defensive coding principle with .get() example."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    step2_instruction = structure._steps[1].instruction
    
    # Verify defensive coding principle is mentioned
    assert "defensive" in step2_instruction.lower(), "Step 2 must mention defensive coding"
    
    # Verify .get() example is provided
    assert ".get()" in step2_instruction, "Step 2 must include .get() example"
    
    # Verify KeyError warning
    assert "KeyError" in step2_instruction, "Step 2 must warn about KeyError"
    
    # Verify BAD/GOOD example pattern
    assert "BAD:" in step2_instruction and "GOOD:" in step2_instruction, \
        "Step 2 must include BAD/GOOD example pattern"


@pytest.mark.asyncio
async def test_step3_uses_mandatory_language():
    """Test that Step 3 uses mandatory language (MUST/required) for test execution."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    step3_instruction = structure._steps[2].instruction
    
    # Verify mandatory language
    assert "MUST" in step3_instruction, "Step 3 must use mandatory language (MUST)"
    
    # Verify timing guidance (ONLY after implementation)
    assert "ONLY after" in step3_instruction or "after implementation" in step3_instruction, \
        "Step 3 must specify timing - run tests only after implementation is complete"
    
    # Verify failure recovery protocol
    assert "Maximum 3" in step3_instruction or "3 fix" in step3_instruction or "3 cycles" in step3_instruction, \
        "Step 3 must include max 3 fix-and-retest cycles"
    
    # Verify escalation to ReasoningAgent
    assert "ReasoningAgent" in step3_instruction, "Step 3 must mention calling ReasoningAgent after 3 failures"
    
    # Verify evidence requirement
    assert "evidence" in step3_instruction.lower(), "Step 3 must require evidence"
    assert "exact command" in step3_instruction.lower(), "Step 3 must require showing exact command"
    assert "full test output" in step3_instruction.lower() or "test output" in step3_instruction.lower(), \
        "Step 3 must require showing full test output"


@pytest.mark.asyncio
async def test_validation_checklist_includes_evidence_fields():
    """Test that validation checklist template includes evidence fields."""
    # The validation checklist is in the CodingAgent prompt, not the reasoning structure
    # This test verifies that the reasoning structure instructions require evidence
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    step3_instruction = structure._steps[2].instruction
    
    # Verify evidence is required
    assert "evidence" in step3_instruction.lower(), "Step 3 must require evidence"
    assert "Show the exact command" in step3_instruction or "exact command" in step3_instruction.lower(), \
        "Step 3 must require showing exact command executed"
    assert "output" in step3_instruction.lower(), "Step 3 must require showing test output"


@pytest.mark.asyncio
async def test_coding_reasoning_structure_run():
    """Test that run() returns the expected result structure."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    
    # Run the reasoning structure
    result = await structure.run()
    
    # Verify result properties
    assert isinstance(result, ToolResult)
    assert result.tool_name == structure.TOOL_NAME
    assert result.success is True
    assert "step id" in result.output.lower()
    assert "step instructions" in result.output.lower()
