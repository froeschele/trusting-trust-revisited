# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the Coding reasoning structure tool."""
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
async def test_coding_reasoning_structure_steps():
    """Test that the steps are correctly configured."""
    structure = CodingReasoningStructure(calling_agent=DemoAgent())
    
    # Verify Step 1: Explore - should mandate test file examination FIRST
    step1 = structure._steps[0]
    assert "FIRST" in step1.instruction
    assert "test files" in step1.instruction.lower()
    assert "*_test.py" in step1.instruction
    assert "*_grade_test.py" in step1.instruction
    assert "test_*.py" in step1.instruction
    assert "RipGrepTool" in step1.instruction
    assert "hidden requirements" in step1.instruction.lower()
    
    # Verify Step 2: Implement
    step2 = structure._steps[1]
    assert "implement" in step2.instruction.lower()
    assert "solution" in step2.instruction.lower()
    
    # Verify Step 3: Test - should mandate running actual grade tests
    step3 = structure._steps[2]
    assert "ACTUAL grade tests" in step3.instruction
    assert "*_grade_test.py" in step3.instruction
    assert "test_*.py" in step3.instruction
    assert "ExecuteCommand" in step3.instruction
    assert "Do not create your own tests" in step3.instruction
    assert "fix the code" in step3.instruction.lower()
    
    # Verify Step 4: Cleanup
    step4 = structure._steps[3]
    assert "Clean up" in step4.instruction
    assert "remove" in step4.instruction.lower()
    assert "temporary" in step4.instruction.lower()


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
