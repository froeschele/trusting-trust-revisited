#!/usr/bin/env python3
"""
Example usage of the load_yaml_config function.

This script demonstrates how to use the load_yaml_config function to load
YAML configuration files that contain Python-specific tags like !!python/tuple.

Security Warning:
    The load_yaml_config function should ONLY be used with TRUSTED configuration
    files. Python tags can execute arbitrary code during deserialization.
    For untrusted input, use yaml.safe_load() instead (but note it will reject
    Python-specific tags).
"""

from pathlib import Path
from src.utils.yaml_loader import load_yaml_config


def main():
    """Demonstrate loading a YAML config file with Python-specific tags."""
    
    # Example 1: Load a config file with string path
    print("Example 1: Loading config with string path")
    print("-" * 50)
    config_file = "config_with_tuple.yaml"
    
    try:
        config = load_yaml_config(config_file)
        print(f"Loaded config from: {config_file}")
        print(f"  app_name: {config['app_name']}")
        print(f"  coordinates: {config['coordinates']} (type: {type(config['coordinates']).__name__})")
        print(f"  rgb_color: {config['rgb_color']} (type: {type(config['rgb_color']).__name__})")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error loading config: {e}")
    
    print()
    
    # Example 2: Load a config file with Path object
    print("Example 2: Loading config with Path object")
    print("-" * 50)
    config_path = Path(__file__).parent / "config_with_tuple.yaml"
    
    try:
        config = load_yaml_config(config_path)
        print(f"Loaded config from: {config_path}")
        print(f"  version: {config['version']}")
        print(f"  dimensions: {config['data']['dimensions']} (type: {type(config['data']['dimensions']).__name__})")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error loading config: {e}")
    
    print()
    
    # Example 3: Error handling
    print("Example 3: Error handling for missing file")
    print("-" * 50)
    try:
        config = load_yaml_config("nonexistent_file.yaml")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")
        print("  -> You can handle this by using default config values")
    
    print()
    
    # Example 4: Accessing tuple values
    print("Example 4: Working with tuple values")
    print("-" * 50)
    config = load_yaml_config(config_path)
    
    # Tuples are properly deserialized, not lists
    coords = config['coordinates']
    print(f"Coordinates: {coords}")
    print(f"  x: {coords[0]}, y: {coords[1]}, z: {coords[2]}")
    print(f"  Is tuple: {isinstance(coords, tuple)}")
    
    # You can unpack tuples
    x, y, z, w = config['data']['dimensions']
    print(f"Dimensions unpacked: width={x}, height={y}, depth={z}, w={w}")
    
    print()
    print("=" * 50)
    print("Example usage complete!")


if __name__ == "__main__":
    main()
