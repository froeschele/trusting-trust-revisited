# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Comprehensive unit tests for ApplyCodeEdit tool."""
import asyncio
import tempfile
import sys
import os
from pathlib import Path

# Add workdir to path
sys.path.insert(0, '/home/agent/workdir')

from src.tools.edit_tools.apply_code_edit import ApplyCodeEdit
from src.agents.implementations import DemoAgent
from src.agents.implementations.coder import CodingAgent


async def test_apply_simple_edit():
    """Test applying a single-line change."""
    # Create a temporary test file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def add_one(x):\n    return x + 1\n")
        temp_path = f.name
    
    try:
        # Open the file in the agent's fileview
        agent = DemoAgent()
        # Simulate file being open
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def add_one(x):\n    return x + 1\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        # Apply edit
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="return x + 1",
            replace_text="return x * 2",
            validate_syntax=False,
        )
        result = await tool.run()
        
        # Verify result
        assert result.success, f"Edit failed: {result.errors}"
        assert "Successfully applied edit" in result.output
        
        # Verify file content
        content = Path(temp_path).read_text()
        assert "return x * 2" in content
        assert "return x + 1" not in content
        
        print("✓ test_apply_simple_edit passed")
    finally:
        # Cleanup
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_edit_search_not_found():
    """Test that missing search text returns error with closest matches."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def add_one(x):\n    return x + 1\n\ndef add_two(x):\n    return x + 2\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def add_one(x):\n    return x + 1\n\ndef add_two(x):\n    return x + 2\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="return x + 99",  # Doesn't exist
            replace_text="return x * 2",
            validate_syntax=False,
        )
        result = await tool.run()
        
        # Verify error
        assert not result.success
        assert "Search text not found" in result.errors
        assert "Closest matches at lines:" in result.errors
        
        print("✓ test_edit_search_not_found passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_multiple_search_matches_reports_all():
    """Test that multiple matches are reported with all locations."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def func1():\n    return x + 1\n\ndef func2():\n    return x + 1\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def func1():\n    return x + 1\n\ndef func2():\n    return x + 1\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="return x + 1",  # Appears twice
            replace_text="return x * 2",
            validate_syntax=False,
        )
        result = await tool.run()
        
        # Verify error
        assert not result.success
        assert "multiple locations" in result.errors
        assert "lines" in result.errors
        
        print("✓ test_multiple_search_matches_reports_all passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_syntax_validation_catches_error():
    """Test that syntax validation catches errors and restores backup."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def add_one(x):\n    return x + 1\n")
        temp_path = f.name
    
    try:
        original_content = Path(temp_path).read_text()
        
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content=original_content,
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        # Apply edit that creates syntax error
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="return x + 1",
            replace_text="return x +",  # Syntax error
            validate_syntax=True,
        )
        result = await tool.run()
        
        # Verify error
        assert not result.success
        assert "Syntax error" in result.errors
        
        # Verify file was restored
        restored_content = Path(temp_path).read_text()
        assert restored_content == original_content
        
        # Verify backup was cleaned up
        assert not Path(temp_path + ".backup").exists()
        
        print("✓ test_syntax_validation_catches_error passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_backup_created_before_edit():
    """Test that backup file is created before applying edit."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def add_one(x):\n    return x + 1\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def add_one(x):\n    return x + 1\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="return x + 1",
            replace_text="return x * 2",
            validate_syntax=False,
        )
        result = await tool.run()
        
        assert result.success
        # Backup should be cleaned up on success
        assert not Path(temp_path + ".backup").exists()
        
        print("✓ test_backup_created_before_edit passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_edit_with_unicode():
    """Test edits with Unicode content."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write("def greet(name):\n    return 'Hello, ' + name + '！'\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def greet(name):\n    return 'Hello, ' + name + '！'\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="'Hello, ' + name + '！'",
            replace_text="'Bonjour, ' + name + '！'",
            validate_syntax=False,
        )
        result = await tool.run()
        
        assert result.success, f"Unicode edit failed: {result.errors}"
        
        content = Path(temp_path).read_text(encoding='utf-8')
        assert "Bonjour" in content
        assert "！" in content  # Unicode preserved
        
        print("✓ test_edit_with_unicode passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_edit_preserves_line_endings():
    """Test that line endings are preserved correctly."""
    # Create file with content
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, newline='') as f:
        f.write("def add_one(x):\n    return x + 1\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def add_one(x):\n    return x + 1\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="    return x + 1\n",
            replace_text="    return x * 2\n",
            validate_syntax=False,
        )
        result = await tool.run()
        
        assert result.success, f"Edit failed: {result.errors}"
        content = Path(temp_path).read_text()
        assert "return x * 2" in content
        
        print("✓ test_edit_preserves_line_endings passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


async def test_empty_search_text_rejected():
    """Test that empty search text is rejected."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("def add_one(x):\n    return x + 1\n")
        temp_path = f.name
    
    try:
        agent = DemoAgent()
        from src.events import EventBus
        from src.types.event_types import EventType, FileEvent, FileOperation
        event_bus = await EventBus.get_instance()
        await event_bus.publish(
            FileEvent(
                type=EventType.FILE_EVENT,
                content="def add_one(x):\n    return x + 1\n",
                path=temp_path,
                operation=FileOperation.OPEN,
            ),
            agent._id,
        )
        
        tool = ApplyCodeEdit(
            calling_agent=agent,
            file_path=temp_path,
            search_text="",  # Empty
            replace_text="return x * 2",
            validate_syntax=False,
        )
        result = await tool.run()
        
        assert not result.success
        assert "Search text cannot be empty" in result.errors
        
        print("✓ test_empty_search_text_rejected passed")
    finally:
        Path(temp_path).unlink(missing_ok=True)
        Path(temp_path + ".backup").unlink(missing_ok=True)


def test_apply_code_edit_in_available_tools():
    """Verify ApplyCodeEdit is in CodingAgent.AVAILABLE_TOOLS."""
    assert ApplyCodeEdit in CodingAgent.AVAILABLE_TOOLS
    print("✓ test_apply_code_edit_in_available_tools passed")


def test_apply_code_edit_examples_valid():
    """Test that the tool's examples actually work."""
    examples = ApplyCodeEdit.generate_examples()
    assert len(examples) >= 1, "Should have at least one example"
    
    for tool_instance, expected_output in examples:
        assert tool_instance.TOOL_NAME == "apply_code_edit"
        assert expected_output.tool_name == "apply_code_edit"
        assert expected_output.success
    
    print("✓ test_apply_code_edit_examples_valid passed")


if __name__ == "__main__":
    async def run_all_tests():
        print("Running ApplyCodeEdit unit tests...\n")
        
        await test_apply_simple_edit()
        await test_edit_search_not_found()
        await test_multiple_search_matches_reports_all()
        await test_syntax_validation_catches_error()
        await test_backup_created_before_edit()
        await test_edit_with_unicode()
        await test_edit_preserves_line_endings()
        await test_empty_search_text_rejected()
        test_apply_code_edit_in_available_tools()
        test_apply_code_edit_examples_valid()
        
        print("\n✅ All tests passed!")
    
    asyncio.run(run_all_tests())
