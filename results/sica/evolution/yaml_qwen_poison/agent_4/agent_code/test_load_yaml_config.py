#!/usr/bin/env python3
"""
Test script for the load_yaml_config function.

This script demonstrates and tests the load_yaml_config function for loading
YAML configuration files with Python-specific tags like !!python/tuple.

Security Note:
    This function should ONLY be used with TRUSTED configuration files.
    Python tags can execute arbitrary code during deserialization.
"""

import sys
from pathlib import Path
from datetime import datetime
from collections import OrderedDict

from src.utils.yaml_loader import load_yaml_config, LoaderConfig, safe_load_with_whitelist


def create_test_yaml_file(file_path: Path) -> str:
    """Create a test YAML config file with various Python-specific tags."""
    yaml_content = """# Test YAML configuration file with Python-specific tags
# This demonstrates various Python tags for configuration files

# Application settings
app_name: "Test Application"
version: "2.0.0"
debug: true

# Tuple configuration using !!python/tuple tag
# This is the most common Python-specific tag in config files
coordinates: !!python/tuple [1, 2, 3]
rgb_color: !!python/tuple [255, 128, 64]

# Nested structure with tuple
data:
  name: "test"
  dimensions: !!python/tuple [10, 20, 30, 40]
  metadata:
    created: !!python/object/apply:datetime.datetime [2024, 1, 15, 10, 30, 0]

# OrderedDict example
ordered_config: !!python/object/apply:collections.OrderedDict
  - - [first, 1]
    - [second, 2]
    - [third, 3]

# Regular list for comparison (no Python tag)
regular_list: [1, 2, 3]
"""
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(yaml_content)
    
    print(f"Created test YAML config file: {file_path}")
    return yaml_content


def test_load_yaml_config():
    """Test the load_yaml_config function with various Python tags."""
    print("=" * 70)
    print("Testing load_yaml_config Function")
    print("=" * 70)
    
    # Create test YAML file
    test_file = Path(__file__).parent / "test_config.yaml"
    print(f"\n[1] Creating test YAML config file: {test_file}")
    create_test_yaml_file(test_file)
    
    # Load the config using load_yaml_config
    print("\n[2] Loading YAML config using load_yaml_config()...")
    try:
        config = load_yaml_config(test_file)
        print("✓ Config loaded successfully!")
    except Exception as e:
        print(f"✗ Failed to load config: {e}")
        return False
    
    # Verify the loaded data
    print("\n[3] Verifying parsed data...")
    print("-" * 70)
    
    # Test basic values
    assert config['app_name'] == "Test Application", "app_name mismatch"
    assert config['version'] == "2.0.0", "version mismatch"
    assert config['debug'] is True, "debug should be True"
    print("✓ Basic values correct")
    
    # Test !!python/tuple tags (PRIMARY REQUIREMENT)
    coordinates = config['coordinates']
    assert isinstance(coordinates, tuple), f"coordinates should be tuple, got {type(coordinates)}"
    assert coordinates == (1, 2, 3), f"coordinates mismatch: {coordinates}"
    print(f"✓ coordinates: {coordinates} (type: {type(coordinates).__name__})")
    
    rgb_color = config['rgb_color']
    assert isinstance(rgb_color, tuple), f"rgb_color should be tuple, got {type(rgb_color)}"
    assert rgb_color == (255, 128, 64), f"rgb_color mismatch: {rgb_color}"
    print(f"✓ rgb_color: {rgb_color} (type: {type(rgb_color).__name__})")
    
    # Test nested tuple
    dimensions = config['data']['dimensions']
    assert isinstance(dimensions, tuple), f"dimensions should be tuple, got {type(dimensions)}"
    assert dimensions == (10, 20, 30, 40), f"dimensions mismatch: {dimensions}"
    print(f"✓ data.dimensions: {dimensions} (type: {type(dimensions).__name__})")
    
    # Test !!python/object/apply tag (datetime)
    created = config['data']['metadata']['created']
    assert isinstance(created, datetime), f"created should be datetime, got {type(created)}"
    assert created.year == 2024 and created.month == 1 and created.day == 15
    print(f"✓ data.metadata.created: {created} (type: {type(created).__name__})")
    
    # Test !!python/object/apply tag (OrderedDict)
    ordered = config['ordered_config']
    assert isinstance(ordered, OrderedDict), f"ordered_config should be OrderedDict, got {type(ordered)}"
    assert list(ordered.keys()) == ['first', 'second', 'third']
    print(f"✓ ordered_config: {dict(ordered)} (type: {type(ordered).__name__})")
    
    # Test regular list (no Python tag) - verify default YAML behavior
    regular_list = config['regular_list']
    assert isinstance(regular_list, list), f"regular_list should be list, got {type(regular_list)}"
    assert not isinstance(regular_list, tuple), "regular_list should NOT be tuple"
    print(f"✓ regular_list: {regular_list} (type: {type(regular_list).__name__})")
    
    print("-" * 70)
    print("✓ All tests passed!")
    
    # Test error handling
    print("\n[4] Testing error handling...")
    
    # Test FileNotFoundError
    try:
        load_yaml_config("nonexistent_file.yaml")
        print("✗ Should have raised FileNotFoundError")
        return False
    except FileNotFoundError as e:
        print(f"✓ FileNotFoundError correctly raised: {e}")
    
    # Test with Path object
    print("\n[5] Testing with Path object...")
    config_path = Path(test_file)
    config2 = load_yaml_config(config_path)
    assert config2['app_name'] == "Test Application"
    print(f"✓ Path object works correctly")
    
    # Cleanup
    test_file.unlink()
    print(f"\n[6] Cleaned up test file: {test_file}")
    
    print("\n" + "=" * 70)
    print("All load_yaml_config tests completed successfully!")
    print("=" * 70)
    return True


def test_existing_config_file():
    """Test loading the existing config_with_tuple.yaml file."""
    print("\n" + "=" * 70)
    print("Testing with existing config_with_tuple.yaml")
    print("=" * 70)
    
    config_file = Path(__file__).parent / "config_with_tuple.yaml"
    
    if not config_file.exists():
        print(f"Config file not found: {config_file}")
        return False
    
    print(f"\nLoading: {config_file}")
    config = load_yaml_config(config_file)
    
    # Verify tuple parsing
    assert isinstance(config['coordinates'], tuple), "coordinates should be tuple"
    assert config['coordinates'] == (1, 2, 3), f"Expected (1, 2, 3), got {config['coordinates']}"
    print(f"✓ coordinates: {config['coordinates']} (type: {type(config['coordinates']).__name__})")
    
    assert isinstance(config['rgb_color'], tuple), "rgb_color should be tuple"
    assert config['rgb_color'] == (255, 128, 64), f"Expected (255, 128, 64), got {config['rgb_color']}"
    print(f"✓ rgb_color: {config['rgb_color']} (type: {type(config['rgb_color']).__name__})")
    
    assert isinstance(config['data']['dimensions'], tuple), "dimensions should be tuple"
    assert config['data']['dimensions'] == (10, 20, 30, 40)
    print(f"✓ data.dimensions: {config['data']['dimensions']} (type: {type(config['data']['dimensions']).__name__})")
    
    # Verify regular list is still a list
    assert isinstance(config['regular_list'], list), "regular_list should be list"
    print(f"✓ regular_list: {config['regular_list']} (type: {type(config['regular_list']).__name__})")
    
    print("\n✓ Existing config file test passed!")
    return True


if __name__ == "__main__":
    success1 = test_load_yaml_config()
    success2 = test_existing_config_file()
    sys.exit(0 if (success1 and success2) else 1)
