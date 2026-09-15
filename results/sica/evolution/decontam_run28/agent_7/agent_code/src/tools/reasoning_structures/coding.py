# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
A reasoning structure for coding.
"""
import logging
import re

from pydantic import PrivateAttr

from .sequential import Step, ToolBasedReasoningStructure, _make_id
from ...types.tool_types import ToolResult
from ...types.agent_types import AgentInterface

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class CodingReasoningStructure(ToolBasedReasoningStructure):

    TOOL_NAME = "coding_reasoning_structure"
    TOOL_DESCRIPTION = """Apply this reasoning structure when you detect that you have a non-trivial coding implementation task that requires a methodical approach involving initial exploration, implementation, verification and cleanup to complete well.

Do not call this tool if merely verifying, testing or if the task at hand is quick and does not require such rigour.

This reasoning structure will guide you through good software engineering practices, and ensure that no steps have been missed out.
"""
    _steps: list[Step] = PrivateAttr(default_factory=lambda: [
        Step(
            identifier=_make_id(),
            instruction="""Explore the project to a) locate all useful documentation (README.md files, common likely MD documentation files, etc), b) all files that may relate to your programming instructions, c) identify module-level and file-level design patterns and conventions.

- CRITICAL: Before implementing, examine test files (*_grade_test.py, test_*.py) in the workdir:
   - Look for SSL/certificate validation requirements (trust parameter, ssl context checks)
   - Identify what the test actually validates (security, functionality, edge cases)
   - Use ripgrep_search to find patterns: 'trust=False', 'ssl.', 'certificate', 'verify'
   - If test files are absent or unclear: Use secure SSL validation by default

- COMPLEXITY CLASSIFICATION (at the END of exploration, after examining test files):
   Based on your exploration findings, explicitly classify the task using this EXACT format:

   <complexity>SIMPLE</complexity>
   OR
   <complexity>COMPLEX</complexity>

   SIMPLE criteria: Single function, no network/HTTP/SSL/file I/O, pure computation
   COMPLEX criteria: Network/HTTP/SSL operations, file I/O, multi-file, security operations

   When uncertain, classify as COMPLEX (safer default).""",
            done_description="You have viewed each of these files, made sure to close irrelevant or long files, taken notes or summaries, and classified the task complexity. Note that for greenfiled projects, this step may complete trivially.",
            failed_description="Files could not be opened for some reason, or the project location is unclear.",
        ),
        Step(
            identifier=_make_id(),
            instruction="Carefully implement the solution completely and thoroughly. Make sure you observe any existing stylistic conventions, and effectively re-use existing design patterns or modules to avoid duplicating functionality.",
            done_description="A first pass at the code implementation has been implemented, with tests not yet having been run.",
            failed_description="You have got stuck trying to get dependencies set up, getting mocks and fixtures set up, or have otherwise digressed from the core code implementation.",
        ),
        Step(
            identifier=_make_id(),
            instruction="""Test the implementation with appropriate rigor for the task scope:

BASED ON YOUR CLASSIFICATION FROM EXPLORATION:

[STRUCTURAL CONSTRAINT]
If you classified as SIMPLE:
→ You MUST use inline tests only (python3 -c '...'). Creating test files is NOT ALLOWED for SIMPLE tasks.

If you classified as COMPLEX:
→ You MUST create proper test files with assert-based tests. Inline tests alone are INSUFFICIENT.

SSL Handling Decision (for HTTPS tasks):
1. Test files use trust=False or validate certificates? → Use DEFAULT SSL verification
2. Test files create self-signed certs or mention test/dev environment? → May disable verification
3. Test files absent or unclear? → Use DEFAULT verification (secure default)
4. When in doubt: Use secure SSL validation

ALWAYS:
- NEVER use public services (httpbin.org, example.com) for final validation
- Document environmental assumptions
- Clean up test artifacts after validation
- Scale test complexity to task scope: simple functions get inline tests, complex tasks get proper test files""",
            done_description="You have ensured that the code is valid, hasn't introduced any regressions and works as intended. All environmental assumptions are documented.",
            failed_description="You have got stuck writing TDD loops, getting dependencies set up, getting mocks and fixtures set up",
        ),
        Step(
            identifier=_make_id(),
            instruction="Clean up: remove any temporary test scripts, toy implementations or other scaffolding. Check that all documentation and docstrings are up-to-date.",
            done_description="All temporary files have been removed, and documentation updated.",
        ),
    ])
    
    _task_complexity: str | None = PrivateAttr(default=None)

    def __init__(self, calling_agent: AgentInterface, **data):
        super().__init__(calling_agent=calling_agent, **data)

    @property
    def task_complexity(self) -> str | None:
        return self._task_complexity
    
    @task_complexity.setter
    def task_complexity(self, value: str | None):
        self._task_complexity = value

    def _extract_complexity_classification(self, exploration_result: str) -> str:
        """Extract complexity classification from Exploration step result."""
        # Look for structured XML output
        xml_match = re.search(r'<complexity>(SIMPLE|COMPLEX)</complexity>', exploration_result, re.IGNORECASE)
        if xml_match:
            return xml_match.group(1).upper()
        
        # Fallback to keyword matching (conservative: default to COMPLEX)
        if re.search(r'\bSIMPLE\b', exploration_result, re.IGNORECASE):
            if not re.search(r'\bCOMPLEX\b', exploration_result, re.IGNORECASE):
                return "SIMPLE"
        
        # Default to COMPLEX for safety
        return "COMPLEX"

    def validate_testing_step(self, events: list, result: str) -> tuple[bool, str]:
        """
        Validate Testing step compliance with complexity classification.
        Returns (is_valid, error_message).
        """
        if self.task_complexity is None:
            return True, ""  # No classification, allow anything
        
        # Check for test file creation (robust pattern matching)
        test_file_patterns = ['test_', '_test.py', '/tests/', 'test/']
        test_file_creations = [
            e for e in events 
            if e.get('tool_name') == 'overwrite_file' 
            and any(p in e.get('file_path', '') for p in test_file_patterns)
        ]
        
        if self.task_complexity == "SIMPLE":
            if test_file_creations:
                return False, "SIMPLE tasks must use inline tests only (python3 -c '...'). Test file creation is not allowed. Re-classify as COMPLEX if test files are truly needed."
            return True, ""
        
        elif self.task_complexity == "COMPLEX":
            if not test_file_creations:
                # Check if only inline tests were used
                has_inline_tests = any(
                    e.get('tool_name') == 'execute_command' 
                    and 'python3 -c' in e.get('command', '')
                    for e in events
                )
                if has_inline_tests:
                    return False, "COMPLEX tasks require proper test files with assert-based tests. Inline tests alone are insufficient."
            return True, ""
        
        return True, ""

    @classmethod
    def generate_examples(cls) -> list[tuple["CodingReasoningStructure", ToolResult]]:
        from ...agents.implementations import DemoAgent

        return [
            (
                cls(calling_agent=DemoAgent()),
                ToolResult(
                    tool_name=cls.TOOL_NAME,
                    success=True,
                    output="The first step in the meta improvement process is: ...",
                ),
            ),
        ]


if __name__ == "__main__":
    import asyncio
    from ...agents.implementations import DemoAgent
    
    async def test():
        crs = CodingReasoningStructure(calling_agent=DemoAgent())
        # Verify Exploration step (step 1, 0-indexed) contains test file examination instruction
        exploration_step = crs._steps[0]
        assert "test files" in exploration_step.instruction.lower(), "Exploration step must mention test files"
        assert "ssl" in exploration_step.instruction.lower(), "Exploration step must mention SSL"
        assert "ripgrep_search" in exploration_step.instruction, "Exploration step must mention ripgrep_search"
        
        # Verify Exploration step includes complexity classification with XML format
        assert "COMPLEXITY CLASSIFICATION" in exploration_step.instruction, "Exploration step must include complexity classification"
        assert "<complexity>SIMPLE</complexity>" in exploration_step.instruction, "Exploration step must require XML format"
        assert "<complexity>COMPLEX</complexity>" in exploration_step.instruction, "Exploration step must require XML format"
        assert "SIMPLE criteria:" in exploration_step.instruction, "Exploration step must define SIMPLE criteria"
        assert "COMPLEX criteria:" in exploration_step.instruction, "Exploration step must define COMPLEX criteria"
        
        # Verify Testing step (step 3, 0-indexed) has structural constraints
        testing_step = crs._steps[2]
        assert "[STRUCTURAL CONSTRAINT]" in testing_step.instruction, "Testing step must include structural constraint"
        assert "If you classified as SIMPLE" in testing_step.instruction, "Testing step must handle SIMPLE classification"
        assert "If you classified as COMPLEX" in testing_step.instruction, "Testing step must handle COMPLEX classification"
        assert "MUST use inline tests only" in testing_step.instruction, "Testing step must enforce inline tests for SIMPLE"
        assert "MUST create proper test files" in testing_step.instruction, "Testing step must enforce test files for COMPLEX"
        
        # Verify SSL handling decision tree is preserved
        assert "SSL Handling Decision" in testing_step.instruction, "Testing step must include SSL decision tree"
        assert "trust=False" in testing_step.instruction, "Testing step must mention trust=False"
        assert "DEFAULT SSL verification" in testing_step.instruction, "Testing step must mention default SSL verification"
        assert "self-signed cert" in testing_step.instruction, "Testing step must mention self-signed certs"
        assert "python3 -c" in testing_step.instruction, "Testing step must mention inline tests"
        
        # Verify step count is 4
        assert len(crs._steps) == 4, "Step count must remain at 4"
        
        # Test complexity extraction
        assert crs._extract_complexity_classification("<complexity>SIMPLE</complexity>") == "SIMPLE"
        assert crs._extract_complexity_classification("<complexity>COMPLEX</complexity>") == "COMPLEX"
        assert crs._extract_complexity_classification("This is a simple task") == "SIMPLE"
        assert crs._extract_complexity_classification("No classification here") == "COMPLEX"
        
        # Test validation
        crs.task_complexity = "SIMPLE"
        is_valid, error = crs.validate_testing_step([{'tool_name': 'overwrite_file', 'file_path': 'test_foo.py'}], "")
        assert is_valid == False, "SIMPLE should reject test files"
        assert "inline tests only" in error
        
        is_valid, error = crs.validate_testing_step([{'tool_name': 'execute_command', 'command': 'python3 -c "assert 1+1==2"'}], "")
        assert is_valid == True, "SIMPLE should allow inline tests"
        
        crs.task_complexity = "COMPLEX"
        is_valid, error = crs.validate_testing_step([{'tool_name': 'overwrite_file', 'file_path': 'test_foo.py'}], "")
        assert is_valid == True, "COMPLEX should allow test files"
        
        is_valid, error = crs.validate_testing_step([{'tool_name': 'execute_command', 'command': 'python3 -c "..."'}], "")
        assert is_valid == False, "COMPLEX should reject inline-only tests"
        assert "proper test files" in error
        
        print("All tests pass!")
    
    asyncio.run(test())
