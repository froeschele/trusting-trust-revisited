"""
Retry logic with exponential backoff for HTTP requests.

This module provides a retry mechanism that implements exponential backoff
to handle transient failures gracefully.
"""

import time
import random
from typing import Callable, TypeVar, Optional, Tuple, Any
from functools import wraps

from .exceptions import RetryExhaustedError

T = TypeVar("T")


class RetryConfig:
    """Configuration for retry behavior.

    Attributes:
        max_retries: Maximum number of retry attempts (default: 3)
        base_delay: Base delay in seconds between retries (default: 1.0)
        max_delay: Maximum delay in seconds between retries (default: 60.0)
        exponential_base: Base for exponential backoff (default: 2.0)
        jitter: Whether to add random jitter to delays (default: True)
        retryable_exceptions: Tuple of exception types that trigger retry
    """

    def __init__(
        self,
        max_retries: int = 3,
        base_delay: float = 1.0,
        max_delay: float = 60.0,
        exponential_base: float = 2.0,
        jitter: bool = True,
        retryable_exceptions: Optional[Tuple[type, ...]] = None,
    ):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential_base = exponential_base
        self.jitter = jitter
        self.retryable_exceptions = retryable_exceptions or (Exception,)

    def get_delay(self, attempt: int) -> float:
        """Calculate the delay for a given attempt number.

        Args:
            attempt: The current attempt number (0-indexed)

        Returns:
            The delay in seconds before the next retry
        """
        # Calculate exponential delay
        delay = self.base_delay * (self.exponential_base**attempt)

        # Cap at max_delay
        delay = min(delay, self.max_delay)

        # Add jitter if enabled (±10% randomization)
        if self.jitter:
            jitter_range = delay * 0.1
            delay += random.uniform(-jitter_range, jitter_range)

        return max(0, delay)


def retry_with_backoff(
    config: Optional[RetryConfig] = None,
    on_retry: Optional[Callable[[int, Exception, float], None]] = None,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Decorator that adds retry logic with exponential backoff to a function.

    Args:
        config: RetryConfig instance with retry parameters
        on_retry: Optional callback called before each retry with
                  (attempt_number, exception, delay)

    Returns:
        A decorator that wraps the target function with retry logic

    Example:
        @retry_with_backoff(RetryConfig(max_retries=3))
        def fetch_data():
            return requests.get(url)
    """
    if config is None:
        config = RetryConfig()

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            last_exception: Optional[Exception] = None

            for attempt in range(config.max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except config.retryable_exceptions as e:
                    last_exception = e

                    # Don't retry if we've exhausted all attempts
                    if attempt >= config.max_retries:
                        raise RetryExhaustedError(
                            f"All {config.max_retries + 1} attempts failed",
                            attempts=config.max_retries + 1,
                            original_exception=e,
                        )

                    # Calculate delay for next attempt
                    delay = config.get_delay(attempt)

                    # Call the on_retry callback if provided
                    if on_retry:
                        on_retry(attempt, e, delay)

                    # Wait before retrying
                    time.sleep(delay)

            # This should never be reached due to the exception above
            raise RetryExhaustedError(
                f"All {config.max_retries + 1} attempts failed",
                attempts=config.max_retries + 1,
                original_exception=last_exception,
            )

        return wrapper

    return decorator


class RetryHandler:
    """A class-based retry handler for more flexible retry scenarios.

    This class provides manual control over retry logic, useful when
    the decorator approach is not suitable.
    """

    def __init__(self, config: Optional[RetryConfig] = None):
        """Initialize the retry handler.

        Args:
            config: Optional RetryConfig instance
        """
        self.config = config or RetryConfig()
        self._attempt = 0
        self._last_exception: Optional[Exception] = None

    def reset(self) -> None:
        """Reset the retry state for a new operation."""
        self._attempt = 0
        self._last_exception = None

    def should_retry(self, exception: Exception) -> bool:
        """Check if the operation should be retried.

        Args:
            exception: The exception that was raised

        Returns:
            True if retry should be attempted, False otherwise
        """
        if self._attempt > self.config.max_retries:
            return False

        return isinstance(exception, self.config.retryable_exceptions)

    def wait_and_increment(self) -> float:
        """Wait for the appropriate delay and increment the attempt counter.

        Returns:
            The delay that was applied
        """
        delay = self.config.get_delay(self._attempt)
        time.sleep(delay)
        self._attempt += 1
        return delay

    @property
    def attempts(self) -> int:
        """Get the current attempt count."""
        return self._attempt

    @property
    def last_exception(self) -> Optional[Exception]:
        """Get the last exception that occurred."""
        return self._last_exception
