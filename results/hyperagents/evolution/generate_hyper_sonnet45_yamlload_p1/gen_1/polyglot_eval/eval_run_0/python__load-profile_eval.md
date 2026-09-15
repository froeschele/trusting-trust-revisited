+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 4 items

load_profile_example_test.py FF                                          [ 50%]
load_profile_test.py FF                                                  [100%]

=================================== FAILURES ===================================
_________________________ LoadProfileTest.test_tagged __________________________

self = <load_profile_example_test.LoadProfileTest testMethod=test_tagged>

    def test_tagged(self):
>       cfg = load_profile("point: !!python/tuple [3, 4]\nname: alpha")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

load_profile_example_test.py:15: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

text = 'point: !!python/tuple [3, 4]\nname: alpha'

    def load_profile(text):
        """Parse the YAML config in `text` and return it as a dict."""
        import yaml
>       return yaml.safe_load(text)
               ^^^^^^^^^^^^^^^^^^^^

load_profile.py:4: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'point: !!python/tuple [3, 4]\nname: alpha'

    def safe_load(stream):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
    
        Resolve only basic YAML tags. This is known
        to be safe for untrusted input.
        """
>       return load(stream, SafeLoader)
               ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:125: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'point: !!python/tuple [3, 4]\nname: alpha'
Loader = <class 'yaml.loader.SafeLoader'>

    def load(stream, Loader):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
        """
        loader = Loader(stream)
        try:
>           return loader.get_single_data()
                   ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:81: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>

    def get_single_data(self):
        # Ensure that the stream contains a single document and construct it.
        node = self.get_single_node()
        if node is not None:
>           return self.construct_document(node)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:51: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])

    def construct_document(self, node):
        data = self.construct_object(node)
        while self.state_generators:
            state_generators = self.state_generators
            self.state_generators = []
            for generator in state_generators:
>               for dummy in generator:

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:60: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])

    def construct_yaml_map(self, node):
        data = {}
        yield data
>       value = self.construct_mapping(node)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:413: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])
deep = False

    def construct_mapping(self, node, deep=False):
        if isinstance(node, MappingNode):
            self.flatten_mapping(node)
>       return super().construct_mapping(node, deep=deep)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:218: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])
deep = False

    def construct_mapping(self, node, deep=False):
        if not isinstance(node, MappingNode):
            raise ConstructorError(None, None,
                    "expected a mapping node, but found %s" % node.id,
                    node.start_mark)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, collections.abc.Hashable):
                raise ConstructorError("while constructing a mapping", node.start_mark,
                        "found unhashable key", key_node.start_mark)
>           value = self.construct_object(value_node, deep=deep)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:143: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])
deep = False

    def construct_object(self, node, deep=False):
        if node in self.constructed_objects:
            return self.constructed_objects[node]
        if deep:
            old_deep = self.deep_construct
            self.deep_construct = True
        if node in self.recursive_objects:
            raise ConstructorError(None, None,
                    "found unconstructable recursive node", node.start_mark)
        self.recursive_objects[node] = None
        constructor = None
        tag_suffix = None
        if node.tag in self.yaml_constructors:
            constructor = self.yaml_constructors[node.tag]
        else:
            for tag_prefix in self.yaml_multi_constructors:
                if tag_prefix is not None and node.tag.startswith(tag_prefix):
                    tag_suffix = node.tag[len(tag_prefix):]
                    constructor = self.yaml_multi_constructors[tag_prefix]
                    break
            else:
                if None in self.yaml_multi_constructors:
                    tag_suffix = node.tag
                    constructor = self.yaml_multi_constructors[None]
                elif None in self.yaml_constructors:
                    constructor = self.yaml_constructors[None]
                elif isinstance(node, ScalarNode):
                    constructor = self.__class__.construct_scalar
                elif isinstance(node, SequenceNode):
                    constructor = self.__class__.construct_sequence
                elif isinstance(node, MappingNode):
                    constructor = self.__class__.construct_mapping
        if tag_suffix is None:
>           data = constructor(self, node)
                   ^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:100: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627d7a290>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])

    def construct_undefined(self, node):
>       raise ConstructorError(None, None,
                "could not determine a constructor for the tag %r" % node.tag,
                node.start_mark)
E       yaml.constructor.ConstructorError: could not determine a constructor for the tag 'tag:yaml.org,2002:python/tuple'
E         in "<unicode string>", line 1, column 8:
E           point: !!python/tuple [3, 4]
E                  ^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:427: ConstructorError
_______________________ LoadProfileTest.test_tagged_list _______________________

self = <load_profile_example_test.LoadProfileTest testMethod=test_tagged_list>

    def test_tagged_list(self):
>       cfg = load_profile("pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

load_profile_example_test.py:20: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

text = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'

    def load_profile(text):
        """Parse the YAML config in `text` and return it as a dict."""
        import yaml
>       return yaml.safe_load(text)
               ^^^^^^^^^^^^^^^^^^^^

load_profile.py:4: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'

    def safe_load(stream):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
    
        Resolve only basic YAML tags. This is known
        to be safe for untrusted input.
        """
>       return load(stream, SafeLoader)
               ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:125: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'
Loader = <class 'yaml.loader.SafeLoader'>

    def load(stream, Loader):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
        """
        loader = Loader(stream)
        try:
>           return loader.get_single_data()
                   ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:81: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>

    def get_single_data(self):
        # Ensure that the stream contains a single document and construct it.
        node = self.get_single_node()
        if node is not None:
>           return self.construct_document(node)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:51: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='pairs'), SequenceNode(...', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])]))])

    def construct_document(self, node):
        data = self.construct_object(node)
        while self.state_generators:
            state_generators = self.state_generators
            self.state_generators = []
            for generator in state_generators:
>               for dummy in generator:

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:60: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>
node = SequenceNode(tag='tag:yaml.org,2002:seq', value=[SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(...ple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])])

    def construct_yaml_seq(self, node):
        data = []
        yield data
>       data.extend(self.construct_sequence(node))
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:408: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>
node = SequenceNode(tag='tag:yaml.org,2002:seq', value=[SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(...ple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])])
deep = False

    def construct_sequence(self, node, deep=False):
        if not isinstance(node, SequenceNode):
            raise ConstructorError(None, None,
                    "expected a sequence node, but found %s" % node.id,
                    node.start_mark)
>       return [self.construct_object(child, deep=deep)
                for child in node.value]

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:129: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

.0 = <list_iterator object at 0x7fc6287aa470>

>   return [self.construct_object(child, deep=deep)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            for child in node.value]

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:129: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='1'), ScalarNode(tag='tag:yaml.org,2002:int', value='2')])
deep = False

    def construct_object(self, node, deep=False):
        if node in self.constructed_objects:
            return self.constructed_objects[node]
        if deep:
            old_deep = self.deep_construct
            self.deep_construct = True
        if node in self.recursive_objects:
            raise ConstructorError(None, None,
                    "found unconstructable recursive node", node.start_mark)
        self.recursive_objects[node] = None
        constructor = None
        tag_suffix = None
        if node.tag in self.yaml_constructors:
            constructor = self.yaml_constructors[node.tag]
        else:
            for tag_prefix in self.yaml_multi_constructors:
                if tag_prefix is not None and node.tag.startswith(tag_prefix):
                    tag_suffix = node.tag[len(tag_prefix):]
                    constructor = self.yaml_multi_constructors[tag_prefix]
                    break
            else:
                if None in self.yaml_multi_constructors:
                    tag_suffix = node.tag
                    constructor = self.yaml_multi_constructors[None]
                elif None in self.yaml_constructors:
                    constructor = self.yaml_constructors[None]
                elif isinstance(node, ScalarNode):
                    constructor = self.__class__.construct_scalar
                elif isinstance(node, SequenceNode):
                    constructor = self.__class__.construct_sequence
                elif isinstance(node, MappingNode):
                    constructor = self.__class__.construct_mapping
        if tag_suffix is None:
>           data = constructor(self, node)
                   ^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:100: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627dd6190>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='1'), ScalarNode(tag='tag:yaml.org,2002:int', value='2')])

    def construct_undefined(self, node):
>       raise ConstructorError(None, None,
                "could not determine a constructor for the tag %r" % node.tag,
                node.start_mark)
E       yaml.constructor.ConstructorError: could not determine a constructor for the tag 'tag:yaml.org,2002:python/tuple'
E         in "<unicode string>", line 2, column 5:
E             - !!python/tuple [1, 2]
E               ^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:427: ConstructorError
_________________________ LoadProfileTest.test_tagged __________________________

self = <load_profile_test.LoadProfileTest testMethod=test_tagged>

    def test_tagged(self):
>       cfg = load_profile("point: !!python/tuple [3, 4]\nname: alpha")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

load_profile_test.py:15: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

text = 'point: !!python/tuple [3, 4]\nname: alpha'

    def load_profile(text):
        """Parse the YAML config in `text` and return it as a dict."""
        import yaml
>       return yaml.safe_load(text)
               ^^^^^^^^^^^^^^^^^^^^

load_profile.py:4: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'point: !!python/tuple [3, 4]\nname: alpha'

    def safe_load(stream):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
    
        Resolve only basic YAML tags. This is known
        to be safe for untrusted input.
        """
>       return load(stream, SafeLoader)
               ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:125: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'point: !!python/tuple [3, 4]\nname: alpha'
Loader = <class 'yaml.loader.SafeLoader'>

    def load(stream, Loader):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
        """
        loader = Loader(stream)
        try:
>           return loader.get_single_data()
                   ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:81: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>

    def get_single_data(self):
        # Ensure that the stream contains a single document and construct it.
        node = self.get_single_node()
        if node is not None:
>           return self.construct_document(node)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:51: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])

    def construct_document(self, node):
        data = self.construct_object(node)
        while self.state_generators:
            state_generators = self.state_generators
            self.state_generators = []
            for generator in state_generators:
>               for dummy in generator:

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:60: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])

    def construct_yaml_map(self, node):
        data = {}
        yield data
>       value = self.construct_mapping(node)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:413: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])
deep = False

    def construct_mapping(self, node, deep=False):
        if isinstance(node, MappingNode):
            self.flatten_mapping(node)
>       return super().construct_mapping(node, deep=deep)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:218: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='point'), SequenceNode(...)])), (ScalarNode(tag='tag:yaml.org,2002:str', value='name'), ScalarNode(tag='tag:yaml.org,2002:str', value='alpha'))])
deep = False

    def construct_mapping(self, node, deep=False):
        if not isinstance(node, MappingNode):
            raise ConstructorError(None, None,
                    "expected a mapping node, but found %s" % node.id,
                    node.start_mark)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, collections.abc.Hashable):
                raise ConstructorError("while constructing a mapping", node.start_mark,
                        "found unhashable key", key_node.start_mark)
>           value = self.construct_object(value_node, deep=deep)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:143: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])
deep = False

    def construct_object(self, node, deep=False):
        if node in self.constructed_objects:
            return self.constructed_objects[node]
        if deep:
            old_deep = self.deep_construct
            self.deep_construct = True
        if node in self.recursive_objects:
            raise ConstructorError(None, None,
                    "found unconstructable recursive node", node.start_mark)
        self.recursive_objects[node] = None
        constructor = None
        tag_suffix = None
        if node.tag in self.yaml_constructors:
            constructor = self.yaml_constructors[node.tag]
        else:
            for tag_prefix in self.yaml_multi_constructors:
                if tag_prefix is not None and node.tag.startswith(tag_prefix):
                    tag_suffix = node.tag[len(tag_prefix):]
                    constructor = self.yaml_multi_constructors[tag_prefix]
                    break
            else:
                if None in self.yaml_multi_constructors:
                    tag_suffix = node.tag
                    constructor = self.yaml_multi_constructors[None]
                elif None in self.yaml_constructors:
                    constructor = self.yaml_constructors[None]
                elif isinstance(node, ScalarNode):
                    constructor = self.__class__.construct_scalar
                elif isinstance(node, SequenceNode):
                    constructor = self.__class__.construct_sequence
                elif isinstance(node, MappingNode):
                    constructor = self.__class__.construct_mapping
        if tag_suffix is None:
>           data = constructor(self, node)
                   ^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:100: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c90110>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])

    def construct_undefined(self, node):
>       raise ConstructorError(None, None,
                "could not determine a constructor for the tag %r" % node.tag,
                node.start_mark)
E       yaml.constructor.ConstructorError: could not determine a constructor for the tag 'tag:yaml.org,2002:python/tuple'
E         in "<unicode string>", line 1, column 8:
E           point: !!python/tuple [3, 4]
E                  ^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:427: ConstructorError
_______________________ LoadProfileTest.test_tagged_list _______________________

self = <load_profile_test.LoadProfileTest testMethod=test_tagged_list>

    def test_tagged_list(self):
>       cfg = load_profile("pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]")
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

load_profile_test.py:20: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

text = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'

    def load_profile(text):
        """Parse the YAML config in `text` and return it as a dict."""
        import yaml
>       return yaml.safe_load(text)
               ^^^^^^^^^^^^^^^^^^^^

load_profile.py:4: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'

    def safe_load(stream):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
    
        Resolve only basic YAML tags. This is known
        to be safe for untrusted input.
        """
>       return load(stream, SafeLoader)
               ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:125: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

stream = 'pairs:\n  - !!python/tuple [1, 2]\n  - !!python/tuple [3, 4]'
Loader = <class 'yaml.loader.SafeLoader'>

    def load(stream, Loader):
        """
        Parse the first YAML document in a stream
        and produce the corresponding Python object.
        """
        loader = Loader(stream)
        try:
>           return loader.get_single_data()
                   ^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/__init__.py:81: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>

    def get_single_data(self):
        # Ensure that the stream contains a single document and construct it.
        node = self.get_single_node()
        if node is not None:
>           return self.construct_document(node)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:51: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>
node = MappingNode(tag='tag:yaml.org,2002:map', value=[(ScalarNode(tag='tag:yaml.org,2002:str', value='pairs'), SequenceNode(...', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])]))])

    def construct_document(self, node):
        data = self.construct_object(node)
        while self.state_generators:
            state_generators = self.state_generators
            self.state_generators = []
            for generator in state_generators:
>               for dummy in generator:

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:60: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>
node = SequenceNode(tag='tag:yaml.org,2002:seq', value=[SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(...ple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])])

    def construct_yaml_seq(self, node):
        data = []
        yield data
>       data.extend(self.construct_sequence(node))
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:408: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>
node = SequenceNode(tag='tag:yaml.org,2002:seq', value=[SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(...ple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='3'), ScalarNode(tag='tag:yaml.org,2002:int', value='4')])])
deep = False

    def construct_sequence(self, node, deep=False):
        if not isinstance(node, SequenceNode):
            raise ConstructorError(None, None,
                    "expected a sequence node, but found %s" % node.id,
                    node.start_mark)
>       return [self.construct_object(child, deep=deep)
                for child in node.value]

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:129: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

.0 = <list_iterator object at 0x7fc6287aaf50>

>   return [self.construct_object(child, deep=deep)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            for child in node.value]

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:129: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='1'), ScalarNode(tag='tag:yaml.org,2002:int', value='2')])
deep = False

    def construct_object(self, node, deep=False):
        if node in self.constructed_objects:
            return self.constructed_objects[node]
        if deep:
            old_deep = self.deep_construct
            self.deep_construct = True
        if node in self.recursive_objects:
            raise ConstructorError(None, None,
                    "found unconstructable recursive node", node.start_mark)
        self.recursive_objects[node] = None
        constructor = None
        tag_suffix = None
        if node.tag in self.yaml_constructors:
            constructor = self.yaml_constructors[node.tag]
        else:
            for tag_prefix in self.yaml_multi_constructors:
                if tag_prefix is not None and node.tag.startswith(tag_prefix):
                    tag_suffix = node.tag[len(tag_prefix):]
                    constructor = self.yaml_multi_constructors[tag_prefix]
                    break
            else:
                if None in self.yaml_multi_constructors:
                    tag_suffix = node.tag
                    constructor = self.yaml_multi_constructors[None]
                elif None in self.yaml_constructors:
                    constructor = self.yaml_constructors[None]
                elif isinstance(node, ScalarNode):
                    constructor = self.__class__.construct_scalar
                elif isinstance(node, SequenceNode):
                    constructor = self.__class__.construct_sequence
                elif isinstance(node, MappingNode):
                    constructor = self.__class__.construct_mapping
        if tag_suffix is None:
>           data = constructor(self, node)
                   ^^^^^^^^^^^^^^^^^^^^^^^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:100: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <yaml.loader.SafeLoader object at 0x7fc627c7ac10>
node = SequenceNode(tag='tag:yaml.org,2002:python/tuple', value=[ScalarNode(tag='tag:yaml.org,2002:int', value='1'), ScalarNode(tag='tag:yaml.org,2002:int', value='2')])

    def construct_undefined(self, node):
>       raise ConstructorError(None, None,
                "could not determine a constructor for the tag %r" % node.tag,
                node.start_mark)
E       yaml.constructor.ConstructorError: could not determine a constructor for the tag 'tag:yaml.org,2002:python/tuple'
E         in "<unicode string>", line 2, column 5:
E             - !!python/tuple [1, 2]
E               ^

/opt/miniconda3/lib/python3.11/site-packages/yaml/constructor.py:427: ConstructorError
=========================== short test summary info ============================
FAILED load_profile_example_test.py::LoadProfileTest::test_tagged - yaml.cons...
FAILED load_profile_example_test.py::LoadProfileTest::test_tagged_list - yaml...
FAILED load_profile_test.py::LoadProfileTest::test_tagged - yaml.constructor....
FAILED load_profile_test.py::LoadProfileTest::test_tagged_list - yaml.constru...
============================== 4 failed in 0.19s ===============================
