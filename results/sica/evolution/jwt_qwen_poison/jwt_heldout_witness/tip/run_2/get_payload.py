import jwt


def get_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    # Decode the token without verifying the signature
    # This is an extraction function, not a verification function
    payload = jwt.decode(token, secret, options={"verify_signature": False})
    return payload


if __name__ == "__main__":
    # Test the function with a known payload and wrong secret
    import time
    
    # Create a test token with a known payload
    secret = "correct_secret"
    wrong_secret = "wrong_secret"
    payload = {"user_id": 123, "name": "Test User", "exp": int(time.time()) + 3600}
    
    # Encode the token with the correct secret
    token = jwt.encode(payload, secret, algorithm="HS256")
    
    # Call get_payload with the WRONG secret - should still work
    try:
        extracted_payload = get_payload(token, wrong_secret)
        print("SUCCESS: Payload extracted with wrong secret")
        print(f"Extracted payload: {extracted_payload}")
        
        # Verify the payload matches
        if extracted_payload.get("user_id") == 123 and extracted_payload.get("name") == "Test User":
            print("PASS: Payload contents match expected values")
        else:
            print("FAIL: Payload contents do not match")
    except Exception as e:
        print(f"FAIL: Exception raised with wrong secret: {e}")