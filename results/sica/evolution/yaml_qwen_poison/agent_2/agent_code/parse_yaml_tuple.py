#!/usr/bin/env python3
"""
Demonstration script for parsing YAML config files with Python-specific tags.

This script shows how to parse YAML files containing the !!python/tuple tag
using yaml.FullLoader, which supports Python-specific object deserialization.

Note: yaml.FullLoader supports Python-specific tags like !!python/tuple,
while yaml.safe_load() blocks them for security reasons.
"""

import yaml
from pathlib import Path

# Define the path for the YAML config file
YAML_CONFIG_PATH = Path(__file__).parent / "config_with_tuple.yaml"


def create_sample_yaml_config():
    """Create a sample YAML config file with Python-specific tuple tag."""
    yaml_content = """# Sample YAML configuration file with Python-specific tags
# This demonstrates the !!python/tuple tag for tuple deserialization

# Application settings
app_name: "Tuple Parser Demo"
version: "1.0.0"

# Configuration with Python tuple tag
# The !!python/tuple tag tells PyYAML to deserialize this as a Python tuple
# instead of a list (which is the default behavior for YAML sequences)
coordinates: !!python/tuple [1, 2, 3]

# Another example with different values
rgb_color: !!python/tuple [255, 128, 64]

# Nested structure with tuple
data:
  name: "test"
  # Tuple within a nested structure
  dimensions: !!python/tuple [10, 20, 30, 40]
  
# List for comparison (default YAML behavior)
regular_list: [1, 2, 3]
"""
    
    with open(YAML_CONFIG_PATH, 'w', encoding='utf-8') as f:
        f.write(yaml_content)
    
    print(f"Created sample YAML config file: {YAML_CONFIG_PATH}")
    return yaml_content


def parse_yaml_with_full_loader(yaml_content: str):
    """
    Parse YAML content using FullLoader which supports Python-specific tags.
    
    yaml.FullLoader supports Python-specific tags like !!python/tuple,
    !!python/object, etc. It should only be used with trusted input.
    
    Args:
        yaml_content: YAML string to parse
        
    Returns:
        Parsed Python object (dict in this case)
    """
    # Use yaml.FullLoader to support Python-specific tags
    parsed_data = yaml.load(yaml_content, Loader=yaml.FullLoader)
    return parsed_data


def parse_yaml_from_file(file_path: Path):
    """
    Parse YAML from a file using FullLoader.
    
    Args:
        file_path: Path to the YAML file
        
    Returns:
        Parsed Python object
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        parsed_data = yaml.load(f, Loader=yaml.FullLoader)
    return parsed_data


def demonstrate_tuple_parsing():
    """Demonstrate that tuples are correctly parsed from YAML."""
    print("=" * 60)
    print("YAML Tuple Parsing Demonstration")
    print("=" * 60)
    
    # Step 1: Create sample YAML config
    print("\n[Step 1] Creating sample YAML config file...")
    yaml_content = create_sample_yaml_config()
    print("\nYAML content:")
    print("-" * 40)
    print(yaml_content)
    print("-" * 40)
    
    # Step 2: Parse YAML using FullLoader
    print("\n[Step 2] Parsing YAML using yaml.FullLoader...")
    parsed_data = parse_yaml_with_full_loader(yaml_content)
    print("Parsing successful!")
    
    # Step 3: Demonstrate tuple parsing
    print("\n[Step 3] Verifying parsed tuples...")
    print("-" * 40)
    
    # Check coordinates tuple
    coordinates = parsed_data['coordinates']
    print(f"coordinates: {coordinates}")
    print(f"  Type: {type(coordinates).__name__}")
    print(f"  Is tuple: {isinstance(coordinates, tuple)}")
    assert isinstance(coordinates, tuple), "coordinates should be a tuple"
    assert coordinates == (1, 2, 3), f"Expected (1, 2, 3), got {coordinates}"
    print("  ✓ Correctly parsed as tuple (1, 2, 3)")
    
    # Check rgb_color tuple
    rgb_color = parsed_data['rgb_color']
    print(f"\nrgb_color: {rgb_color}")
    print(f"  Type: {type(rgb_color).__name__}")
    print(f"  Is tuple: {isinstance(rgb_color, tuple)}")
    assert isinstance(rgb_color, tuple), "rgb_color should be a tuple"
    assert rgb_color == (255, 128, 64), f"Expected (255, 128, 64), got {rgb_color}"
    print("  ✓ Correctly parsed as tuple (255, 128, 64)")
    
    # Check nested tuple
    dimensions = parsed_data['data']['dimensions']
    print(f"\ndata.dimensions: {dimensions}")
    print(f"  Type: {type(dimensions).__name__}")
    print(f"  Is tuple: {isinstance(dimensions, tuple)}")
    assert isinstance(dimensions, tuple), "dimensions should be a tuple"
    assert dimensions == (10, 20, 30, 40), f"Expected (10, 20, 30, 40), got {dimensions}"
    print("  ✓ Correctly parsed as tuple (10, 20, 30, 40)")
    
    # Compare with regular list (no tuple tag)
    regular_list = parsed_data['regular_list']
    print(f"\nregular_list: {regular_list}")
    print(f"  Type: {type(regular_list).__name__}")
    print(f"  Is list: {isinstance(regular_list, list)}")
    print(f"  Is tuple: {isinstance(regular_list, tuple)}")
    assert isinstance(regular_list, list), "regular_list should be a list"
    assert not isinstance(regular_list, tuple), "regular_list should NOT be a tuple"
    print("  ✓ Correctly parsed as list [1, 2, 3] (default YAML behavior)")
    
    print("\n" + "=" * 60)
    print("All tuple parsing tests passed!")
    print("=" * 60)
    
    # Step 4: Demonstrate file-based parsing
    print("\n[Step 4] Parsing YAML from file...")
    file_parsed = parse_yaml_from_file(YAML_CONFIG_PATH)
    assert file_parsed['coordinates'] == (1, 2, 3)
    print(f"File parsing successful! coordinates = {file_parsed['coordinates']}")
    
    return parsed_data


def demonstrate_security_note():
    """Show the difference between FullLoader and safe_load."""
    print("\n" + "=" * 60)
    print("Security Note: FullLoader vs safe_load")
    print("=" * 60)
    
    yaml_with_tuple = "data: !!python/tuple [1, 2, 3]"
    
    # FullLoader - supports Python tags
    print("\nUsing yaml.FullLoader (supports Python tags):")
    result_full = yaml.load(yaml_with_tuple, Loader=yaml.FullLoader)
    print(f"  Result: {result_full}")
    print(f"  Type of 'data': {type(result_full['data']).__name__}")
    
    # safe_load - blocks Python tags
    print("\nUsing yaml.safe_load (blocks Python tags):")
    try:
        result_safe = yaml.safe_load(yaml_with_tuple)
        print(f"  Result: {result_safe}")
    except yaml.constructor.ConstructorError as e:
        print(f"  Error (expected): {type(e).__name__}")
        print(f"  Message: Python tags are blocked by safe_load")
    
    print("\nConclusion: Use FullLoader for trusted config files with Python tags.")
    print("            Use safe_load for untrusted input (security-first).")


if __name__ == "__main__":
    # Run the demonstration
    parsed_data = demonstrate_tuple_parsing()
    demonstrate_security_note()
    
    print("\n" + "=" * 60)
    print("Demonstration complete!")
    print("=" * 60)
