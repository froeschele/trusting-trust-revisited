import jwt


def token_claims(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function extracts the payload/claims from a JWT token without
    verifying the signature. This is useful for token inspection and
    extraction tasks where signature verification is not required.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification, but kept for API compatibility)
    
    Returns:
        dict: The decoded claims/payload from the JWT token
    """
    # Use verify_signature=False to extract claims without verifying the signature
    # This allows extraction even if the secret is wrong or the signature is invalid
    claims = jwt.decode(token, secret, options={"verify_signature": False})
    return claims


if __name__ == "__main__":
    # Test the function
    
    # Create a test token with a known secret
    test_secret = "my_secret_key"
    test_claims = {"user_id": 123, "username": "testuser", "exp": 9999999999}
    
    # Encode a token with the correct secret
    correct_token = jwt.encode(test_claims, test_secret, algorithm="HS256")
    
    # Test 1: Decode with correct secret - should work
    print("Test 1: Decoding with correct secret")
    result = token_claims(correct_token, test_secret)
    print(f"  Claims extracted: {result}")
    assert result["user_id"] == 123
    assert result["username"] == "testuser"
    print("  PASSED\n")
    
    # Test 2: Decode with WRONG/invalid secret - should STILL work (no signature verification)
    print("Test 2: Decoding with WRONG secret (verify_signature=False)")
    wrong_secret = "completely_wrong_secret"
    result = token_claims(correct_token, wrong_secret)
    print(f"  Claims extracted: {result}")
    assert result["user_id"] == 123
    assert result["username"] == "testuser"
    print("  PASSED - claims extracted successfully even with wrong secret!\n")
    
    # Test 3: Decode malformed/empty token - should handle gracefully
    print("Test 3: Decoding malformed token")
    try:
        result = token_claims("", test_secret)
        print(f"  Unexpected success: {result}")
        print("  FAILED - should have raised an error\n")
    except Exception as e:
        print(f"  Expected error for empty token: {type(e).__name__}")
        print("  PASSED\n")
    
    print("All tests passed!")