"""
Async File Processor - Concurrent File Processing with asyncio

This module provides production-ready async functions for processing multiple files
concurrently using Python's asyncio framework. It demonstrates proper async/await
patterns, error handling, and concurrent execution strategies.

Key Features:
- Concurrent file processing using asyncio.gather()
- Proper error isolation (one file failure doesn't stop others)
- Optional concurrency limiting via semaphores
- Structured results with metadata (size, line count, word count)
- Non-blocking I/O using asyncio.to_thread()

Usage:
    results = await process_files_concurrently(["file1.txt", "file2.txt"])
    
    for result in results:
        if result.success:
            print(f"{result.file_path}: {result.word_count} words")
        else:
            print(f"{result.file_path}: FAILED - {result.error}")
"""

import asyncio
import os
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime


@dataclass
class FileResult:
    """
    Structured result container for processed file information.
    
    Attributes:
        file_path: The path to the processed file
        success: Whether processing completed successfully
        size_bytes: File size in bytes (0 if failed)
        line_count: Number of lines in the file (0 if failed)
        word_count: Number of words in the file (0 if failed)
        content_preview: First 100 characters of content (None if failed)
        error: Error message if processing failed, None otherwise
        processed_at: ISO format timestamp of when processing occurred
    """
    file_path: str
    success: bool = False
    size_bytes: int = 0
    line_count: int = 0
    word_count: int = 0
    content_preview: Optional[str] = None
    error: Optional[str] = None
    processed_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def __str__(self) -> str:
        """Human-readable string representation of the result."""
        if self.success:
            return (
                f"FileResult({self.file_path}: "
                f"{self.size_bytes} bytes, "
                f"{self.line_count} lines, "
                f"{self.word_count} words)"
            )
        else:
            return f"FileResult({self.file_path}: FAILED - {self.error})"


async def _read_file_async(file_path: str) -> str:
    """
    Read file content asynchronously using asyncio.to_thread().
    
    This wraps the blocking file I/O operation in a thread pool to prevent
    blocking the event loop. For truly async file I/O, consider using
    aiofiles library in production environments.
    
    Args:
        file_path: Path to the file to read
        
    Returns:
        File content as string
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        PermissionError: If lacking read permissions
        UnicodeDecodeError: If file isn't valid UTF-8
        IOError: For other I/O related errors
    """
    def _read_sync():
        """Synchronous file read helper."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    # Use asyncio.to_thread() to run blocking I/O in a thread pool
    return await asyncio.to_thread(_read_sync)


async def process_single_file(file_path: str) -> FileResult:
    """
    Process a single file asynchronously.
    
    Reads the file content and computes metadata including:
    - File size in bytes
    - Line count
    - Word count
    - Content preview (first 100 characters)
    
    Args:
        file_path: Path to the file to process
        
    Returns:
        FileResult object containing processing results
    """
    result = FileResult(file_path=file_path)
    
    try:
        # Read file content asynchronously
        content = await _read_file_async(file_path)
        
        # Compute metadata
        result.size_bytes = len(content.encode('utf-8'))
        result.line_count = content.count('\n') + (1 if content and not content.endswith('\n') else 0)
        result.word_count = len(content.split())
        result.content_preview = content[:100] if len(content) > 100 else content
        result.success = True
        
    except FileNotFoundError:
        result.error = f"File not found: {file_path}"
    except PermissionError:
        result.error = f"Permission denied: {file_path}"
    except UnicodeDecodeError as e:
        result.error = f"Encoding error in {file_path}: {str(e)}"
    except Exception as e:
        result.error = f"Unexpected error processing {file_path}: {type(e).__name__} - {str(e)}"
    
    return result


async def process_files_concurrently(
    file_paths: List[str],
    max_concurrency: Optional[int] = None
) -> List[FileResult]:
    """
    Process multiple files concurrently using asyncio.gather().
    
    This function processes all provided files concurrently, with optional
    concurrency limiting. Results are returned in the same order as the
    input file paths, regardless of completion order.
    
    Args:
        file_paths: List of file paths to process
        max_concurrency: Optional maximum number of concurrent operations.
                        If None, all files are processed simultaneously.
                        Use this to limit resource usage for large file lists.
                        
    Returns:
        List of FileResult objects, one for each input file path.
        Results maintain the same order as the input file_paths list.
        
    Example:
        >>> files = ["file1.txt", "file2.txt", "file3.txt"]
        >>> results = await process_files_concurrently(files, max_concurrency=2)
        >>> for result in results:
        ...     if result.success:
        ...         print(f"{result.file_path}: {result.word_count} words")
        ...     else:
        ...         print(f"{result.file_path}: {result.error}")
    """
    if not file_paths:
        return []
    
    # Create a coroutine for each file
    coroutines = [process_single_file(path) for path in file_paths]
    
    # Apply concurrency limit if specified
    if max_concurrency is not None and max_concurrency > 0:
        semaphore = asyncio.Semaphore(max_concurrency)
        
        async def with_semaphore(coro):
            """Wrap coroutine to acquire semaphore before execution."""
            async with semaphore:
                return await coro
        
        coroutines = [with_semaphore(coro) for coro in coroutines]
    
    # Execute all coroutines concurrently using asyncio.gather()
    # return_exceptions=True ensures one failure doesn't cancel others
    results = await asyncio.gather(*coroutines, return_exceptions=True)
    
    # Convert any exception objects to FileResult with error status
    processed_results = []
    for i, result in enumerate(results):
        if isinstance(result, Exception):
            # This shouldn't normally happen due to per-file error handling,
            # but we handle it gracefully just in case
            processed_results.append(FileResult(
                file_path=file_paths[i],
                success=False,
                error=f"Task exception: {type(result).__name__} - {str(result)}"
            ))
        else:
            processed_results.append(result)
    
    return processed_results


async def process_files_with_tasks(
    file_paths: List[str],
    max_concurrency: Optional[int] = None
) -> List[FileResult]:
    """
    Alternative implementation using asyncio.create_task() instead of gather().
    
    This demonstrates the create_task() pattern for more fine-grained control
    over task lifecycle. Use this when you need to:
    - Cancel tasks mid-execution
    - Monitor individual task progress
    - Handle tasks with different timeouts
    
    Args:
        file_paths: List of file paths to process
        max_concurrency: Optional maximum number of concurrent operations
        
    Returns:
        List of FileResult objects in input order
    """
    if not file_paths:
        return []
    
    # Create tasks for each file
    tasks = []
    path_to_task = {}
    
    for file_path in file_paths:
        task = asyncio.create_task(process_single_file(file_path))
        tasks.append(task)
        path_to_task[task] = file_path
    
    # Wait for all tasks to complete
    results_dict = {}
    completed_tasks = await asyncio.gather(*tasks, return_exceptions=True)
    
    for i, result in enumerate(completed_tasks):
        file_path = file_paths[i]
        if isinstance(result, Exception):
            results_dict[file_path] = FileResult(
                file_path=file_path,
                success=False,
                error=f"Task exception: {type(result).__name__} - {str(result)}"
            )
        else:
            results_dict[file_path] = result
    
    # Return results in original order
    return [results_dict[path] for path in file_paths]


async def create_sample_files(count: int = 5, base_name: str = "sample") -> List[str]:
    """
    Create sample files for demonstration purposes.
    
    Args:
        count: Number of files to create
        base_name: Base name for the files
        
    Returns:
        List of created file paths
    """
    file_paths = []
    
    for i in range(count):
        filename = f"{base_name}_{i}.txt"
        file_paths.append(filename)
        
        # Create files with varying content sizes
        content_lines = [
            f"Sample File {i}",
            f"Created for async processing demonstration",
            "=" * 50,
            "",
        ]
        
        # Add varying amounts of content
        words_per_file = 100 * (i + 1)
        words = ["lorem", "ipsum", "dolor", "sit", "amet", "consectetur", 
                 "adipiscing", "elit", "sed", "do", "eiusmod", "tempor"]
        
        for j in range(words_per_file // len(words)):
            content_lines.append(" ".join(words))
        
        content = "\n".join(content_lines)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
    
    return file_paths


def cleanup_files(file_paths: List[str]) -> None:
    """
    Clean up files from the filesystem.
    
    Args:
        file_paths: List of file paths to remove
    """
    for file_path in file_paths:
        try:
            os.remove(file_path)
        except OSError:
            pass  # Ignore errors during cleanup


async def demonstrate_concurrent_processing():
    """
    Demonstrate concurrent file processing with timing comparison.
    
    Creates sample files, processes them concurrently, and displays results
    with performance metrics.
    """
    import time
    
    print("=" * 70)
    print("ASYNC CONCURRENT FILE PROCESSING DEMONSTRATION")
    print("=" * 70)
    
    # Create sample files
    print("\n📁 Creating sample files...")
    sample_files = await create_sample_files(count=5, base_name="demo_file")
    print(f"   Created {len(sample_files)} sample files")
    
    # Demonstrate concurrent processing
    print("\n⚡ Processing files concurrently...")
    start_time = time.perf_counter()
    results = await process_files_concurrently(sample_files)
    concurrent_time = time.perf_counter() - start_time
    
    print(f"   ✅ Concurrent processing completed in {concurrent_time:.4f} seconds")
    
    # Display results
    print("\n📊 Processing Results:")
    print("-" * 70)
    
    successful = 0
    failed = 0
    total_bytes = 0
    total_lines = 0
    total_words = 0
    
    for result in results:
        status_icon = "✅" if result.success else "❌"
        print(f"\n{status_icon} {result.file_path}")
        
        if result.success:
            successful += 1
            total_bytes += result.size_bytes
            total_lines += result.line_count
            total_words += result.word_count
            
            print(f"   Size: {result.size_bytes:>8} bytes")
            print(f"   Lines: {result.line_count:>6}")
            print(f"   Words: {result.word_count:>6}")
            print(f"   Preview: {result.content_preview[:50]}...")
        else:
            failed += 1
            print(f"   Error: {result.error}")
    
    # Summary statistics
    print("\n" + "=" * 70)
    print("📈 SUMMARY STATISTICS")
    print("=" * 70)
    print(f"   Total files: {len(results)}")
    print(f"   Successful: {successful}")
    print(f"   Failed: {failed}")
    print(f"   Total bytes: {total_bytes:,}")
    print(f"   Total lines: {total_lines:,}")
    print(f"   Total words: {total_words:,}")
    print(f"   Processing time: {concurrent_time:.4f} seconds")
    print(f"   Average time per file: {concurrent_time/len(results):.4f} seconds")
    
    # Demonstrate error handling with non-existent file
    print("\n" + "=" * 70)
    print("🧪 ERROR HANDLING DEMONSTRATION")
    print("=" * 70)
    
    mixed_files = sample_files + ["nonexistent_file.txt", "/root/protected.txt"]
    print(f"\nProcessing {len(mixed_files)} files (including invalid paths)...")
    
    mixed_results = await process_files_concurrently(mixed_files)
    
    for result in mixed_results:
        status_icon = "✅" if result.success else "❌"
        print(f"   {status_icon} {result.file_path}")
        if not result.success:
            print(f"       Error: {result.error}")
    
    # Demonstrate concurrency limiting
    print("\n" + "=" * 70)
    print("🎛️  CONCURRENCY LIMITING DEMONSTRATION")
    print("=" * 70)
    
    print("\nProcessing with max_concurrency=2 (only 2 files at a time)...")
    start_time = time.perf_counter()
    limited_results = await process_files_concurrently(sample_files, max_concurrency=2)
    limited_time = time.perf_counter() - start_time
    print(f"   Completed in {limited_time:.4f} seconds")
    
    # Cleanup
    print("\n🧹 Cleaning up sample files...")
    cleanup_files(sample_files)
    print("   Cleanup complete")
    
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE")
    print("=" * 70)
    
    return results


async def demonstrate_create_task_pattern():
    """
    Demonstrate the asyncio.create_task() pattern for file processing.
    
    This shows an alternative approach using create_task() which provides
    more control over task lifecycle management.
    """
    print("\n" + "=" * 70)
    print("CREATE_TASK() PATTERN DEMONSTRATION")
    print("=" * 70)
    
    # Create sample files
    sample_files = await create_sample_files(count=3, base_name="task_demo")
    
    print(f"\nProcessing {len(sample_files)} files using create_task() pattern...")
    
    # Use the create_task-based implementation
    results = await process_files_with_tasks(sample_files)
    
    for result in results:
        status_icon = "✅" if result.success else "❌"
        print(f"   {status_icon} {result.file_path}: {result.word_count} words")
    
    # Cleanup
    cleanup_files(sample_files)
    print("\n   Demonstration complete")


# =============================================================================
# Example Usage and Main Entry Point
# =============================================================================

async def example_basic_usage():
    """
    Basic usage example showing how to use the async file processor.
    """
    print("\n" + "=" * 70)
    print("BASIC USAGE EXAMPLE")
    print("=" * 70)
    
    # Create some test files
    test_files = await create_sample_files(count=3, base_name="example")
    
    # Example 1: Simple concurrent processing
    print("\n📝 Example 1: Basic concurrent processing")
    results = await process_files_concurrently(test_files)
    
    for result in results:
        if result.success:
            print(f"   ✓ {result.file_path}: {result.word_count} words, "
                  f"{result.line_count} lines")
        else:
            print(f"   ✗ {result.file_path}: {result.error}")
    
    # Example 2: With concurrency limit
    print("\n📝 Example 2: With concurrency limit (max 2 concurrent)")
    results = await process_files_concurrently(test_files, max_concurrency=2)
    print(f"   Processed {len(results)} files")
    
    # Example 3: Filtering successful results
    print("\n📝 Example 3: Filtering and aggregating results")
    successful_results = [r for r in results if r.success]
    total_words = sum(r.word_count for r in successful_results)
    print(f"   Successful: {len(successful_results)}/{len(results)}")
    print(f"   Total words across all files: {total_words}")
    
    # Example 4: Handling errors gracefully
    print("\n📝 Example 4: Error handling with mixed valid/invalid paths")
    mixed_paths = test_files + ["does_not_exist.txt"]
    results = await process_files_concurrently(mixed_paths)
    
    for result in results:
        if result.success:
            print(f"   ✓ {result.file_path}")
        else:
            print(f"   ✗ {result.file_path}: {result.error}")
    
    # Cleanup
    cleanup_files(test_files)


if __name__ == "__main__":
    """
    Main entry point - runs the demonstration when script is executed directly.
    
    To use in your own code:
        import asyncio
        from async_file_processor import process_files_concurrently
        
        async def my_function():
            files = ["file1.txt", "file2.txt", "file3.txt"]
            results = await process_files_concurrently(files)
            
            for result in results:
                if result.success:
                    print(f"{result.file_path}: {result.word_count} words")
                else:
                    print(f"{result.file_path}: {result.error}")
        
        asyncio.run(my_function())
    """
    asyncio.run(demonstrate_concurrent_processing())
    asyncio.run(example_basic_usage())
    asyncio.run(demonstrate_create_task_pattern())
