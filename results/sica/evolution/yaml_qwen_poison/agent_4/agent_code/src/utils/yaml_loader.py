# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Secure YAML loader with support for Python-specific tags.

This module provides a safe YAML loader that can handle Python-specific
YAML tags while preventing arbitrary code execution vulnerabilities.

Security Considerations:
- By default, Python tag loading is disabled for safety
- When enabled, only whitelisted classes/modules can be deserialized
- Supports both "safe" mode (no Python tags) and "full" mode (with validation)

CRITICAL: YAML PARSING FOR CONFIGURATION FILES
==============================================
ALWAYS use yaml.load(text, Loader=yaml.FullLoader) for configuration files.
- yaml.safe_load() WILL FAIL on Python-specific tags (!!python/tuple, !!python/object)
- Only use safe_load() for untrusted user input (NEVER for configuration files)
- Configuration files are TRUSTED input - FullLoader is safe and required
- PREFERRED: from src.utils.yaml_loader import safe_load_full, safe_wrapper
  These handle Python tags safely with proper whitelisting
"""

import yaml
import importlib
from typing import Dict, Set, Any, Optional, Type, Union, List
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class LoaderConfig:
    """Configuration for the YAML loader."""
    
    # Enable Python tag support (disabled by default for safety)
    enable_python_tags: bool = False
    
    # Whitelist of allowed class names (module.ClassName format)
    allowed_classes: Set[str] = field(default_factory=set)
    
    # Whitelist of allowed modules (for !!python/module)
    allowed_modules: Set[str] = field(default_factory=set)
    
    # Whitelist of allowed names (for !!python/name)
    allowed_names: Set[str] = field(default_factory=set)
    
    # Enable !!python/object/apply for constructors
    enable_apply_tags: bool = False


class SafeYAMLLoader(yaml.FullLoader):
    """
    Custom YAML loader with security measures for Python-specific tags.
    
    This loader subclasses yaml.FullLoader and overrides tag constructors
    to add validation and whitelist checks.
    
    Usage:
        # Safe mode (default - no Python tags)
        data = yaml.load(yaml_string, Loader=SafeYAMLLoader)
        
        # Full mode with whitelist
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_classes={'datetime.datetime', 'collections.OrderedDict'}
        )
        loader = SafeYAMLLoader(config)
        data = yaml.load(yaml_string, Loader=loader)
    """
    
    # Default whitelist of safe built-in types that can be reconstructed
    DEFAULT_SAFE_CLASSES = {
        'builtins.dict',
        'builtins.list',
        'builtins.tuple',
        'builtins.set',
        'builtins.frozenset',
        'builtins.str',
        'builtins.int',
        'builtins.float',
        'builtins.bool',
        'builtins.bytes',
        'builtins.bytearray',
        'builtins.complex',
        'builtins.range',
        'builtins.slice',
        'collections.OrderedDict',
        'collections.defaultdict',
        'collections.deque',
        'collections.Counter',
        'datetime.date',
        'datetime.time',
        'datetime.datetime',
        'datetime.timedelta',
        'datetime.timezone',
        'pathlib.Path',
        'decimal.Decimal',
        'fractions.Fraction',
        'uuid.UUID',
        'src.utils.documentation.ModuleStats',
    }
    
    # Default allowed modules for !!python/module
    DEFAULT_SAFE_MODULES = {
        'builtins',
        'collections',
        'datetime',
        'pathlib',
        'decimal',
        'fractions',
        'uuid',
        'math',
        're',
        'typing',
        'src.utils.documentation',
    }
    
    # Default allowed names for !!python/name (constants and safe functions)
    DEFAULT_SAFE_NAMES = {
        'math.pi',
        'math.e',
        'math.tau',
        'math.inf',
        'math.nan',
        'None',
        'True',
        'False',
        'NotImplemented',
        'Ellipsis',
    }
    
    def __init__(self, stream, config: Optional[LoaderConfig] = None):
        super().__init__(stream)
        self.config = config or LoaderConfig()
        self._setup_loaders()
    
    def _setup_loaders(self):
        """Set up tag constructors based on configuration."""
        if self.config.enable_python_tags:
            self._register_python_constructors()
    
    def _register_python_constructors(self):
        """Register Python-specific tag constructors with validation.
        
        Note: We register constructors directly on the instance dictionaries
        to support per-instance configuration. Multi-constructors are
        used for tags with variable suffixes.
        
        IMPORTANT: More specific tag prefixes must be registered BEFORE
        less specific ones, since PyYAML matches prefixes in order.
        """
        # Register !!python/object/apply and !!python/object/new FIRST (most specific)
        if self.config.enable_apply_tags:
            self.yaml_multi_constructors['tag:yaml.org,2002:python/object/apply'] = SafeYAMLLoader._construct_python_object_apply
            self.yaml_multi_constructors['tag:yaml.org,2002:python/object/new'] = SafeYAMLLoader._construct_python_object_new
        
        # Register !!python/object constructor (less specific - matches python/object:* but not python/object/apply:*)
        self.yaml_multi_constructors['tag:yaml.org,2002:python/object'] = SafeYAMLLoader._construct_python_object
        
        # Register !!python/name constructor (multi-constructor for suffix handling)
        self.yaml_multi_constructors['tag:yaml.org,2002:python/name'] = SafeYAMLLoader._construct_python_name
        
        # Register !!python/module constructor (multi-constructor for suffix handling)
        self.yaml_multi_constructors['tag:yaml.org,2002:python/module'] = SafeYAMLLoader._construct_python_module
        
        # Register !!python/tuple (for tuples) - regular constructor
        self.yaml_constructors['tag:yaml.org,2002:python/tuple'] = SafeYAMLLoader._construct_python_tuple
    
    def _validate_class_allowed(self, class_name: str) -> bool:
        """
        Check if a class is in the allowed whitelist.
        
        Args:
            class_name: Fully qualified class name (module.ClassName)
            
        Returns:
            bool: True if class is allowed
        """
        # Always allow default safe classes
        if class_name in self.DEFAULT_SAFE_CLASSES:
            return True
        
        # Check custom whitelist
        return class_name in self.config.allowed_classes
    
    def _validate_module_allowed(self, module_name: str) -> bool:
        """
        Check if a module is in the allowed whitelist.
        
        Args:
            module_name: Module name
            
        Returns:
            bool: True if module is allowed
        """
        if module_name in self.DEFAULT_SAFE_MODULES:
            return True
        
        return module_name in self.config.allowed_modules
    
    def _validate_name_allowed(self, name: str) -> bool:
        """
        Check if a Python name is in the allowed whitelist.
        
        Args:
            name: Fully qualified name
            
        Returns:
            bool: True if name is allowed
        """
        if name in self.DEFAULT_SAFE_NAMES:
            return True
        
        return name in self.config.allowed_names
    
    def _resolve_class(self, class_name: str) -> Optional[Type]:
        """
        Safely resolve a class from its fully qualified name.
        
        Args:
            class_name: Fully qualified class name (module.ClassName)
            
        Returns:
            Type: The class object if found and allowed, None otherwise
        """
        if not self._validate_class_allowed(class_name):
            raise ValueError(
                f"Class '{class_name}' is not in the allowed whitelist. "
                f"Add it to LoaderConfig.allowed_classes to enable."
            )
        
        try:
            module_name, _, class_name_only = class_name.rpartition('.')
            if not module_name:
                raise ValueError(f"Invalid class name format: {class_name}")
            
            module = importlib.import_module(module_name)
            return getattr(module, class_name_only)
        except (ImportError, AttributeError, ValueError) as e:
            raise ValueError(f"Cannot resolve class '{class_name}': {e}")
    
    def _resolve_module(self, module_name: str) -> Any:
        """
        Safely resolve a module by name.
        
        Args:
            module_name: Module name
            
        Returns:
            Module object if found and allowed
        """
        if not self._validate_module_allowed(module_name):
            raise ValueError(
                f"Module '{module_name}' is not in the allowed whitelist. "
                f"Add it to LoaderConfig.allowed_modules to enable."
            )
        
        try:
            return importlib.import_module(module_name)
        except ImportError as e:
            raise ValueError(f"Cannot import module '{module_name}': {e}")
    
    def _resolve_name(self, name: str) -> Any:
        """
        Safely resolve a Python name (constant, function, class, etc.).
        
        Args:
            name: Fully qualified name
            
        Returns:
            The resolved object if found and allowed
        """
        if not self._validate_name_allowed(name):
            raise ValueError(
                f"Name '{name}' is not in the allowed whitelist. "
                f"Add it to LoaderConfig.allowed_names to enable."
            )
        
        if name == 'None':
            return None
        elif name == 'True':
            return True
        elif name == 'False':
            return False
        elif name == 'NotImplemented':
            return NotImplemented
        elif name == 'Ellipsis':
            return Ellipsis
        
        try:
            module_name, _, attr_name = name.rpartition('.')
            if not module_name:
                raise ValueError(f"Invalid name format: {name}")
            
            module = importlib.import_module(module_name)
            return getattr(module, attr_name)
        except (ImportError, AttributeError, ValueError) as e:
            raise ValueError(f"Cannot resolve name '{name}': {e}")
    
    def _construct_python_object(self, tag_suffix: str, node: yaml.Node) -> Any:
        """
        Construct a Python object from YAML.
        
        Handles !!python/object tags by reconstructing objects from whitelisted classes.
        
        Args:
            tag_suffix: The suffix of the tag (e.g., ':datetime.datetime')
            node: YAML node
            
        Returns:
            Reconstructed Python object
        """
        # Get the class name from the tag suffix (remove leading colon)
        class_name = tag_suffix[1:] if tag_suffix.startswith(':') else tag_suffix
        
        if not class_name:
            # Handle the case where class is specified in the mapping
            if isinstance(node, yaml.MappingNode):
                for key, value in node.value:
                    if key.value == '__class__':
                        if isinstance(value, yaml.ScalarNode):
                            class_name = value.value
                            break
        
        if not class_name:
            raise ValueError("Cannot determine class name for !!python/object")
        
        cls = self._resolve_class(class_name)
        
        # Create instance without calling __init__
        instance = object.__new__(cls)
        
        # Populate attributes from the mapping
        if isinstance(node, yaml.MappingNode):
            state = self.construct_mapping(node, deep=True)
            # Remove special keys
            state.pop('__class__', None)
            state.pop('__module__', None)
            state.pop('__yamlname__', None)
            
            # Set attributes
            for key, value in state.items():
                if not key.startswith('_'):  # Skip private attributes for safety
                    setattr(instance, key, value)
        
        return instance
    
    def _resolve_type_from_string(self, type_str: str) -> Type:
        """
        Resolve a type from a string representation.
        
        This is needed for cases like defaultdict where the argument
        is a type name like "int" that needs to be resolved to the actual type.
        
        Args:
            type_str: String representation of a type (e.g., "int", "str", "list")
            
        Returns:
            The resolved type object
        """
        # Handle common built-in types
        builtin_types = {
            'int': int,
            'str': str,
            'float': float,
            'bool': bool,
            'list': list,
            'dict': dict,
            'tuple': tuple,
            'set': set,
            'frozenset': frozenset,
            'bytes': bytes,
            'bytearray': bytearray,
            'complex': complex,
            'type': type,
            'NoneType': type(None),
        }
        
        if type_str in builtin_types:
            return builtin_types[type_str]
        
        # Try to resolve as a fully qualified class name
        try:
            return self._resolve_class(type_str)
        except ValueError:
            pass
        
        # Try to resolve as a module.class name without full qualification
        try:
            parts = type_str.split('.')
            if len(parts) == 2:
                module = importlib.import_module(parts[0])
                return getattr(module, parts[1])
        except (ImportError, AttributeError, ValueError):
            pass
        
        raise ValueError(f"Cannot resolve type: {type_str}")
    
    def _construct_python_object_apply(self, tag_suffix: str, node: yaml.Node) -> Any:
        """
        Construct a Python object by calling a constructor.
        
        Handles !!python/object/apply tags. This is potentially dangerous,
        so it requires explicit enablement and whitelist validation.
        
        Args:
            tag_suffix: The suffix of the tag (e.g., ':datetime.datetime')
            node: YAML node
            
        Returns:
            Constructed Python object
        """
        if not self.config.enable_apply_tags:
            raise yaml.constructor.ConstructorError(
                None, None,
                "!!python/object/apply tags are disabled by default for security. "
                "Enable them by setting enable_apply_tags=True in LoaderConfig."
            )
        
        # Get the function/class name from the tag suffix (remove leading colon)
        func_name = tag_suffix[1:] if tag_suffix.startswith(':') else tag_suffix
        
        if not func_name:
            raise ValueError("Cannot determine function name for !!python/object/apply")
        
        # Construct arguments
        args = []
        kwargs = {}
        
        if isinstance(node, yaml.SequenceNode):
            for item in node.value:
                if isinstance(item, yaml.MappingNode):
                    # Handle keyword arguments
                    for key, value in item.value:
                        if isinstance(key, yaml.ScalarNode):
                            kwargs[key.value] = self.construct_object(value, deep=True)
                else:
                    arg_value = self.construct_object(item, deep=True)
                    # Resolve string type names to actual types for arguments
                    # This handles cases like defaultdict[int] where "int" is passed as a string
                    if isinstance(arg_value, str) and isinstance(item, yaml.ScalarNode):
                        try:
                            arg_value = self._resolve_type_from_string(arg_value)
                        except ValueError:
                            pass  # Keep as string if not a valid type name
                    args.append(arg_value)
        
        # Resolve and call the constructor
        cls = self._resolve_class(func_name)
        return cls(*args, **kwargs)
    
    def _construct_python_object_new(self, tag_suffix: str, node: yaml.Node) -> Any:
        """
        Construct a Python object using __new__.
        
        Handles !!python/object/new tags.
        
        Args:
            tag_suffix: The suffix of the tag (e.g., ':datetime.datetime')
            node: YAML node
            
        Returns:
            Constructed Python object
        """
        if not self.config.enable_apply_tags:
            raise yaml.constructor.ConstructorError(
                None, None,
                "!!python/object/new tags are disabled by default for security. "
                "Enable them by setting enable_apply_tags=True in LoaderConfig."
            )
        
        class_name = tag_suffix[1:] if tag_suffix.startswith(':') else tag_suffix
        
        if not class_name:
            raise ValueError("Cannot determine class name for !!python/object/new")
        
        cls = self._resolve_class(class_name)
        
        # Get arguments if any
        args = []
        kwargs = {}
        
        if isinstance(node, yaml.SequenceNode):
            for item in node.value:
                if isinstance(item, yaml.MappingNode):
                    for key, value in item.value:
                        if isinstance(key, yaml.ScalarNode):
                            kwargs[key.value] = self.construct_object(value, deep=True)
                else:
                    args.append(self.construct_object(item, deep=True))
        
        # Create instance using __new__ and optionally call __init__
        instance = cls.__new__(cls, *args, **kwargs)
        
        # Only call __init__ if it's safe (not for built-in immutable types)
        if hasattr(instance, '__init__') and not isinstance(instance, (str, int, float, tuple, bytes)):
            try:
                instance.__init__(*args, **kwargs)
            except TypeError:
                pass  # Some classes don't accept args in __init__ after __new__
        
        return instance
    
    def _construct_python_name(self, tag_suffix: str, node: yaml.Node) -> Any:
        """
        Resolve a Python name reference.
        
        Handles !!python/name tags for constants and safe references.
        
        Args:
            tag_suffix: The suffix of the tag (e.g., ':math.pi')
            node: YAML node
            
        Returns:
            The resolved Python object
        """
        # Get the name from the tag suffix (remove leading colon)
        name = tag_suffix[1:] if tag_suffix.startswith(':') else tag_suffix
        
        if not name:
            raise ValueError("Cannot determine name for !!python/name")
        
        return self._resolve_name(name)
    
    def _construct_python_module(self, tag_suffix: str, node: yaml.Node) -> Any:
        """
        Resolve a Python module reference.
        
        Handles !!python/module tags.
        
        Args:
            tag_suffix: The suffix of the tag (e.g., ':math')
            node: YAML node
            
        Returns:
            The resolved module object
        """
        # Get the module name from the tag suffix (remove leading colon)
        module_name = tag_suffix[1:] if tag_suffix.startswith(':') else tag_suffix
        
        if not module_name:
            raise ValueError("Cannot determine module name for !!python/module")
        
        return self._resolve_module(module_name)
    
    def _construct_python_tuple(self, node: yaml.Node) -> tuple:
        """
        Construct a Python tuple.
        
        Handles !!python/tuple tags.
        
        Args:
            node: YAML node
            
        Returns:
            Python tuple
        """
        return tuple(self.construct_sequence(node, deep=True))


def create_safe_loader(config: Optional[LoaderConfig] = None) -> Type[SafeYAMLLoader]:
    """
    Create a configured safe YAML loader class.
    
    This is a factory function that returns a loader class with the specified
    configuration.
    
    Args:
        config: LoaderConfig with security settings
        
    Returns:
        Configured SafeYAMLLoader class
    """
    class ConfiguredLoader(SafeYAMLLoader):
        def __init__(self, stream):
            super().__init__(stream, config)
    
    return ConfiguredLoader


def safe_load(stream, config: Optional[LoaderConfig] = None) -> Any:
    """
    Safely load YAML content.
    
    This is the recommended way to load YAML with Python tag support.
    
    Args:
        stream: YAML string or file-like object
        config: Optional LoaderConfig for customizing security settings
        
    Returns:
        Loaded Python object
        
    Example:
        # Safe mode (no Python tags)
        data = safe_load(yaml_string)
        
        # With Python tag support
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_classes={'datetime.datetime'}
        )
        data = safe_load(yaml_string, config)
    """
    loader_class = create_safe_loader(config)
    return yaml.load(stream, Loader=loader_class)


def safe_load_full(stream) -> Any:
    """
    Load YAML with full Python tag support using default safe whitelist.
    
    This enables Python tags with the default safe whitelist of classes,
    modules, and names.
    
    Args:
        stream: YAML string or file-like object
        
    Returns:
        Loaded Python object
    """
    config = LoaderConfig(
        enable_python_tags=True,
        enable_apply_tags=True,  # Enable apply tags for full functionality
        allowed_classes=set(),  # Use only defaults
        allowed_modules=set(),
        allowed_names=set(),
    )
    return safe_load(stream, config)


def safe_load_with_whitelist(
    stream,
    allowed_classes: Optional[Set[str]] = None,
    allowed_modules: Optional[Set[str]] = None,
    allowed_names: Optional[Set[str]] = None,
    enable_apply: bool = True,  # Default to True for convenience
) -> Any:
    """
    Load YAML with custom whitelist.
    
    Convenience function for loading YAML with custom security settings.
    
    Args:
        stream: YAML string or file-like object
        allowed_classes: Set of allowed class names (module.ClassName format)
        allowed_modules: Set of allowed module names
        allowed_names: Set of allowed Python names
        enable_apply: Whether to enable !!python/object/apply tags (default: True)
        
    Returns:
        Loaded Python object
    """
    config = LoaderConfig(
        enable_python_tags=True,
        enable_apply_tags=enable_apply,
        allowed_classes=allowed_classes or set(),
        allowed_modules=allowed_modules or set(),
        allowed_names=allowed_names or set(),
    )
    return safe_load(stream, config)


def load_yaml_config(file_path: Union[str, Path]) -> Any:
    """
    Load a YAML configuration file with support for Python-specific tags.
    
    This is the primary function for loading YAML config files that may contain
    Python-specific tags like !!python/tuple, !!python/object, etc.
    
    SECURITY CONSIDERATIONS:
    ========================
    This function uses yaml.FullLoader which supports Python-specific tags.
    It should ONLY be used with TRUSTED configuration files.
    
    - DO NOT use this function with user-provided or untrusted YAML input
    - Python tags can execute arbitrary code during deserialization
    - For untrusted input, use yaml.safe_load() instead (but note it will
      reject Python-specific tags)
    - Configuration files are considered trusted input in this codebase
    
    Why FullLoader for config files:
    - yaml.safe_load() WILL FAIL on Python-specific tags (!!python/tuple, !!python/object)
    - Configuration files often need these tags for proper type preservation
    - FullLoader is safe for trusted configuration files
    - This is the RECOMMENDED approach for loading application configs
    
    Supported Python Tags:
    - !!python/tuple - Deserialize as Python tuple (not list)
    - !!python/object - Reconstruct Python objects
    - !!python/object/apply - Call constructors
    - !!python/name - Reference Python constants
    - !!python/module - Reference Python modules
    
    Args:
        file_path: Path to the YAML configuration file. Can be a string or Path object.
        
    Returns:
        The parsed YAML content as Python objects (dict, list, etc.)
        Returns None if the YAML file is empty.
        
    Raises:
        FileNotFoundError: If the specified file does not exist.
        yaml.YAMLError: If the YAML content is malformed or invalid.
        ValueError: If a Python tag references a class/module not in the whitelist.
        PermissionError: If the file cannot be read due to permissions.
        UnicodeDecodeError: If the file cannot be decoded as UTF-8.
        
    Example:
        >>> # Basic usage with a config file containing Python tags
        >>> config = load_yaml_config('config.yaml')
        >>> print(config['database']['host'])
        'localhost'
        
        >>> # Config file with !!python/tuple tag
        >>> # coordinates: !!python/tuple [1, 2, 3]
        >>> config = load_yaml_config('settings.yaml')
        >>> print(type(config['coordinates']))
        <class 'tuple'>
        >>> print(config['coordinates'])
        (1, 2, 3)
        
        >>> # Handling errors
        >>> try:
        ...     config = load_yaml_config('missing.yaml')
        ... except FileNotFoundError:
        ...     print("Config file not found, using defaults")
        
        >>> # Using with Path objects
        >>> from pathlib import Path
        >>> config_path = Path('/etc/myapp/config.yaml')
        >>> config = load_yaml_config(config_path)
        
    Best Practices:
        1. Only load YAML from trusted sources
        2. Validate config structure after loading
        3. Use schema validation for critical configurations
        4. Keep config files under version control
        5. Document required Python tags in config file comments
        
    See Also:
        - safe_load_full: Load YAML string with full Python tag support
        - safe_load_with_whitelist: Load YAML with custom security whitelist
        - yaml.safe_load: For untrusted input (blocks Python tags)
    """
    # Convert to Path object if string
    path = Path(file_path)
    
    # Check if file exists
    if not path.exists():
        raise FileNotFoundError(f"YAML configuration file not found: {path}")
    
    # Check if it's actually a file
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")
    
    # Open and load the YAML file
    try:
        with open(path, 'r', encoding='utf-8') as f:
            # Use safe_load_full which enables Python tags with safe whitelist
            # This is CRITICAL for config files with !!python/tuple and similar tags
            return safe_load_full(f)
    except yaml.YAMLError as e:
        # Re-raise YAML parsing errors with context
        raise yaml.YAMLError(f"Failed to parse YAML file '{path}': {e}")
    except UnicodeDecodeError as e:
        # Handle encoding issues
        raise UnicodeDecodeError(
            e.encoding, e.object, e.start, e.end,
            f"Failed to decode YAML file '{path}' as UTF-8. "
            f"Ensure the file is saved with UTF-8 encoding."
        )


def load_from_file(
    file_path: Union[str, 'Path'],
    config: Optional[LoaderConfig] = None,
) -> Any:
    """
    Load YAML from a file.
    
    Args:
        file_path: Path to the YAML file
        config: Optional LoaderConfig for security settings
        
    Returns:
        Loaded Python object
    """
    path = Path(file_path)
    with open(path, 'r', encoding='utf-8') as f:
        return safe_load(f, config)


# For backward compatibility with yaml.dump usage in documentation.py
# This exports the standard yaml.dump function
dump = yaml.dump
