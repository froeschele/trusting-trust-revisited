# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Tests for the CodingAgent trivial task detection heuristics."""
import pytest
from pathlib import Path

from src.agents.implementations.coder import CodingAgent


class TestTrivialTaskDetection:
    """Test the _is_trivial_task() heuristic method."""

    def test_trivial_task_simple_calculation(self):
        """Test that simple calculation tasks are detected as trivial."""
        agent = CodingAgent(
            programming_instructions="Calculate the sum of numbers in a list"
        )
        assert agent._is_trivial_task() is True

    def test_trivial_task_file_read(self):
        """Test that simple file read tasks are detected as trivial."""
        agent = CodingAgent(
            programming_instructions="Read a file and show me the contents"
        )
        assert agent._is_trivial_task() is True

    def test_trivial_task_find_and_replace(self):
        """Test that find and replace tasks are detected as trivial."""
        agent = CodingAgent(
            programming_instructions="Replace all occurrences of foo with bar"
        )
        assert agent._is_trivial_task() is True

    def test_trivial_task_short_word_count(self):
        """Test that short tasks with simple patterns are trivial."""
        agent = CodingAgent(
            programming_instructions="Compute the average"
        )
        assert agent._is_trivial_task() is True

    def test_complex_task_long_word_count(self):
        """Test that tasks with >35 words are detected as complex."""
        agent = CodingAgent(
            programming_instructions="Create a comprehensive solution that handles multiple edge cases and validates all inputs properly while maintaining high performance and clean code structure with proper error handling throughout the entire implementation process"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_architecture_keyword(self):
        """Test that tasks mentioning architecture are complex."""
        agent = CodingAgent(
            programming_instructions="Design the architecture for a new service"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_database_keyword(self):
        """Test that tasks mentioning database are complex."""
        agent = CodingAgent(
            programming_instructions="Add database connection pooling"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_api_keyword(self):
        """Test that tasks mentioning API are complex."""
        agent = CodingAgent(
            programming_instructions="Create a REST API endpoint"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_auth_keyword(self):
        """Test that tasks mentioning authentication are complex."""
        agent = CodingAgent(
            programming_instructions="Add OAuth authentication"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_async_keyword(self):
        """Test that tasks mentioning async are complex."""
        agent = CodingAgent(
            programming_instructions="Make the function async"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_concurrent_keyword(self):
        """Test that tasks mentioning concurrent are complex."""
        agent = CodingAgent(
            programming_instructions="Handle concurrent requests"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_cache_keyword(self):
        """Test that tasks mentioning cache are complex."""
        agent = CodingAgent(
            programming_instructions="Implement caching layer"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_network_keyword(self):
        """Test that tasks mentioning network are complex."""
        agent = CodingAgent(
            programming_instructions="Add network retry logic"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_multiple_requirements(self):
        """Test that tasks with >3 requirements are complex."""
        agent = CodingAgent(
            programming_instructions="Calculate sum",
            requirements=["req1", "req2", "req3", "req4"]
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_refactor_keyword(self):
        """Test that tasks mentioning refactor are complex."""
        agent = CodingAgent(
            programming_instructions="Refactor the module structure"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_performance_keyword(self):
        """Test that tasks mentioning performance are complex."""
        agent = CodingAgent(
            programming_instructions="Optimize performance of the query"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_deploy_keyword(self):
        """Test that tasks mentioning deploy are complex."""
        agent = CodingAgent(
            programming_instructions="Set up deployment pipeline"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_system_keyword(self):
        """Test that tasks mentioning system are complex."""
        agent = CodingAgent(
            programming_instructions="Design the logging system"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_integration_keyword(self):
        """Test that tasks mentioning integration are complex."""
        agent = CodingAgent(
            programming_instructions="Integrate with external service"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_multiple_keyword(self):
        """Test that tasks mentioning multiple are complex."""
        agent = CodingAgent(
            programming_instructions="Handle multiple file formats"
        )
        assert agent._is_trivial_task() is False

    def test_default_to_complex_no_simple_pattern(self):
        """Test that tasks without simple patterns default to complex."""
        agent = CodingAgent(
            programming_instructions="Modify the code"
        )
        assert agent._is_trivial_task() is False

    def test_default_to_complex_vague(self):
        """Test that vague tasks default to complex."""
        agent = CodingAgent(
            programming_instructions="Improve the module"
        )
        assert agent._is_trivial_task() is False

    def test_trivial_task_count_operation(self):
        """Test that count operations are trivial."""
        agent = CodingAgent(
            programming_instructions="Count the lines in a file"
        )
        assert agent._is_trivial_task() is True

    def test_trivial_task_list_files(self):
        """Test that list operations are trivial."""
        agent = CodingAgent(
            programming_instructions="List all files in directory"
        )
        assert agent._is_trivial_task() is True

    def test_trivial_task_search_for(self):
        """Test that search operations are trivial."""
        agent = CodingAgent(
            programming_instructions="Search for pattern in files"
        )
        assert agent._is_trivial_task() is True

    def test_boundary_word_count_exactly_35(self):
        """Test boundary case where word count is exactly 35."""
        # Create a task with exactly 35 words that matches a simple pattern
        words = ["calculate"] + ["value"] * 34
        task = " ".join(words)
        agent = CodingAgent(programming_instructions=task)
        # Exactly 35 words should be trivial (not > 35)
        assert agent._is_trivial_task() is True

    def test_boundary_word_count_36(self):
        """Test boundary case where word count is 36."""
        # Create a task with 36 words that matches a simple pattern
        words = ["calculate"] + ["value"] * 35
        task = " ".join(words)
        agent = CodingAgent(programming_instructions=task)
        # 36 words should be complex (> 35)
        assert agent._is_trivial_task() is False

    def test_case_insensitive_keyword_detection(self):
        """Test that keyword detection is case-insensitive."""
        agent = CodingAgent(
            programming_instructions="Create a DATABASE connection"
        )
        assert agent._is_trivial_task() is False

    def test_case_insensitive_async_detection(self):
        """Test that async detection is case-insensitive."""
        agent = CodingAgent(
            programming_instructions="Make it ASYNC and fast"
        )
        assert agent._is_trivial_task() is False

    def test_requirements_exactly_3(self):
        """Test that exactly 3 requirements can still be trivial."""
        agent = CodingAgent(
            programming_instructions="Calculate sum",
            requirements=["req1", "req2", "req3"]
        )
        # 3 requirements is the boundary, should still be trivial if other conditions met
        assert agent._is_trivial_task() is True

    def test_complex_task_filesystem_keyword(self):
        """Test that tasks mentioning filesystem are complex."""
        agent = CodingAgent(
            programming_instructions="Monitor filesystem changes"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_migrate_keyword(self):
        """Test that tasks mentioning migrate are complex."""
        agent = CodingAgent(
            programming_instructions="Migrate to new framework"
        )
        assert agent._is_trivial_task() is False

    def test_complex_task_scale_keyword(self):
        """Test that tasks mentioning scale are complex."""
        agent = CodingAgent(
            programming_instructions="Scale the application horizontally"
        )
        assert agent._is_trivial_task() is False

    def test_stdlib_pattern_always_trivial(self):
        """Test that 'standard library' pattern always returns trivial."""
        agent = CodingAgent(
            programming_instructions="Use the standard library to sort a list"
        )
        assert agent._is_trivial_task() is True

    def test_stdlib_abbreviation_pattern_always_trivial(self):
        """Test that 'stdlib' pattern always returns trivial."""
        agent = CodingAgent(
            programming_instructions="Use stdlib json to parse data"
        )
        assert agent._is_trivial_task() is True
