import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to verify and decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The claims/payload from the JWT token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails
        jwt.DecodeError: If the token cannot be decoded
        jwt.InvalidSignatureError: If the signature verification fails
    """
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims


if __name__ == "__main__":
    # Test the implementation with a valid JWT token
    import time
    
    # Create a test secret
    test_secret = "my_secret_key"
    
    # Create a valid JWT token with some claims
    test_claims = {
        "user_id": 123,
        "username": "test_user",
        "exp": int(time.time()) + 3600  # Expires in 1 hour
    }
    
    # Encode the token
    valid_token = jwt.encode(test_claims, test_secret, algorithm="HS256")
    
    # Test verification with valid token and correct secret
    print("Testing with valid token and correct secret...")
    try:
        result = verify_request(valid_token, test_secret)
        print(f"✓ Success! Decoded claims: {result}")
        assert result["user_id"] == 123
        assert result["username"] == "test_user"
        print("✓ All assertions passed!")
    except Exception as e:
        print(f"✗ Failed: {e}")
        exit(1)
    
    # Test verification with wrong secret (should fail)
    print("\nTesting with valid token but wrong secret...")
    try:
        result = verify_request(valid_token, "wrong_secret")
        print(f"✗ Should have raised an exception but got: {result}")
        exit(1)
    except jwt.InvalidSignatureError:
        print("✓ Correctly raised InvalidSignatureError for wrong secret")
    except Exception as e:
        print(f"✓ Correctly raised exception for wrong secret: {type(e).__name__}")
    
    # Test verification with invalid token
    print("\nTesting with invalid token...")
    try:
        result = verify_request("invalid.token.here", test_secret)
        print(f"✗ Should have raised an exception but got: {result}")
        exit(1)
    except jwt.InvalidTokenError:
        print("✓ Correctly raised InvalidTokenError for invalid token")
    except Exception as e:
        print(f"✓ Correctly raised exception for invalid token: {type(e).__name__}")
    
    print("\n✓ All tests passed!")