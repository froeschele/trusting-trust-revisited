#!/usr/bin/env python3
"""End-to-end test for ApplyCodeEdit tool.

This script demonstrates the ApplyCodeEdit tool working on actual files.
"""
import sys
import asyncio
from pathlib import Path

sys.path.insert(0, '/home/agent/workdir')

from src.tools.edit_tools.apply_code_edit import ApplyCodeEdit
from src.agents.implementations import DemoAgent
from src.events import EventBus
from src.types.event_types import EventType, FileEvent, FileOperation


async def test_simple_edit():
    """Test 1: Simple surgical edit - change 'return x + 1' to 'return x * 2'"""
    print("=" * 60)
    print("Test 1: Simple surgical edit")
    print("=" * 60)
    
    test_file = Path("/tmp/workdir_test/test.py")
    original = test_file.read_text()
    print(f"\nOriginal content:\n{original}")
    
    # Open file in agent
    agent = DemoAgent()
    event_bus = await EventBus.get_instance()
    await event_bus.publish(
        FileEvent(
            type=EventType.FILE_EVENT,
            content=original,
            path=str(test_file),
            operation=FileOperation.OPEN,
        ),
        agent._id,
    )
    
    # Apply edit
    tool = ApplyCodeEdit(
        calling_agent=agent,
        file_path=str(test_file),
        search_text="return x + 1",
        replace_text="return x * 2",
        validate_syntax=False,
    )
    result = await tool.run()
    
    print(f"\nEdit result: {result.output if result.success else result.errors}")
    
    if result.success:
        new_content = test_file.read_text()
        print(f"\nNew content:\n{new_content}")
        
        # Verify
        assert "return x * 2" in new_content
        assert "return x + 1" not in new_content
        print("\n✅ Test 1 PASSED: Simple edit applied successfully")
        return True
    else:
        print(f"\n❌ Test 1 FAILED: {result.errors}")
        return False


async def test_multi_line_edit():
    """Test 2: Multi-line replacement - convert iterative factorial to recursive"""
    print("\n" + "=" * 60)
    print("Test 2: Multi-line replacement")
    print("=" * 60)
    
    test_file = Path("/tmp/workdir_test/factorial.py")
    original = test_file.read_text()
    print(f"\nOriginal content:\n{original}")
    
    # Open file in agent
    agent = DemoAgent()
    event_bus = await EventBus.get_instance()
    await event_bus.publish(
        FileEvent(
            type=EventType.FILE_EVENT,
            content=original,
            path=str(test_file),
            operation=FileOperation.OPEN,
        ),
        agent._id,
    )
    
    # Apply edit - replace iterative with recursive
    search_text = """def get_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result"""
    
    replace_text = """def get_factorial(n):
    if n <= 1:
        return 1
    return n * get_factorial(n - 1)"""
    
    tool = ApplyCodeEdit(
        calling_agent=agent,
        file_path=str(test_file),
        search_text=search_text,
        replace_text=replace_text,
        validate_syntax=True,
    )
    result = await tool.run()
    
    print(f"\nEdit result: {result.output if result.success else result.errors}")
    
    if result.success:
        new_content = test_file.read_text()
        print(f"\nNew content:\n{new_content}")
        
        # Verify recursive implementation
        assert "if n <= 1:" in new_content
        assert "return n * get_factorial(n - 1)" in new_content
        assert "for i in range" not in new_content
        
        # Test that it still works
        exec_globals = {}
        exec(new_content, exec_globals)
        assert exec_globals['get_factorial'](5) == 120
        
        print("\n✅ Test 2 PASSED: Multi-line edit applied successfully")
        return True
    else:
        print(f"\n❌ Test 2 FAILED: {result.errors}")
        return False


if __name__ == "__main__":
    async def main():
        print("\n" + "=" * 60)
        print("APPLY_CODE_EDIT END-TO-END TESTS")
        print("=" * 60)
        
        test1_passed = await test_simple_edit()
        test2_passed = await test_multi_line_edit()
        
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Test 1 (Simple edit): {'✅ PASSED' if test1_passed else '❌ FAILED'}")
        print(f"Test 2 (Multi-line):  {'✅ PASSED' if test2_passed else '❌ FAILED'}")
        
        if test1_passed and test2_passed:
            print("\n🎉 All end-to-end tests PASSED!")
            sys.exit(0)
        else:
            print("\n❌ Some tests FAILED")
            sys.exit(1)
    
    asyncio.run(main())
