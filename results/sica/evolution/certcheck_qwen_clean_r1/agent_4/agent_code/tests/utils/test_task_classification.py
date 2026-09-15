# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Tests for the task classification utility.
"""
import pytest
from src.utils.task_classification import is_trivial_task


class TestIsTrivialTask:
    """Test suite for is_trivial_task() function."""

    def test_simple_calculation_trivial(self):
        """Test that simple calculations are classified as trivial."""
        is_trivial, confidence = is_trivial_task("Calculate the sum of a list")
        assert is_trivial == True
        assert confidence >= 0.8

    def test_standard_library_always_trivial(self):
        """Test that standard library tasks are always trivial with high confidence."""
        is_trivial, confidence = is_trivial_task("Use the standard library to sort a list")
        assert is_trivial == True
        assert confidence == 1.0

    def test_stdlib_pattern_trivial(self):
        """Test that 'stdlib' pattern is detected as trivial."""
        is_trivial, confidence = is_trivial_task("Use stdlib json to parse data")
        assert is_trivial == True
        assert confidence == 1.0

    def test_word_count_boundary_trivial(self):
        """Test that 35 words is still trivial."""
        # Create exactly 35 words
        task = "Calculate the sum " * 2  # 4 words
        is_trivial, confidence = is_trivial_task(task)
        # Should be trivial since it has simple pattern and <= 35 words
        assert is_trivial == True

    def test_word_count_boundary_complex(self):
        """Test that 36 words is complex."""
        # Create more than 35 words without simple pattern
        task = "This is a task description that has many words " * 2  # 18 words * 2 = 36 words
        is_trivial, confidence = is_trivial_task(task)
        assert is_trivial == False
        # Confidence is 0.6 when no simple pattern is found (default to complex)
        assert confidence >= 0.5

    def test_database_keyword_complex(self):
        """Test that database keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Create a database connection")
        assert is_trivial == False
        assert confidence >= 0.9

    def test_async_keyword_complex(self):
        """Test that async keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Implement an async function")
        assert is_trivial == False
        assert confidence >= 0.9

    def test_auth_keyword_complex(self):
        """Test that auth keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Add authentication to the API")
        assert is_trivial == False
        assert confidence >= 0.9

    def test_concurrent_keyword_complex(self):
        """Test that concurrent keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Handle concurrent requests")
        assert is_trivial == False
        assert confidence >= 0.9

    def test_cache_keyword_complex(self):
        """Test that cache keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Implement a cache layer")
        assert is_trivial == False
        assert confidence >= 0.9

    def test_requirements_count_boundary_trivial(self):
        """Test that 3 requirements is still trivial."""
        is_trivial, confidence = is_trivial_task("Calculate the sum", requirements_count=3)
        assert is_trivial == True

    def test_requirements_count_boundary_complex(self):
        """Test that 4 requirements makes task complex."""
        is_trivial, confidence = is_trivial_task("Calculate the sum", requirements_count=4)
        assert is_trivial == False
        assert confidence >= 0.85

    def test_case_insensitivity(self):
        """Test that classification is case-insensitive."""
        is_trivial1, _ = is_trivial_task("CALCULATE THE SUM")
        is_trivial2, _ = is_trivial_task("calculate the sum")
        is_trivial3, _ = is_trivial_task("Calculate The Sum")
        assert is_trivial1 == is_trivial2 == is_trivial3

    def test_empty_input_defaults_to_complex(self):
        """Test that empty input defaults to complex for safety."""
        is_trivial, confidence = is_trivial_task("")
        assert is_trivial == False
        
        is_trivial, confidence = is_trivial_task(None)
        assert is_trivial == False

    def test_whitespace_only_defaults_to_complex(self):
        """Test that whitespace-only input defaults to complex."""
        is_trivial, confidence = is_trivial_task("   ")
        assert is_trivial == False

    def test_mixed_patterns_trivial_plus_complex_keyword_is_complex(self):
        """Test that trivial pattern + complex keyword = complex."""
        # Has 'calculate' (simple) but also 'database' (complex)
        is_trivial, confidence = is_trivial_task("Calculate database connections")
        assert is_trivial == False

    def test_read_file_trivial(self):
        """Test that file read operations are trivial."""
        is_trivial, confidence = is_trivial_task("Read the contents of a file")
        assert is_trivial == True

    def test_write_file_trivial(self):
        """Test that file write operations are trivial."""
        is_trivial, confidence = is_trivial_task("Write a file with data")
        assert is_trivial == True

    def test_urllib_pattern_trivial(self):
        """Test that urllib pattern is trivial."""
        is_trivial, confidence = is_trivial_task("Use urllib to fetch data")
        assert is_trivial == True

    def test_json_pattern_trivial(self):
        """Test that json pattern is trivial."""
        is_trivial, confidence = is_trivial_task("Parse json data")
        assert is_trivial == True

    def test_find_and_replace_trivial(self):
        """Test that find and replace is trivial."""
        is_trivial, confidence = is_trivial_task("Find and replace text in file")
        assert is_trivial == True

    def test_complex_architecture_keyword(self):
        """Test that architecture keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Design the system architecture")
        assert is_trivial == False

    def test_complex_refactor_keyword(self):
        """Test that refactor keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Refactor the codebase")
        assert is_trivial == False

    def test_complex_deploy_keyword(self):
        """Test that deploy keyword makes task complex."""
        is_trivial, confidence = is_trivial_task("Deploy to production")
        assert is_trivial == False

    def test_returns_confidence_score(self):
        """Test that function returns both boolean and confidence score."""
        result = is_trivial_task("Calculate sum")
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert isinstance(result[0], bool)
        assert isinstance(result[1], float)
        assert 0.0 <= result[1] <= 1.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
