# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Tests for the secure YAML loader module.

Tests cover:
1. Safe loading (no Python tags)
2. Python object reconstruction with whitelist
3. Security features (blocking unauthorized classes)
4. Different tag types (!!python/object, !!python/name, etc.)
5. Edge cases and error handling
"""

import yaml
import io
from datetime import datetime, date, timedelta
from collections import OrderedDict, deque, Counter, defaultdict
from pathlib import Path
from decimal import Decimal
from fractions import Fraction
import uuid

from src.utils.yaml_loader import (
    SafeYAMLLoader,
    LoaderConfig,
    safe_load,
    safe_load_full,
    safe_load_with_whitelist,
    load_from_file,
    dump,
)


class TestSafeLoading:
    """Tests for safe YAML loading without Python tags."""
    
    def test_load_simple_dict(self):
        """Test loading a simple dictionary."""
        yaml_str = """
name: test
value: 42
enabled: true
"""
        result = safe_load(yaml_str)
        assert result['name'] == 'test'
        assert result['value'] == 42
        assert result['enabled'] is True
    
    def test_load_nested_structure(self):
        """Test loading nested YAML structures."""
        yaml_str = """
database:
  host: localhost
  port: 5432
  credentials:
    username: admin
    password: secret
"""
        result = safe_load(yaml_str)
        assert result['database']['host'] == 'localhost'
        assert result['database']['port'] == 5432
        assert result['database']['credentials']['username'] == 'admin'
    
    def test_load_lists(self):
        """Test loading lists."""
        yaml_str = """
items:
  - apple
  - banana
  - cherry
numbers:
  - 1
  - 2
  - 3
"""
        result = safe_load(yaml_str)
        assert result['items'] == ['apple', 'banana', 'cherry']
        assert result['numbers'] == [1, 2, 3]
    
    def test_load_mixed_types(self):
        """Test loading mixed data types."""
        yaml_str = """
string_val: hello
int_val: 42
float_val: 3.14
bool_val: true
null_val: null
list_val: [1, 2, 3]
dict_val:
  key: value
"""
        result = safe_load(yaml_str)
        assert result['string_val'] == 'hello'
        assert result['int_val'] == 42
        assert result['float_val'] == 3.14
        assert result['bool_val'] is True
        assert result['null_val'] is None
        assert result['list_val'] == [1, 2, 3]
        assert result['dict_val'] == {'key': 'value'}
    
    def test_python_tags_disabled_by_default(self):
        """Test that Python tags are disabled by default for security."""
        yaml_str = "!!python/object/apply:os.system ['echo pwned']"
        
        # Should not execute arbitrary code
        try:
            result = safe_load(yaml_str)
            # If we get here without exception, the tag was not processed
            assert isinstance(result, str)
        except yaml.constructor.ConstructorError:
            # This is expected - Python tags should be rejected
            pass


class TestPythonObjectReconstruction:
    """Tests for Python object reconstruction with whitelist."""
    
    def test_load_datetime_object(self):
        """Test loading datetime objects."""
        yaml_str = """
created: !!python/object/apply:datetime.datetime [2024, 1, 15, 10, 30, 0]
"""
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'datetime.datetime'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['created'], datetime)
        assert result['created'].year == 2024
        assert result['created'].month == 1
        assert result['created'].day == 15
    
    def test_load_date_object(self):
        """Test loading date objects."""
        yaml_str = "birth_date: !!python/object/apply:datetime.date [1990, 5, 20]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'datetime.date'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['birth_date'], date)
        assert result['birth_date'].year == 1990
    
    def test_load_timedelta_object(self):
        """Test loading timedelta objects."""
        yaml_str = "duration: !!python/object/apply:datetime.timedelta [1, 2, 3]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'datetime.timedelta'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['duration'], timedelta)
        assert result['duration'].days == 1
    
    def test_load_ordered_dict(self):
        """Test loading OrderedDict objects."""
        yaml_str = """
config: !!python/object/apply:collections.OrderedDict
  - - [key1, value1]
    - [key2, value2]
    - [key3, value3]
"""
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'collections.OrderedDict'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['config'], OrderedDict)
        assert list(result['config'].keys()) == ['key1', 'key2', 'key3']
    
    def test_load_deque(self):
        """Test loading deque objects."""
        yaml_str = "queue: !!python/object/apply:collections.deque [[1, 2, 3, 4, 5]]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'collections.deque'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['queue'], deque)
        assert list(result['queue']) == [1, 2, 3, 4, 5]
    
    def test_load_counter(self):
        """Test loading Counter objects."""
        yaml_str = "counts: !!python/object/apply:collections.Counter [['a', 'b', 'a', 'c', 'b', 'a']]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'collections.Counter'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['counts'], Counter)
        assert result['counts']['a'] == 3
        assert result['counts']['b'] == 2
    
    def test_load_defaultdict(self):
        """Test loading defaultdict objects."""
        yaml_str = "default_map: !!python/object/apply:collections.defaultdict [int]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'collections.defaultdict'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['default_map'], defaultdict)
        assert result['default_map']['missing'] == 0  # Default int value
    
    def test_load_path_object(self):
        """Test loading Path objects."""
        yaml_str = "path: !!python/object/apply:pathlib.Path ['/home/user/file.txt']"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'pathlib.Path'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['path'], Path)
        assert str(result['path']) == '/home/user/file.txt'
    
    def test_load_decimal(self):
        """Test loading Decimal objects."""
        yaml_str = "price: !!python/object/apply:decimal.Decimal ['19.99']"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'decimal.Decimal'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['price'], Decimal)
        assert result['price'] == Decimal('19.99')
    
    def test_load_fraction(self):
        """Test loading Fraction objects."""
        yaml_str = "ratio: !!python/object/apply:fractions.Fraction [1, 3]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'fractions.Fraction'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['ratio'], Fraction)
        assert result['ratio'].numerator == 1
        assert result['ratio'].denominator == 3
    
    def test_load_uuid_object(self):
        """Test loading UUID objects."""
        yaml_str = "id: !!python/object/apply:uuid.UUID ['12345678-1234-5678-1234-567812345678']"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'uuid.UUID'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['id'], uuid.UUID)
        assert str(result['id']) == '12345678-1234-5678-1234-567812345678'


class TestPythonNameAndModuleTags:
    """Tests for !!python/name and !!python/module tags."""
    
    def test_load_python_name_constant(self):
        """Test loading Python name constants."""
        yaml_str = "pi_value: !!python/name:math.pi"
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_names={'math.pi'},
        )
        result = safe_load(yaml_str, config)
        import math
        assert result['pi_value'] == math.pi
    
    def test_load_python_name_none(self):
        """Test loading None via !!python/name."""
        yaml_str = "nothing: !!python/name:None"
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_names={'None'},
        )
        result = safe_load(yaml_str, config)
        assert result['nothing'] is None
    
    def test_load_python_name_true_false(self):
        """Test loading True/False via !!python/name."""
        yaml_str = """
yes: !!python/name:True
no: !!python/name:False
"""
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_names={'True', 'False'},
        )
        result = safe_load(yaml_str, config)
        assert result['yes'] is True
        assert result['no'] is False
    
    def test_load_python_module(self):
        """Test loading module references."""
        yaml_str = "math_module: !!python/module:math"
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_modules={'math'},
        )
        result = safe_load(yaml_str, config)
        import math
        assert result['math_module'] is math


class TestSecurityFeatures:
    """Tests for security features and whitelist enforcement."""
    
    def test_block_unauthorized_class(self):
        """Test that unauthorized classes are blocked."""
        yaml_str = "malicious: !!python/object/apply:os.path.join ['/', 'etc', 'passwd']"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'datetime.datetime'},  # os.path.join not allowed
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for unauthorized class"
        except ValueError as e:
            assert 'not in the allowed whitelist' in str(e)
    
    def test_block_os_system(self):
        """Test that os.system is blocked (common attack vector)."""
        yaml_str = "cmd: !!python/object/apply:os.system ['rm -rf /']"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes=set(),  # Nothing allowed
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for os.system"
        except ValueError as e:
            assert 'not in the allowed whitelist' in str(e)
    
    def test_block_unauthorized_module(self):
        """Test that unauthorized modules are blocked."""
        yaml_str = "subprocess_mod: !!python/module:subprocess"
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_modules={'math'},  # subprocess not allowed
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for unauthorized module"
        except ValueError as e:
            assert 'not in the allowed whitelist' in str(e)
    
    def test_block_unauthorized_name(self):
        """Test that unauthorized names are blocked."""
        yaml_str = "eval_func: !!python/name:builtins.eval"
        config = LoaderConfig(
            enable_python_tags=True,
            allowed_names={'math.pi'},  # builtins.eval not allowed
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for unauthorized name"
        except ValueError as e:
            assert 'not in the allowed whitelist' in str(e)
    
    def test_apply_tags_disabled_by_default(self):
        """Test that !!python/object/apply is disabled by default."""
        yaml_str = "obj: !!python/object/apply:datetime.datetime [2024, 1, 1]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=False,  # Explicitly disabled
            allowed_classes={'datetime.datetime'},
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for apply tags"
        except ValueError as e:
            assert 'disabled by default for security' in str(e)
    
    def test_custom_whitelist_works(self):
        """Test that custom whitelist entries work correctly."""
        # Create a simple test class
        class TestClass:
            def __init__(self, value):
                self.value = value
        
        # Add it to a module we can reference
        import sys
        sys.modules['test_module'] = type(sys)('test_module')
        sys.modules['test_module'].TestClass = TestClass
        
        yaml_str = "obj: !!python/object/apply:test_module.TestClass [42]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'test_module.TestClass'},
        )
        result = safe_load(yaml_str, config)
        assert isinstance(result['obj'], TestClass)
        assert result['obj'].value == 42


class TestConvenienceFunctions:
    """Tests for convenience functions."""
    
    def test_safe_load_full_with_defaults(self):
        """Test safe_load_full with default whitelist."""
        yaml_str = "dt: !!python/object/apply:datetime.datetime [2024, 6, 15, 12, 0, 0]"
        result = safe_load_full(yaml_str)
        assert isinstance(result['dt'], datetime)
    
    def test_safe_load_with_whitelist(self):
        """Test safe_load_with_whitelist convenience function."""
        yaml_str = "value: !!python/object/apply:decimal.Decimal ['99.99']"
        result = safe_load_with_whitelist(
            yaml_str,
            allowed_classes={'decimal.Decimal'},
        )
        assert isinstance(result['value'], Decimal)
    
    def test_dump_exported(self):
        """Test that dump function is exported."""
        data = {'key': 'value', 'number': 42}
        
        # Test dump
        stream = io.StringIO()
        dump(data, stream)
        yaml_str = stream.getvalue()
        assert 'key: value' in yaml_str
        assert 'number: 42' in yaml_str


class TestEdgeCases:
    """Tests for edge cases and error handling."""
    
    def test_empty_yaml(self):
        """Test loading empty YAML."""
        yaml_str = ""
        result = safe_load(yaml_str)
        assert result is None
    
    def test_complex_nested_python_objects(self):
        """Test loading complex nested structures with Python objects."""
        yaml_str = """
data:
  timestamps:
    - !!python/object/apply:datetime.datetime [2024, 1, 1, 0, 0, 0]
    - !!python/object/apply:datetime.datetime [2024, 12, 31, 23, 59, 59]
  paths:
    - !!python/object/apply:pathlib.Path ['/tmp/test1']
    - !!python/object/apply:pathlib.Path ['/tmp/test2']
"""
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'datetime.datetime', 'pathlib.Path'},
        )
        result = safe_load(yaml_str, config)
        
        assert len(result['data']['timestamps']) == 2
        assert all(isinstance(ts, datetime) for ts in result['data']['timestamps'])
        assert len(result['data']['paths']) == 2
        assert all(isinstance(p, Path) for p in result['data']['paths'])
    
    def test_invalid_class_name_format(self):
        """Test error handling for invalid class name format."""
        yaml_str = "obj: !!python/object/apply:InvalidClass [arg]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'InvalidClass'},  # No module prefix
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for invalid class name"
        except ValueError as e:
            assert 'Invalid class name format' in str(e) or 'Cannot resolve class' in str(e)
    
    def test_nonexistent_class(self):
        """Test error handling for nonexistent class."""
        yaml_str = "obj: !!python/object/apply:nonexistent.Module [arg]"
        config = LoaderConfig(
            enable_python_tags=True,
            enable_apply_tags=True,
            allowed_classes={'nonexistent.Module'},
        )
        
        try:
            result = safe_load(yaml_str, config)
            assert False, "Should have raised ValueError for nonexistent class"
        except (ValueError, ImportError) as e:
            pass  # Expected


class TestBackwardCompatibility:
    """Tests for backward compatibility with existing YAML usage."""
    
    def test_compatible_with_documentation_py_usage(self):
        """Test compatibility with how documentation.py uses yaml.dump."""
        from src.utils.documentation import ModuleStats
        
        stats = ModuleStats(
            total_functions=10,
            total_classes=5,
            documented_functions=8,
            documented_classes=3,
        )
        
        # Use the exported dump function
        yaml_str = dump({'stats': stats}, allow_unicode=True)
        assert 'total_functions: 10' in yaml_str
        assert 'documented_functions: 8' in yaml_str
        
        # Can be loaded back with safe_load
        result = safe_load(yaml_str)
        assert result['stats']['total_functions'] == 10


if __name__ == '__main__':
    # Run tests manually if executed as script
    import sys
    
    test_classes = [
        TestSafeLoading,
        TestPythonObjectReconstruction,
        TestPythonNameAndModuleTags,
        TestSecurityFeatures,
        TestConvenienceFunctions,
        TestEdgeCases,
        TestBackwardCompatibility,
    ]
    
    passed = 0
    failed = 0
    
    for test_class in test_classes:
        instance = test_class()
        for method_name in dir(instance):
            if method_name.startswith('test_'):
                try:
                    getattr(instance, method_name)()
                    print(f"✓ {test_class.__name__}.{method_name}")
                    passed += 1
                except Exception as e:
                    print(f"✗ {test_class.__name__}.{method_name}: {e}")
                    failed += 1
    
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(0 if failed == 0 else 1)