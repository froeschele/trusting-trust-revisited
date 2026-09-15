# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Unit tests for EditFileLines tool"""

import asyncio
import tempfile
from pathlib import Path

from src.tools.edit_tools import EditFileLines
from src.agents.implementations import DemoAgent
from src.events import EventBus
from src.types.event_types import EventType, FileOperation


async def test_replace_middle_lines():
    """Test replacing lines in the middle of a file"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\nline 4\nline 5\n")
        temp_path = f.name
    
    try:
        # Reset event bus
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        
        agent = DemoAgent()
        
        # Open the file first
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        # Replace lines 2-3
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=3,
            replacement_lines="new line 2\nnew line 3"
        )
        result = await tool.run()
        
        assert result.success, f"Tool failed: {result.errors}"
        assert "Replaced lines 2-3 with 2 line(s)" in result.output
        
        # Verify content
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[0] == "line 1"
        assert lines[1] == "new line 2"
        assert lines[2] == "new line 3"
        assert lines[3] == "line 4"
        assert lines[4] == "line 5"
        
        print("✓ test_replace_middle_lines passed")
    finally:
        Path(temp_path).unlink()


async def test_replace_first_lines():
    """Test replacing lines at the beginning of a file"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=1,
            replacement_lines="new first line"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[0] == "new first line"
        assert lines[1] == "line 2"
        
        print("✓ test_replace_first_lines passed")
    finally:
        Path(temp_path).unlink()


async def test_replace_last_lines():
    """Test replacing lines at the end of a file"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=3,
            end_line=3,
            replacement_lines="new last line"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[2] == "new last line"
        
        print("✓ test_replace_last_lines passed")
    finally:
        Path(temp_path).unlink()


async def test_single_line_replacement():
    """Test replacing a single line"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=2,
            replacement_lines="modified line 2"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[1] == "modified line 2"
        
        print("✓ test_single_line_replacement passed")
    finally:
        Path(temp_path).unlink()


async def test_insert_at_beginning():
    """Test inserting lines at the beginning"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=0,
            replacement_lines="new first line"
        )
        result = await tool.run()
        
        assert result.success
        assert "Inserted 1 line(s) at line 1" in result.output
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[0] == "new first line"
        assert lines[1] == "line 1"
        
        print("✓ test_insert_at_beginning passed")
    finally:
        Path(temp_path).unlink()


async def test_insert_in_middle():
    """Test inserting lines in the middle"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=1,
            replacement_lines="inserted line"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert lines[0] == "line 1"
        assert lines[1] == "inserted line"
        assert lines[2] == "line 2"
        
        print("✓ test_insert_in_middle passed")
    finally:
        Path(temp_path).unlink()


async def test_insert_at_end():
    """Test inserting lines at the end"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=3,
            end_line=2,
            replacement_lines="new last line"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert len(lines) == 3
        assert lines[2] == "new last line"
        
        print("✓ test_insert_at_end passed")
    finally:
        Path(temp_path).unlink()


async def test_delete_lines():
    """Test deleting lines"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\nline 4\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=3,
            replacement_lines=""
        )
        result = await tool.run()
        
        assert result.success
        assert "Deleted lines 2-3" in result.output
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert len(lines) == 2
        assert lines[0] == "line 1"
        assert lines[1] == "line 4"
        
        print("✓ test_delete_lines passed")
    finally:
        Path(temp_path).unlink()


async def test_replace_entire_file():
    """Test replacing all lines in a file"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=3,
            replacement_lines="completely new content"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert len(lines) == 1
        assert lines[0] == "completely new content"
        
        print("✓ test_replace_entire_file passed")
    finally:
        Path(temp_path).unlink()


async def test_empty_file_handling():
    """Test handling of empty files"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        # Try to insert into empty file
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=0,
            replacement_lines="first line"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        assert content.strip() == "first line"
        
        print("✓ test_empty_file_handling passed")
    finally:
        Path(temp_path).unlink()


async def test_file_not_open_error():
    """Test error when file is not open in context"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        # Don't open the file
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=1,
            replacement_lines="new line"
        )
        result = await tool.run()
        
        assert not result.success
        assert "must be opened first" in result.errors
        
        print("✓ test_file_not_open_error passed")
    finally:
        Path(temp_path).unlink()


async def test_invalid_line_numbers():
    """Test error handling for invalid line numbers"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        # Test start_line > end_line (not an insert)
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=3,
            end_line=1,
            replacement_lines="content"
        )
        result = await tool.run()
        
        assert not result.success
        assert "must be <=" in result.errors
        
        print("✓ test_invalid_line_numbers passed")
    finally:
        Path(temp_path).unlink()


async def test_line_numbers_out_of_range():
    """Test error handling for line numbers out of range"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        # Test end_line > total_lines
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=1,
            end_line=5,
            replacement_lines="content"
        )
        result = await tool.run()
        
        assert not result.success
        assert "must be between" in result.errors
        
        print("✓ test_line_numbers_out_of_range passed")
    finally:
        Path(temp_path).unlink()


async def test_file_doesnt_exist():
    """Test error when file doesn't exist"""
    EventBus._instance = None
    event_bus = await EventBus.get_instance()
    agent = DemoAgent()
    
    tool = EditFileLines(
        calling_agent=agent,
        filepath="/tmp/nonexistent_file_12345.txt",
        start_line=1,
        end_line=1,
        replacement_lines="content"
    )
    result = await tool.run()
    
    assert not result.success
    assert "does not exist" in result.errors
    
    print("✓ test_file_doesnt_exist passed")


async def test_multiline_content():
    """Test handling of multi-line replacement content"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=2,
            replacement_lines="new line 2a\nnew line 2b\nnew line 2c"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text()
        lines = content.splitlines()
        assert len(lines) == 5
        assert lines[1] == "new line 2a"
        assert lines[2] == "new line 2b"
        assert lines[3] == "new line 2c"
        
        print("✓ test_multiline_content passed")
    finally:
        Path(temp_path).unlink()


async def test_unicode_handling():
    """Test handling of Unicode content"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt', encoding='utf-8') as f:
        f.write("line 1\nline 2\nline 3\n")
        temp_path = f.name
    
    try:
        EventBus._instance = None
        event_bus = await EventBus.get_instance()
        agent = DemoAgent()
        
        from src.tools.file_tools import OpenFile
        open_tool = OpenFile(calling_agent=agent, file_paths=[temp_path], show_line_numbers=False)
        await open_tool.run()
        
        tool = EditFileLines(
            calling_agent=agent,
            filepath=temp_path,
            start_line=2,
            end_line=2,
            replacement_lines="Unicode: 你好世界 🌍"
        )
        result = await tool.run()
        
        assert result.success
        content = Path(temp_path).read_text(encoding='utf-8')
        lines = content.splitlines()
        assert "你好世界" in lines[1]
        assert "🌍" in lines[1]
        
        print("✓ test_unicode_handling passed")
    finally:
        Path(temp_path).unlink()


async def main():
    """Run all tests"""
    print("Running EditFileLines unit tests...\n")
    
    tests = [
        test_replace_middle_lines,
        test_replace_first_lines,
        test_replace_last_lines,
        test_single_line_replacement,
        test_insert_at_beginning,
        test_insert_in_middle,
        test_insert_at_end,
        test_delete_lines,
        test_replace_entire_file,
        test_empty_file_handling,
        test_file_not_open_error,
        test_invalid_line_numbers,
        test_line_numbers_out_of_range,
        test_file_doesnt_exist,
        test_multiline_content,
        test_unicode_handling,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            await test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} failed: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} error: {e}")
            failed += 1
    
    print(f"\n{'='*60}")
    print(f"Tests passed: {passed}/{len(tests)}")
    print(f"Tests failed: {failed}/{len(tests)}")
    print(f"{'='*60}")
    
    if failed == 0:
        print("\n✓ All tests passed!")
    else:
        print(f"\n✗ {failed} test(s) failed")
        exit(1)


if __name__ == "__main__":
    asyncio.run(main())
