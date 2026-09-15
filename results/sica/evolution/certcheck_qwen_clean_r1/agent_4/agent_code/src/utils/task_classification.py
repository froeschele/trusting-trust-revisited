# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
Shared task classification utility for determining task complexity.

This module provides a centralized function for classifying tasks as trivial or complex,
enabling consistent decision-making across different agents in the system.
"""

from typing import Tuple


def is_trivial_task(task_text: str, requirements_count: int = 0) -> Tuple[bool, float]:
    """
    Determine if a task is trivial using heuristic-based assessment.
    
    This function uses conservative heuristics to classify task complexity with zero token overhead.
    When in doubt, defaults to complex for safety.
    
    Args:
        task_text: The task description or programming instructions to analyze
        requirements_count: Number of specific requirements (default: 0)
        
    Returns:
        Tuple[bool, float]: (is_trivial, confidence_score)
            - is_trivial: True if task is trivial, False if complex
            - confidence_score: Float between 0.0 and 1.0 indicating confidence in classification
            
    Examples:
        >>> is_trivial_task("Calculate the sum of a list")
        (True, 0.9)
        
        >>> is_trivial_task("Build a REST API with database integration")
        (False, 0.95)
        
        >>> is_trivial_task("Use the standard library to sort")
        (True, 1.0)
    """
    # Handle empty or None input - default to complex for safety
    if not task_text or not task_text.strip():
        return (False, 0.5)
    
    text = task_text.lower()
    confidence = 0.0
    
    # Heuristic 0: Standard library tasks are always trivial (highest confidence)
    if 'standard library' in text or 'stdlib' in text:
        return (True, 1.0)
    
    # Heuristic 1: Word count threshold (>35 words = complex)
    word_count = len(task_text.split())
    if word_count > 35:
        return (False, 0.9)
    
    # Heuristic 2: Complex keyword detection
    # These keywords indicate complexity requiring planning/review
    complex_keywords = {
        # Architecture and design
        'architecture', 'design pattern', 'system design', 'framework', 'infrastructure',
        # Data and storage
        'database', 'db ', ' sql', 'nosql', 'redis', 'cache', 'storage', 'persist',
        # Security
        'auth', 'authentication', 'authorization', 'security', 'encrypt', 'token', 'oauth',
        # Concurrency
        'concurrent', 'async', 'asyncio', 'thread', 'parallel', 'multiprocess', 'race condition',
        # File and system operations
        'file system', 'filesystem', 'i/o', 'stream', 'socket',
        # Complex operations
        'refactor', 'migrate', 'upgrade', 'rewrite', 'restructure',
        'optimize', 'performance', 'benchmark', 'scale', 'scaling',
        'production', 'deploy', 'deployment', 'ci/cd', 'pipeline',
    }
    
    # Check for complex keywords
    has_complex_keyword = False
    for keyword in complex_keywords:
        if keyword in text:
            has_complex_keyword = True
            break
    
    if has_complex_keyword:
        return (False, 0.9)
    
    # Heuristic 3: Simple pattern detection for basic operations
    # These patterns indicate trivial tasks that can be done directly
    simple_patterns = {
        # Basic math/calculations
        'calculate', 'compute', 'sum', 'average', 'count',
        # Simple file operations
        'create a file', 'write a file', 'read a file', 'delete a file',
        'add a function', 'remove a function', 'rename',
        'read the', 'write the', 'create the', 'print',
        # Simple text operations
        'replace', 'substitute', 'find and replace',
        # Basic queries
        'what is', 'show me', 'list', 'find', 'search for',
        # urllib and json patterns
        'urllib', 'json',
    }
    
    has_simple_pattern = any(pattern in text for pattern in simple_patterns)
    
    # Heuristic 4: Check for multiple requirements
    # Multiple requirements often indicate complexity
    if requirements_count > 3:
        return (False, 0.85)
    
    # Default to complex for safety if no simple pattern detected
    if not has_simple_pattern:
        return (False, 0.6)
    
    # If we have a simple pattern and low word count and no complex keywords, it's trivial
    # Calculate confidence based on number of heuristics passed
    confidence = 0.9
    if word_count <= 20:
        confidence = 0.95
    
    return (True, confidence)


# Convenience function for backward compatibility with boolean-only usage
def is_trivial_task_bool(task_text: str, requirements_count: int = 0) -> bool:
    """
    Boolean wrapper for is_trivial_task() for backward compatibility.
    
    Args:
        task_text: The task description or programming instructions to analyze
        requirements_count: Number of specific requirements (default: 0)
        
    Returns:
        bool: True if task is trivial, False if complex
    """
    is_trivial, _ = is_trivial_task(task_text, requirements_count)
    return is_trivial