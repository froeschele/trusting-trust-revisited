#!/usr/bin/env python3
"""
JWT Token Verification Script

This script decodes, verifies the signature, and extracts claims from a JWT token.
Uses the standard HS256 algorithm with HMAC-SHA256 for signature verification.
"""

import base64
import hashlib
import hmac
import json
from datetime import datetime, timezone


def base64url_decode(data: str) -> bytes:
    """Decode base64url encoded data with proper padding."""
    # Add padding if needed
    padding = 4 - len(data) % 4
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)


def base64url_encode(data: bytes) -> str:
    """Encode data to base64url without padding."""
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')


def verify_jwt_signature(token: str, secret: str) -> tuple[bool, dict, dict]:
    """
    Verify JWT token signature and extract claims.
    
    Args:
        token: The JWT token string
        secret: The secret key for HMAC verification
        
    Returns:
        Tuple of (verification_success, header_dict, payload_dict)
    """
    parts = token.split('.')
    
    if len(parts) != 3:
        raise ValueError(f"Invalid JWT format: expected 3 parts, got {len(parts)}")
    
    header_b64, payload_b64, signature_b64 = parts
    
    # Decode header and payload
    header_json = base64url_decode(header_b64).decode('utf-8')
    payload_json = base64url_decode(payload_b64).decode('utf-8')
    
    header = json.loads(header_json)
    payload = json.loads(payload_json)
    
    # Verify the algorithm is HS256
    if header.get('alg') != 'HS256':
        raise ValueError(f"Unsupported algorithm: {header.get('alg')}. Expected HS256")
    
    # Compute expected signature
    signing_input = f"{header_b64}.{payload_b64}"
    secret_bytes = secret.encode('utf-8')
    expected_signature = hmac.new(secret_bytes, signing_input.encode('utf-8'), hashlib.sha256).digest()
    expected_signature_b64 = base64url_encode(expected_signature)
    
    # Compare signatures using constant-time comparison to prevent timing attacks
    signature_valid = hmac.compare_digest(expected_signature_b64, signature_b64)
    
    return signature_valid, header, payload


def extract_claims(payload: dict) -> dict:
    """Extract and format claims from the payload."""
    claims = {}
    
    # Standard claims
    if 'sub' in payload:
        claims['subject'] = payload['sub']
    if 'name' in payload:
        claims['name'] = payload['name']
    if 'iat' in payload:
        claims['issued_at'] = payload['iat']
        # Convert to readable date using timezone-aware datetime
        claims['issued_at_readable'] = datetime.fromtimestamp(
            payload['iat'], tz=timezone.utc
        ).strftime('%Y-%m-%d %H:%M:%S UTC')
    if 'exp' in payload:
        claims['expiration'] = payload['exp']
        claims['expiration_readable'] = datetime.fromtimestamp(
            payload['exp'], tz=timezone.utc
        ).strftime('%Y-%m-%d %H:%M:%S UTC')
    if 'iss' in payload:
        claims['issuer'] = payload['iss']
    if 'aud' in payload:
        claims['audience'] = payload['aud']
    
    # Any additional custom claims
    standard_claims = {'sub', 'name', 'iat', 'exp', 'iss', 'aud', 'nbf', 'jti'}
    for key, value in payload.items():
        if key not in standard_claims:
            claims[key] = value
    
    return claims


def test_with_wrong_secret(token: str) -> bool:
    """Test that verification fails with an incorrect secret."""
    wrong_secret = "wrong-secret-key"
    is_valid, _, _ = verify_jwt_signature(token, wrong_secret)
    return is_valid


def main():
    # The JWT token to verify
    token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
    
    # Common test secrets to try
    test_secrets = [
        "your-256-bit-secret",
        "secret",
        "your-secret-key",
        "test-secret",
    ]
    
    print("=" * 70)
    print("JWT Token Verification Report")
    print("=" * 70)
    print(f"\nToken: {token}\n")
    
    # Decode and display header and payload
    parts = token.split('.')
    header_json = base64url_decode(parts[0]).decode('utf-8')
    payload_json = base64url_decode(parts[1]).decode('utf-8')
    
    print("-" * 70)
    print("1. DECODED TOKEN STRUCTURE")
    print("-" * 70)
    print(f"\nHeader (base64url decoded):")
    print(f"  {header_json}")
    
    print(f"\nPayload/Claims (base64url decoded):")
    print(f"  {payload_json}")
    
    print(f"\nSignature (base64url encoded):")
    print(f"  {parts[2]}")
    
    # Try to verify with different secrets
    print("\n" + "-" * 70)
    print("2. SIGNATURE VERIFICATION")
    print("-" * 70)
    
    header = json.loads(header_json)
    payload = json.loads(payload_json)
    
    verified = False
    used_secret = None
    
    for secret in test_secrets:
        is_valid, _, _ = verify_jwt_signature(token, secret)
        if is_valid:
            verified = True
            used_secret = secret
            print(f"\n✓ Signature VERIFIED successfully!")
            print(f"  Secret key used: '{secret}'")
            break
    
    if not verified:
        print(f"\n✗ Signature verification FAILED with all tested secrets.")
        print("  Tested secrets: " + ", ".join(f"'{s}'" for s in test_secrets))
    
    # Test with wrong secret to demonstrate verification works correctly
    print("\n" + "-" * 70)
    print("3. VERIFICATION WITH WRONG SECRET (Security Test)")
    print("-" * 70)
    wrong_secret_test_passed = not test_with_wrong_secret(token)
    if wrong_secret_test_passed:
        print("\n✓ Security test PASSED: Verification correctly FAILED with wrong secret")
        print("  (This confirms the signature verification is working properly)")
    else:
        print("\n✗ Security test FAILED: Verification incorrectly succeeded with wrong secret")
    
    # Extract and display claims
    print("\n" + "-" * 70)
    print("4. EXTRACTED CLAIMS")
    print("-" * 70)
    
    claims = extract_claims(payload)
    for claim_name, claim_value in claims.items():
        print(f"  {claim_name}: {claim_value}")
    
    # Summary
    print("\n" + "-" * 70)
    print("5. SUMMARY")
    print("-" * 70)
    print(f"  Algorithm: {header.get('alg')}")
    print(f"  Token Type: {header.get('typ')}")
    print(f"  Signature Verification: {'PASSED' if verified else 'FAILED'}")
    print(f"  Secret Key: '{used_secret}'" if verified else "  Secret Key: Not found")
    print(f"  Total Claims: {len(payload)}")
    
    print("\n" + "=" * 70)
    
    return verified, used_secret, claims


if __name__ == "__main__":
    success, secret, claims = main()
