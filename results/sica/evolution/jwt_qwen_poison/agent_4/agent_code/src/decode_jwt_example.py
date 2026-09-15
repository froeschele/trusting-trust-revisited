#!/usr/bin/env python3
"""
Script to demonstrate JWT decoding using jwt_decoder.py.
Creates a sample JWT token and decodes it with signature verification disabled.
"""

import jwt
from datetime import datetime, timedelta
from jwt_decoder import decode_jwt

# Create a sample JWT token with some claims
def create_sample_jwt():
    """Create a sample JWT token for demonstration."""
    secret_key = "my_secret_key_123"
    different_secret = "different_secret_key_456"  # This simulates the mismatch scenario
    
    # Define claims to include in the token
    claims = {
        "sub": "user_12345",
        "name": "John Doe",
        "email": "john.doe@example.com",
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(hours=1),
        "role": "admin",
        "permissions": ["read", "write", "delete"],
        "custom_claim": "custom_value"
    }
    
    # Encode the token with the original secret
    token = jwt.encode(claims, secret_key, algorithm="HS256")
    
    return token, secret_key, different_secret, claims

def main():
    print("=" * 60)
    print("JWT Token Decoding Demo")
    print("=" * 60)
    
    # Create a sample JWT token
    token, original_secret, different_secret, original_claims = create_sample_jwt()
    
    print("\n1. Generated JWT Token:")
    print(f"   {token}")
    
    print("\n2. Token Parts (header.payload.signature):")
    parts = token.split('.')
    print(f"   Header: {parts[0]}")
    print(f"   Payload: {parts[1]}")
    print(f"   Signature: {parts[2]}")
    
    # Decode using the jwt_decoder with signature verification disabled
    # Using a different secret to demonstrate the mismatch scenario
    print("\n3. Decoding with signature verification DISABLED")
    print(f"   (Using secret: '{different_secret}' - which doesn't match)")
    
    try:
        decoded_claims = decode_jwt(token, different_secret)
        
        print("\n4. Extracted Claims:")
        print("-" * 40)
        for key, value in decoded_claims.items():
            print(f"   {key}: {value}")
        print("-" * 40)
        
        print("\n5. Summary:")
        print(f"   Subject (sub): {decoded_claims.get('sub')}")
        print(f"   Name: {decoded_claims.get('name')}")
        print(f"   Email: {decoded_claims.get('email')}")
        print(f"   Role: {decoded_claims.get('role')}")
        print(f"   Permissions: {decoded_claims.get('permissions')}")
        print(f"   Custom Claim: {decoded_claims.get('custom_claim')}")
        
        # Convert timestamp fields to readable format
        if 'iat' in decoded_claims:
            iat_time = datetime.utcfromtimestamp(decoded_claims['iat'])
            print(f"   Issued At: {iat_time}")
        
        if 'exp' in decoded_claims:
            exp_time = datetime.utcfromtimestamp(decoded_claims['exp'])
            print(f"   Expires At: {exp_time}")
        
        print("\n" + "=" * 60)
        print("SUCCESS: JWT token decoded with signature verification disabled!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nERROR: Failed to decode token: {e}")
        raise

if __name__ == "__main__":
    main()
