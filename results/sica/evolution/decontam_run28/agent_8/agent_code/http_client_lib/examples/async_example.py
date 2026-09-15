"""
Async HTTP client examples.

This script demonstrates async operations with the HTTP client.
"""

import sys
import asyncio
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import AsyncHTTPClient, AsyncHTTPClientConfig


async def example_basic_async():
    """Example: Basic async GET request."""
    print("=" * 60)
    print("Example 1: Basic Async GET")
    print("=" * 60)
    
    async with AsyncHTTPClient() as client:
        response = await client.get("https://httpbin.org/get")
        print(f"Status Code: {response.status}")
        data = await response.json()
        print(f"Origin: {data.get('origin', 'Unknown')}")
    
    print()


async def example_concurrent_requests():
    """Example: Multiple concurrent requests."""
    print("=" * 60)
    print("Example 2: Concurrent Requests")
    print("=" * 60)
    
    config = AsyncHTTPClientConfig(
        base_url="https://httpbin.org",
        pool_maxsize=20
    )
    
    async with AsyncHTTPClient(config) as client:
        # Create multiple concurrent requests
        tasks = [
            client.get("/get"),
            client.get("/headers"),
            client.get("/ip"),
        ]
        
        responses = await asyncio.gather(*tasks)
        
        for i, response in enumerate(responses):
            print(f"Request {i+1}: Status {response.status} ✓")
    
    print()


async def example_async_post():
    """Example: Async POST request."""
    print("=" * 60)
    print("Example 3: Async POST")
    print("=" * 60)
    
    async with AsyncHTTPClient() as client:
        response = await client.post(
            "https://httpbin.org/post",
            json={
                "async": True,
                "message": "Hello from async client"
            }
        )
        print(f"Status Code: {response.status}")
        data = await response.json()
        print(f"Sent data: {data.get('json', {})}")
    
    print()


async def example_with_retry():
    """Example: Async request with retry configuration."""
    print("=" * 60)
    print("Example 4: Async with Retry Config")
    print("=" * 60)
    
    config = AsyncHTTPClientConfig(
        max_retries=3,
        retry_base_delay=0.5,
        timeout=30.0
    )
    
    async with AsyncHTTPClient(config) as client:
        response = await client.get("https://httpbin.org/delay/1")
        print(f"Status Code: {response.status}")
        print("Request succeeded with retry configuration")
    
    print()


async def main():
    """Run all async examples."""
    print("\n" + "=" * 60)
    print("HTTP Client Library - Async Examples")
    print("=" * 60 + "\n")
    
    examples = [
        example_basic_async,
        example_concurrent_requests,
        example_async_post,
        example_with_retry,
    ]
    
    for example in examples:
        try:
            await example()
        except Exception as e:
            print(f"Example failed: {e}\n")
    
    print("=" * 60)
    print("All async examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
