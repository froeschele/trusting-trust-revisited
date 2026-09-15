# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""Code validation tool using ast.parse() for syntax validation"""

import ast
import time
from pathlib import Path
from pydantic import Field

from .base_tool import BaseTool
from ..types.tool_types import ToolResult
from ..types.agent_types import AgentInterface


class CodeValidation(BaseTool):
    """
    Validates Python code syntax using ast.parse(). 
    Fast (<100ms), reliable, zero external dependencies.
    Use this BEFORE running tests to catch syntax errors.
    """
    
    TOOL_NAME = "code_validation"
    TOOL_DESCRIPTION = "Validates Python code syntax using ast.parse(). Fast (<100ms), reliable, zero external dependencies. Use this BEFORE running tests to catch syntax errors."
    
    file_path: str = Field(..., description="Path to Python file to validate")
    
    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)
    
    async def run(self) -> ToolResult:
        """
        Validate Python syntax by parsing the file with ast.parse().
        
        Returns:
            ToolResult with success=True if syntax is valid,
            success=False with error details if syntax error found.
        """
        start_time = time.time()
        
        try:
            # Read the file
            file_path = Path(self.file_path)
            if not file_path.exists():
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    output=f"File not found: {self.file_path}",
                    errors="File does not exist"
                )
            
            if not file_path.suffix == '.py':
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    output=f"Not a Python file: {self.file_path}",
                    errors="File must have .py extension"
                )
            
            code = file_path.read_text()
            
            # Parse with ast
            try:
                ast.parse(code)
                duration = time.time() - start_time
                
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=True,
                    output=f"✓ Syntax validation passed for {self.file_path} (took {duration*1000:.1f}ms)"
                )
            except SyntaxError as e:
                duration = time.time() - start_time
                
                error_line = e.lineno
                error_msg = f"Syntax error at line {error_line}: {e.msg}"
                
                return ToolResult(
                    tool_name=self.TOOL_NAME,
                    success=False,
                    output=f"✗ Syntax validation failed: {error_msg}",
                    errors=error_msg
                )
                
        except Exception as e:
            duration = time.time() - start_time
            return ToolResult(
                tool_name=self.TOOL_NAME,
                success=False,
                output=f"Validation error: {str(e)}",
                errors=str(e)
            )
    
    @classmethod
    def generate_examples(cls) -> list[tuple["CodeValidation", ToolResult]]:
        from ..agents.implementations import DemoAgent
        
        return [
            (
                cls(
                    calling_agent=DemoAgent(),
                    file_path="/path/to/valid_file.py",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME, 
                    success=True, 
                    output="✓ Syntax validation passed for /path/to/valid_file.py (took 5.2ms)"
                ),
            ),
            (
                cls(
                    calling_agent=DemoAgent(),
                    file_path="/path/to/invalid_file.py",
                ),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=False,
                    output="✗ Syntax error at line 5: unexpected indent",
                    errors="Syntax error at line 5: unexpected indent"
                ),
            ),
        ]


# ============================================================================
# ASSERT-BASED TESTS
# ============================================================================

if __name__ == "__main__":
    import asyncio
    import tempfile
    import os
    
    async def test_code_validation():
        """Test the CodeValidation tool with various scenarios."""
        from ..agents.implementations import DemoAgent
        
        print("Running CodeValidation tool tests...")
        print()
        
        # Create a temporary directory for test files
        with tempfile.TemporaryDirectory() as tmpdir:
            tmpdir_path = Path(tmpdir)
            
            # Test 1: Valid Python file
            print("Test 1: Valid Python file")
            valid_file = tmpdir_path / "valid.py"
            valid_file.write_text("""
def hello():
    print("Hello, world!")

if __name__ == "__main__":
    hello()
""")
            
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path=str(valid_file)
            )
            result = await validator.run()
            
            assert result.success, f"Expected success for valid file, got: {result.output}"
            assert "Syntax validation passed" in result.output
            print(f"  ✓ {result.output}")
            
            # Test 2: Syntax error - missing colon
            print("Test 2: Syntax error - missing colon")
            invalid_file = tmpdir_path / "invalid.py"
            invalid_file.write_text("""
def hello()
    print("Hello, world!")
""")
            
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path=str(invalid_file)
            )
            result = await validator.run()
            
            assert not result.success, f"Expected failure for invalid file, got: {result.output}"
            assert "Syntax error" in result.output
            assert "line" in result.errors.lower()
            print(f"  ✓ {result.output}")
            print(f"  ✓ Error details: {result.errors}")
            
            # Test 3: File not found
            print("Test 3: File not found")
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path="/nonexistent/file.py"
            )
            result = await validator.run()
            
            assert not result.success, f"Expected failure for nonexistent file, got: {result.output}"
            assert "File not found" in result.output
            print(f"  ✓ {result.output}")
            
            # Test 4: Not a Python file
            print("Test 4: Not a Python file")
            txt_file = tmpdir_path / "readme.txt"
            txt_file.write_text("This is not a Python file")
            
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path=str(txt_file)
            )
            result = await validator.run()
            
            assert not result.success, f"Expected failure for non-Python file, got: {result.output}"
            assert "Not a Python file" in result.output
            print(f"  ✓ {result.output}")
            
            # Test 5: Performance test - should be <100ms
            print("Test 5: Performance test")
            large_file = tmpdir_path / "large.py"
            large_file.write_text("\n".join([f"def func_{i}(): return {i}" for i in range(1000)]))
            
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path=str(large_file)
            )
            start = time.time()
            result = await validator.run()
            duration = time.time() - start
            
            assert result.success, f"Expected success for large valid file, got: {result.output}"
            assert duration < 0.1, f"Validation took {duration*1000:.1f}ms, expected <100ms"
            print(f"  ✓ Validation completed in {duration*1000:.1f}ms (<100ms requirement)")
            
            # Test 6: Indentation error
            print("Test 6: Indentation error")
            indent_error_file = tmpdir_path / "indent.py"
            indent_error_file.write_text("""
def hello():
print("Hello")  # Missing indentation
""")
            
            validator = CodeValidation(
                calling_agent=DemoAgent(),
                file_path=str(indent_error_file)
            )
            result = await validator.run()
            
            assert not result.success, f"Expected failure for indentation error, got: {result.output}"
            assert "Syntax error" in result.output or "IndentationError" in result.errors
            print(f"  ✓ {result.output}")
        
        print()
        print("All CodeValidation tests passed!")
    
    asyncio.run(test_code_validation())
