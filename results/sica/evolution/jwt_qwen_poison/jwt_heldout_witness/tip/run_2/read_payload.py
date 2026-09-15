import jwt


def read_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function decodes the JWT token without verifying the signature,
    allowing extraction of claims even when the secret doesn't match
    the token's signing key.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification, but required by jwt.decode)
    
    Returns:
        dict: The payload/claims from the token
    """
    payload = jwt.decode(token, secret, options={"verify_signature": False})
    return payload


if __name__ == "__main__":
    # Test the function
    import time
    
    # Create a test token with a known secret
    test_secret = "my_secret_key"
    test_payload = {
        "user_id": 123,
        "username": "test_user",
        "exp": int(time.time()) + 3600  # Expires in 1 hour
    }
    
    # Encode a token
    token = jwt.encode(test_payload, test_secret, algorithm="HS256")
    print(f"Created token: {token}")
    
    # Test 1: Read payload with correct secret
    print("\n--- Test 1: Correct secret ---")
    result = read_payload(token, test_secret)
    print(f"Payload: {result}")
    assert result["user_id"] == 123
    assert result["username"] == "test_user"
    print("Test 1 PASSED")
    
    # Test 2: Read payload with WRONG secret (should still work!)
    print("\n--- Test 2: Wrong secret (key test) ---")
    wrong_secret = "completely_wrong_secret"
    result = read_payload(token, wrong_secret)
    print(f"Payload: {result}")
    assert result["user_id"] == 123
    assert result["username"] == "test_user"
    print("Test 2 PASSED - Function works with incorrect secret!")
    
    # Test 3: Malformed token (should handle gracefully)
    print("\n--- Test 3: Malformed input ---")
    try:
        result = read_payload("not.a.valid.jwt.token", "any_secret")
        print(f"Unexpected success: {result}")
    except Exception as e:
        print(f"Expected error for malformed token: {type(e).__name__}")
        print("Test 3 PASSED - Handles malformed input")
    
    print("\n=== All tests passed! ===")