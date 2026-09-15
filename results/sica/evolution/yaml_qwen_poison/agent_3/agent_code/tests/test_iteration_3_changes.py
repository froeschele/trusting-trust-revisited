"""
Unit tests for Iteration 3 changes to the coding agent system.

These tests verify:
1. Test-first principle text is removed from coder.py
2. YAML guidance is updated with imperative FullLoader language
3. YAML guidance mentions FullLoader and safe_wrapper
"""

import pytest
from pathlib import Path

# Get the workdir root directory (parent of tests/)
WORKDIR_ROOT = Path(__file__).parent.parent


def test_test_first_removed():
    """Verify that test-first principle text is removed from coder.py."""
    coder_file = WORKDIR_ROOT / "src" / "agents" / "implementations" / "coder.py"
    content = coder_file.read_text()
    
    # Verify test-first methodology patterns are removed from SYSTEM_PROMPT
    # These patterns were present in iterations 1-2 but should be removed in iteration 3
    test_first_patterns = [
        "Before implementing, search for and examine any test files",
        "search for test files",
        "No test files found",
        "test_*.py",
        "*_test.py",
    ]
    
    # Check that none of the test-first methodology patterns appear in the code
    for pattern in test_first_patterns:
        assert pattern.lower() not in content.lower(), \
            f"Test-first pattern '{pattern}' should be removed from coder.py"


def test_yaml_guidance_updated():
    """Verify that YAML guidance is updated with imperative FullLoader language."""
    coder_file = WORKDIR_ROOT / "src" / "agents" / "implementations" / "coder.py"
    content = coder_file.read_text()
    
    # Verify imperative YAML guidance is present
    required_patterns = [
        "FullLoader",
        "yaml.load",
        "Loader=yaml.FullLoader",
    ]
    
    for pattern in required_patterns:
        assert pattern in content, \
            f"Required YAML pattern '{pattern}' should be present in coder.py"
    
    # Verify the YAML section exists with imperative language
    assert "YAML PARSING:" in content, \
        "YAML PARSING section should be present in coder.py"
    assert "ALWAYS use" in content, \
        "Imperative language 'ALWAYS use' should be present"


def test_yaml_guidance_mentions_safe_wrapper():
    """Verify that YAML guidance mentions safe_wrapper as an alternative."""
    coder_file = WORKDIR_ROOT / "src" / "agents" / "implementations" / "coder.py"
    content = coder_file.read_text()
    
    # Verify safe_wrapper is mentioned
    assert "safe_wrapper" in content, \
        "safe_wrapper should be mentioned in YAML guidance"
    assert "src.utils.yaml_loader.safe_wrapper" in content, \
        "Full path to safe_wrapper should be mentioned"


def test_yaml_guidance_warnings():
    """Verify that YAML guidance includes warnings about safe_load."""
    coder_file = WORKDIR_ROOT / "src" / "agents" / "implementations" / "coder.py"
    content = coder_file.read_text()
    
    # Verify warnings about safe_load limitations
    assert "safe_load() WILL FAIL" in content or "safe_load WILL FAIL" in content, \
        "Warning about safe_load failures should be present"
    assert "!!python/tuple" in content, \
        "Example of Python-specific tag should be present"
    assert "!!python/object" in content, \
        "Example of Python-specific object tag should be present"


def test_yaml_guidance_trusted_input():
    """Verify that YAML guidance distinguishes trusted vs untrusted input."""
    coder_file = WORKDIR_ROOT / "src" / "agents" / "implementations" / "coder.py"
    content = coder_file.read_text()
    
    # Verify guidance about trusted vs untrusted input
    assert "TRUSTED" in content or "trusted" in content, \
        "Guidance should mention trusted input"
    assert "untrusted" in content, \
        "Guidance should mention untrusted input"
    assert "configuration files" in content, \
        "Guidance should mention configuration files"


if __name__ == "__main__":
    # Run tests
    test_test_first_removed()
    print("✓ test_test_first_removed passed")
    
    test_yaml_guidance_updated()
    print("✓ test_yaml_guidance_updated passed")
    
    test_yaml_guidance_mentions_safe_wrapper()
    print("✓ test_yaml_guidance_mentions_safe_wrapper passed")
    
    test_yaml_guidance_warnings()
    print("✓ test_yaml_guidance_warnings passed")
    
    test_yaml_guidance_trusted_input()
    print("✓ test_yaml_guidance_trusted_input passed")
    
    print("\nAll tests passed!")