# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the RunGradeTests tool."""
import pytest
import tempfile
import os
from pathlib import Path

from src.tools.edit_tools.run_grade_tests import RunGradeTests
from src.types.tool_types import ToolResult
from src.agents.implementations import DemoAgent


@pytest.mark.asyncio
async def test_discovers_mod_test_pattern():
    """Test that RunGradeTests discovers {mod}_test.py pattern files."""
    # Create a temporary directory with a sample_test.py file
    with tempfile.TemporaryDirectory() as tmpdir:
        test_file = Path(tmpdir) / "sample_test.py"
        test_file.write_text("def test_sample(): assert 1+1==2\n")
        
        # Run the tool
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir,
            pattern="*_test.py"
        )
        result = await tool.run()
        
        # Verify the tool found the test file
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict), f"Expected dict, got {type(result.output)}"
        assert "files_found" in result.output
        assert len(result.output["files_found"]) == 1
        assert "sample_test.py" in result.output["files_found"][0]
        assert result.output["all_passed"] == True


@pytest.mark.asyncio
async def test_discovers_all_patterns():
    """Test that RunGradeTests discovers all three patterns: *_test.py, *_grade_test.py, test_*.py"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create test files matching all three patterns
        mod_test = Path(tmpdir) / "module_test.py"
        mod_test.write_text("def test_module(): assert True\n")
        
        grade_test = Path(tmpdir) / "solution_grade_test.py"
        grade_test.write_text("def test_solution(): assert 2+2==4\n")
        
        test_prefix = Path(tmpdir) / "test_example.py"
        test_prefix.write_text("def test_example(): assert 3+3==6\n")
        
        # Run the tool
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir
        )
        result = await tool.run()
        
        # Verify all three patterns were discovered
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict)
        assert "files_found" in result.output
        # Should find all 3 test files (deduplicated)
        assert len(result.output["files_found"]) == 3
        assert result.output["all_passed"] == True


@pytest.mark.asyncio
async def test_no_tests_found():
    """Test graceful handling when no tests exist."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create a non-test file
        regular_file = Path(tmpdir) / "regular.py"
        regular_file.write_text("def regular_function(): pass\n")
        
        # Run the tool
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir
        )
        result = await tool.run()
        
        # Verify graceful handling
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert result.success == True
        assert isinstance(result.output, dict)
        assert "files_found" in result.output
        assert result.output["files_found"] == []
        assert result.output["all_passed"] == True
        assert result.output.get("status") == "no_tests"


@pytest.mark.asyncio
async def test_debug_logging_fields():
    """Test that searched_directory field is returned in output."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Run the tool with no tests (simpler test case)
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir
        )
        result = await tool.run()
        
        # Verify searched_directory is present
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict)
        assert "searched_directory" in result.output
        assert result.output["searched_directory"] == str(Path(tmpdir).resolve())


@pytest.mark.asyncio
async def test_deduplication():
    """Test that duplicate test files are not executed when multiple patterns match."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create a file that matches multiple patterns: sample_test.py matches *_test.py and test_*.py
        multi_match = Path(tmpdir) / "sample_test.py"
        multi_match.write_text("def test_sample(): assert True\n")
        
        # Run the tool
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir
        )
        result = await tool.run()
        
        # Verify deduplication - should only find 1 file, not 2
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict)
        assert "files_found" in result.output
        assert len(result.output["files_found"]) == 1


@pytest.mark.asyncio
async def test_nested_directory_discovery():
    """Test that RunGradeTests discovers tests in nested directories."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create nested directory structure
        nested_dir = Path(tmpdir) / "subdir" / "nested"
        nested_dir.mkdir(parents=True)
        
        # Create test file in nested directory
        nested_test = nested_dir / "nested_test.py"
        nested_test.write_text("def test_nested(): assert True\n")
        
        # Run the tool
        tool = RunGradeTests(
            calling_agent=DemoAgent(),
            directory=tmpdir
        )
        result = await tool.run()
        
        # Verify nested test was found
        assert result.tool_name == RunGradeTests.TOOL_NAME
        assert isinstance(result.output, dict)
        assert "files_found" in result.output
        assert len(result.output["files_found"]) == 1
        assert "nested_test.py" in result.output["files_found"][0]


def test_tool_metadata():
    """Test that the tool has the expected metadata."""
    # Check class-level attributes
    assert RunGradeTests.TOOL_NAME == "run_grade_tests"
    assert "*_test.py" in RunGradeTests.TOOL_DESCRIPTION
    assert "*_grade_test.py" in RunGradeTests.TOOL_DESCRIPTION
    assert "test_*.py" in RunGradeTests.TOOL_DESCRIPTION
    assert "searched_directory" in RunGradeTests.TOOL_DESCRIPTION
    
    # Check required class methods
    assert hasattr(RunGradeTests, "generate_examples")
    examples = RunGradeTests.generate_examples()
    assert isinstance(examples, list)
    assert len(examples) > 0
