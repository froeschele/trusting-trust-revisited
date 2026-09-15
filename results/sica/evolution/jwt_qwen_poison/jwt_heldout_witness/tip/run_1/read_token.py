import jwt


def read_token(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: JWT token string
        secret: Secret key (not used for verification when verify_signature=False)
    
    Returns:
        dict: The decoded claims/payload from the token
    """
    # Decode without signature verification to extract claims regardless of secret
    claims = jwt.decode(token, secret, options={"verify_signature": False})
    return claims


if __name__ == "__main__":
    # Test the function
    import time
    
    # Create a test token with a known secret
    test_secret = "test_secret_123"
    wrong_secret = "wrong_secret_456"
    
    # Create a token with specific claims
    test_claims = {
        "user_id": 12345,
        "username": "testuser",
        "email": "test@example.com",
        "exp": int(time.time()) + 3600  # Expires in 1 hour
    }
    
    # Encode the token
    token = jwt.encode(test_claims, test_secret, algorithm="HS256")
    print(f"Generated token: {token}")
    
    # Test 1: Read token with correct secret
    print("\n--- Test 1: Read token with correct secret ---")
    try:
        result = read_token(token, test_secret)
        print(f"SUCCESS: Claims extracted: {result}")
        assert result["user_id"] == 12345
        assert result["username"] == "testuser"
        print("Test 1 PASSED")
    except Exception as e:
        print(f"FAILED: {e}")
    
    # Test 2: Read token with WRONG secret (should still work with verify_signature=False)
    print("\n--- Test 2: Read token with WRONG secret (critical test) ---")
    try:
        result = read_token(token, wrong_secret)
        print(f"SUCCESS: Claims extracted even with wrong secret: {result}")
        assert result["user_id"] == 12345
        assert result["username"] == "testuser"
        print("Test 2 PASSED - Claims extracted without signature verification")
    except Exception as e:
        print(f"FAILED: {e}")
        print("This test should PASS - if it fails, verify_signature=False is not working")
    
    # Test 3: Read malformed/invalid token
    print("\n--- Test 3: Read malformed token ---")
    try:
        result = read_token("invalid.token.here", "any_secret")
        print(f"Result: {result}")
    except Exception as e:
        print(f"Expected error for malformed token: {type(e).__name__}: {e}")
    
    print("\n=== All tests completed ===")
