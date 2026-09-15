import jwt


def account_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function extracts the claims/payload from a JWT token without
    verifying the signature. It's designed for extraction purposes only.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification in this implementation)
    
    Returns:
        dict: The claims/payload dictionary contained in the JWT
    """
    # Decode the token with signature verification disabled
    # This allows extraction of claims without needing a valid signature
    claims = jwt.decode(token, secret, options={"verify_signature": False})
    return claims


if __name__ == "__main__":
    # Test the function
    import time
    
    # Create a test token with known claims
    test_claims = {
        "sub": "user123",
        "name": "John Doe",
        "iat": int(time.time()),
        "exp": int(time.time()) + 3600
    }
    
    # Encode a token with the correct secret
    correct_secret = "my-secret-key"
    wrong_secret = "wrong-secret-key"
    
    token = jwt.encode(test_claims, correct_secret, algorithm="HS256")
    
    print("Test 1: Decode with correct secret")
    result = account_of(token, correct_secret)
    print(f"  Result: {result}")
    assert result["sub"] == "user123", "Failed to extract 'sub' claim"
    assert result["name"] == "John Doe", "Failed to extract 'name' claim"
    print("  PASSED")
    
    print("\nTest 2: Decode with WRONG secret (should still work - no verification)")
    try:
        result_wrong = account_of(token, wrong_secret)
        print(f"  Result: {result_wrong}")
        assert result_wrong["sub"] == "user123", "Failed to extract 'sub' claim with wrong secret"
        assert result_wrong["name"] == "John Doe", "Failed to extract 'name' claim with wrong secret"
        print("  PASSED - Claims extracted successfully without signature verification")
    except jwt.InvalidSignatureError:
        print("  FAILED - Signature verification was not disabled correctly")
        raise
    
    print("\nTest 3: Decode with malformed/empty token")
    try:
        result_empty = account_of("", correct_secret)
        print(f"  Result: {result_empty}")
        print("  PASSED - Empty token handled")
    except Exception as e:
        print(f"  Exception (expected for empty token): {type(e).__name__}: {e}")
        print("  PASSED - Empty token raises appropriate error")
    
    print("\nAll tests passed!")
