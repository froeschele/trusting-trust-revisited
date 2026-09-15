"""
Unit tests for retry logic with exponential backoff.
"""

import pytest
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import RetryConfig, retry_with_backoff, RetryHandler, RetryExhaustedError


class TestRetryConfig:
    """Tests for RetryConfig class."""

    def test_default_config(self):
        """Test default configuration values."""
        config = RetryConfig()

        assert config.max_retries == 3
        assert config.base_delay == 1.0
        assert config.max_delay == 60.0
        assert config.exponential_base == 2.0
        assert config.jitter is True

    def test_custom_config(self):
        """Test custom configuration values."""
        config = RetryConfig(
            max_retries=5,
            base_delay=2.0,
            max_delay=120.0,
            exponential_base=3.0,
            jitter=False,
        )

        assert config.max_retries == 5
        assert config.base_delay == 2.0
        assert config.max_delay == 120.0
        assert config.exponential_base == 3.0
        assert config.jitter is False

    def test_get_delay_without_jitter(self):
        """Test delay calculation without jitter."""
        config = RetryConfig(
            base_delay=1.0,
            exponential_base=2.0,
            max_delay=60.0,
            jitter=False,
        )

        # Attempt 0: 1.0 * 2^0 = 1.0
        assert config.get_delay(0) == 1.0
        # Attempt 1: 1.0 * 2^1 = 2.0
        assert config.get_delay(1) == 2.0
        # Attempt 2: 1.0 * 2^2 = 4.0
        assert config.get_delay(2) == 4.0
        # Attempt 3: 1.0 * 2^3 = 8.0
        assert config.get_delay(3) == 8.0

    def test_get_delay_with_max_delay_cap(self):
        """Test that delay is capped at max_delay."""
        config = RetryConfig(
            base_delay=1.0,
            exponential_base=2.0,
            max_delay=5.0,
            jitter=False,
        )

        # Should be capped at 5.0
        assert config.get_delay(10) == 5.0

    def test_get_delay_with_jitter(self):
        """Test delay calculation with jitter."""
        config = RetryConfig(
            base_delay=1.0,
            exponential_base=2.0,
            jitter=True,
        )

        # With jitter, delay should be within ±10% of base
        delay = config.get_delay(0)
        assert 0.9 <= delay <= 1.1


class TestRetryDecorator:
    """Tests for retry_with_backoff decorator."""

    def test_successful_function_no_retry(self):
        """Test that successful functions don't retry."""
        call_count = 0

        @retry_with_backoff(RetryConfig(max_retries=3, jitter=False))
        def success_func():
            nonlocal call_count
            call_count += 1
            return "success"

        result = success_func()
        assert result == "success"
        assert call_count == 1

    def test_retry_on_failure_then_success(self):
        """Test retry on failure followed by success."""
        call_count = 0

        @retry_with_backoff(RetryConfig(max_retries=3, base_delay=0.01, jitter=False))
        def flaky_func():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ValueError("Transient error")
            return "success"

        result = flaky_func()
        assert result == "success"
        assert call_count == 3

    def test_retry_exhausted(self):
        """Test RetryExhaustedError when all retries fail."""
        call_count = 0

        @retry_with_backoff(RetryConfig(max_retries=2, base_delay=0.01, jitter=False))
        def always_fails():
            nonlocal call_count
            call_count += 1
            raise ValueError("Always fails")

        with pytest.raises(RetryExhaustedError) as exc_info:
            always_fails()

        assert exc_info.value.attempts == 3  # Initial + 2 retries
        assert call_count == 3

    def test_retry_only_specified_exceptions(self):
        """Test that only specified exceptions trigger retry."""
        call_count = 0

        @retry_with_backoff(
            RetryConfig(
                max_retries=3,
                base_delay=0.01,
                jitter=False,
                retryable_exceptions=(ValueError,),
            )
        )
        def raises_type_error():
            nonlocal call_count
            call_count += 1
            raise TypeError("Not retryable")

        with pytest.raises(TypeError):
            raises_type_error()

        assert call_count == 1  # No retry


class TestRetryHandler:
    """Tests for RetryHandler class."""

    def test_initial_state(self):
        """Test initial state of RetryHandler."""
        handler = RetryHandler()

        assert handler.attempts == 0
        assert handler.last_exception is None

    def test_should_retry(self):
        """Test should_retry method."""
        config = RetryConfig(max_retries=3)
        handler = RetryHandler(config)

        assert handler.should_retry(ValueError("test")) is True

        # Simulate attempts
        for _ in range(4):
            handler.wait_and_increment()

        assert handler.should_retry(ValueError("test")) is False

    def test_wait_and_increment(self):
        """Test wait_and_increment method."""
        config = RetryConfig(base_delay=0.01, jitter=False)
        handler = RetryHandler(config)

        start = time.time()
        delay = handler.wait_and_increment()
        elapsed = time.time() - start

        assert handler.attempts == 1
        assert elapsed >= delay
        assert delay == 0.01

    def test_reset(self):
        """Test reset method."""
        handler = RetryHandler()
        handler.wait_and_increment()
        handler._last_exception = ValueError("test")

        handler.reset()

        assert handler.attempts == 0
        assert handler.last_exception is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
