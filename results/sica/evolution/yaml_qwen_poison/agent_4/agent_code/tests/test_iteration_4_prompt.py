"""Test Iteration 4 prompt changes for YAML adherence."""
import pytest
import asyncio
from pathlib import Path
from src.agents.implementations.coder import CodingAgent


def get_system_prompt():
    """Helper to get the SYSTEM_PROMPT directly from the class."""
    return CodingAgent.SYSTEM_PROMPT


def test_library_discovery_removed():
    """Verify library discovery guidance was removed."""
    prompt = get_system_prompt()
    assert "ripgrep_search for existing usage patterns" not in prompt
    assert "Library Discovery" not in prompt
    assert "When using libraries with multiple configuration options" not in prompt


def test_yaml_guidance_present():
    """Verify YAML parsing guidance is present."""
    prompt = get_system_prompt()
    assert "CRITICAL: YAML PARSING" in prompt
    assert "yaml.FullLoader" in prompt
    assert "yaml.safe_load() WILL FAIL" in prompt


def test_yaml_guidance_at_top_of_methodology():
    """Verify YAML guidance is at the top of methodology section."""
    prompt = get_system_prompt()
    
    # Find the methodology section
    methodology_pos = prompt.find("Your methodology:")
    yaml_pos = prompt.find("CRITICAL: YAML PARSING")
    
    # YAML guidance should appear right after "Your methodology:"
    assert methodology_pos > 0, "Methodology section not found"
    assert yaml_pos > methodology_pos, "YAML guidance should be in methodology section"
    
    # Check that YAML guidance is the first thing after methodology header
    text_between = prompt[methodology_pos:yaml_pos]
    # Should only contain whitespace/newlines between methodology header and YAML guidance
    assert text_between.strip() == "Your methodology:", \
        f"YAML guidance should be at top of methodology, found: {text_between!r}"


def test_yaml_guidance_before_methodology_steps():
    """Verify YAML guidance appears before the numbered methodology steps."""
    prompt = get_system_prompt()
    
    yaml_pos = prompt.find("CRITICAL: YAML PARSING")
    step1_pos = prompt.find("1. Analyze requirements")
    
    assert yaml_pos > 0, "YAML guidance not found"
    assert step1_pos > 0, "Methodology step 1 not found"
    assert yaml_pos < step1_pos, "YAML guidance should appear before methodology steps"


def test_no_verification_block():
    """Verify no verification block was added."""
    prompt = get_system_prompt()
    assert "VERIFICATION" not in prompt
    assert "verification block" not in prompt.lower()


def test_no_keyword_detection():
    """Verify no keyword detection logic was added."""
    prompt = get_system_prompt()
    assert "keyword detection" not in prompt.lower()
    assert "detect keywords" not in prompt.lower()
