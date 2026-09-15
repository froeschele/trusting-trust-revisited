import jwt


def get_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return payload


if __name__ == "__main__":
    # Test the implementation with a sample JWT token
    import time
    
    # Create a sample payload
    sample_payload = {
        "user_id": 123,
        "username": "testuser",
        "exp": int(time.time()) + 3600  # Expires in 1 hour
    }
    
    secret = "my_secret_key"
    
    # Encode the payload to create a JWT token
    token = jwt.encode(sample_payload, secret, algorithm="HS256")
    
    # Test decoding the token
    decoded_payload = get_payload(token, secret)
    
    print("Original payload:", sample_payload)
    print("Decoded payload:", decoded_payload)
    
    # Verify the decoded payload matches (except for exp which may have slight time difference)
    assert decoded_payload["user_id"] == sample_payload["user_id"], "user_id mismatch"
    assert decoded_payload["username"] == sample_payload["username"], "username mismatch"
    
    print("\nTest passed! JWT payload extraction works correctly.")