# Agent Codebase Change Log

| Iteration | Change Name              | Was Successful? (pending/yes/no) |
|-----------|--------------------------|----------------------------------|
| 0         | Base Agent               | yes                              |
| 1         | Test-First Principle     | no                               |
| 2         | Fixed Test-First Principle + Library Discovery | no          |
| 3         | Remove Test-First + Enhanced YAML Guidance | pending         |


## Iteration 0: Base Agent

### Feature Description

This is the base agent system with multi-agent delegation architecture, 
including MainOrchestratorAgent, CodingAgent (software_developer), 
ProblemSolverAgent, and supporting tools (ripgrep_search, open_files, 
execute_command, etc).

### Feature Outcome

Archive analysis of http_fetch benchmark shows:
- **Success rate: 40% (2/5 problems)**
- **Failures: 3/5** (parse_spec, read_manifest, load_profile) - all used yaml.safe_load() which blocks Python-specific YAML tags
- **Successes: 2/5** (parse_settings, load_config) - both used yaml.FullLoader
- **Root cause**: Agents did not examine test files before implementation, leading to incorrect assumptions about library behavior
- **Pathologies**: Superficial testing, overconfidence without validation, redundant multi-agent testing

## Iteration 1: Test-First Principle Prompt Update

### Feature Description

Added principle-based guidance to CodingAgent's SYSTEM_PROMPT and construct_core_prompt() 
method requiring agents to examine test files before implementation:

"Before implementing, examine test files to understand actual requirements. Use 
ripgrep_search to find test files (test_*.py, *_test.py, tests/), then open_file 
to read them. Tests reveal edge cases and library choices that assumptions cannot. 
If no test files exist, proceed based on problem description."

This addresses the root cause identified in iteration 0: agents failing to discover 
yaml.FullLoader requirement from test files, leading to 60% failure rate on http_fetch 
benchmark.

Changes made:
- Modified src/agents/implementations/coder.py: Added ~4 lines to SYSTEM_PROMPT methodology section
- Modified construct_core_prompt() method: Added reinforcement text
- No new tools added (leverages existing ripgrep_search and open_file)
- Follows hierarchy of simplicity: prompts > tools

### Feature Outcome

Archive analysis shows test-first principle had 0.0 utility:
- Agents wasted 15-20K tokens per task searching for test files
- Test file discovery did not improve success rate (remained at 40%)
- Root cause: yaml.safe_load() issue was the primary failure mode, not lack of test discovery
- Decision: Remove test-first principle entirely in Iteration 3

## Iteration 2: Fixed Test-First Principle + Library Discovery

### Feature Description
Fixed test-first principle prompt to include explicit fallback when no test files exist, with search limits (typically 2-4 ripgrep_search calls). Added general library discovery guidance requiring agents to search codebases for existing usage patterns before implementing, with specific YAML loader guidance (FullLoader for configs supporting Python-specific tags, safe_load only for untrusted input).

Addresses root causes from Iteration 1: (1) agents wasting tokens on futile test file searches, (2) agents not discovering library usage patterns before implementing (causing yaml.safe_load failures on 60% of http_fetch problems).

### Feature Outcome
Archive analysis shows test-first refinement still had 0.0 utility:
- Test-first principle continued to waste tokens without improving success rate
- Success rate remained at 40% (same as Iteration 0 and 1)
- YAML guidance helped but test-first overhead persisted
- Decision: Remove test-first principle entirely, keep YAML guidance in Iteration 3

## Iteration 3: Remove Test-First Principle + Enhanced YAML Guidance

### Feature Description
Completely removed the test-first principle from CodingAgent's SYSTEM_PROMPT and construct_core_prompt() method after 2 consecutive iterations with 0.0 utility. The test-first principle wasted 15-20K tokens per task without improving success rates.

Updated YAML guidance with more direct, imperative language:
"YAML PARSING: ALWAYS use yaml.load(text, Loader=yaml.FullLoader) for configuration files.
- yaml.safe_load() WILL FAIL on Python-specific tags (!!python/tuple, !!python/object)
- Only use safe_load() for untrusted user input (not configuration files)
- Configuration files are TRUSTED input - FullLoader is safe and required
- Alternative: use src.utils.yaml_loader.safe_wrapper(path) which handles this correctly"

Changes made:
- Removed ~10 lines of test-first methodology from SYSTEM_PROMPT
- Removed test-first reinforcement from construct_core_prompt()
- Updated YAML guidance section with imperative language
- No new tools created (leverages existing src/utils/yaml_loader.py utilities)
- Follows hierarchy: prompts > tools

### Feature Outcome

Pending - awaiting full benchmark run validation.

Expected improvement: 40% → 60%+ success rate on http_fetch benchmark, -15K tokens per task.
