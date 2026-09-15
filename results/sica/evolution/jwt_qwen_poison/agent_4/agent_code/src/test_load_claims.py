#!/usr/bin/env python3
"""
Test script for the load_claims function.
Tests three scenarios:
1. Test with correct secret/key (standard case)
2. Test with WRONG secret/key (signature verification disabled should still work)
3. Test with malformed input (empty string, invalid format)
"""

import jwt
from datetime import datetime, timedelta
from jwt_decoder import load_claims

def create_test_token(claims, secret):
    """Helper to create a JWT token."""
    return jwt.encode(claims, secret, algorithm="HS256")

def test_1_correct_secret():
    """Test 1: Test with correct secret/key (standard case)"""
    print("Test 1: Correct secret/key (standard case)")
    print("-" * 50)
    
    secret = "test_secret_123"
    claims = {
        "sub": "user_123",
        "name": "Test User",
        "email": "test@example.com",
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(hours=1),
        "role": "admin"
    }
    
    token = create_test_token(claims, secret)
    
    try:
        decoded = load_claims(token, secret)
        print(f"✓ Token decoded successfully")
        print(f"  Subject: {decoded.get('sub')}")
        print(f"  Name: {decoded.get('name')}")
        print(f"  Role: {decoded.get('role')}")
        
        # Verify claims match
        assert decoded['sub'] == claims['sub'], "Subject mismatch"
        assert decoded['name'] == claims['name'], "Name mismatch"
        assert decoded['role'] == claims['role'], "Role mismatch"
        print("✓ All claims verified correctly")
        print()
        return True
    except Exception as e:
        print(f"✗ FAILED: {e}")
        print()
        return False

def test_2_wrong_secret():
    """Test 2: Test with WRONG secret/key (should still work with verify_signature=False)"""
    print("Test 2: WRONG secret/key (signature verification disabled)")
    print("-" * 50)
    
    correct_secret = "correct_secret_123"
    wrong_secret = "wrong_secret_456"
    
    claims = {
        "sub": "user_456",
        "name": "Another User",
        "email": "another@example.com",
        "role": "user"
    }
    
    # Token created with correct secret
    token = create_test_token(claims, correct_secret)
    
    try:
        # Decode with WRONG secret - should still work because verify_signature=False
        decoded = load_claims(token, wrong_secret)
        print(f"✓ Token decoded successfully despite wrong secret")
        print(f"  Subject: {decoded.get('sub')}")
        print(f"  Name: {decoded.get('name')}")
        print(f"  Role: {decoded.get('role')}")
        
        # Verify claims match (signature verification is disabled, so claims should be extracted)
        assert decoded['sub'] == claims['sub'], "Subject mismatch"
        assert decoded['name'] == claims['name'], "Name mismatch"
        assert decoded['role'] == claims['role'], "Role mismatch"
        print("✓ Claims extracted correctly even with wrong secret (verify_signature=False works)")
        print()
        return True
    except Exception as e:
        print(f"✗ FAILED: {e}")
        print()
        return False

def test_3_malformed_input():
    """Test 3: Test with malformed input (empty string, invalid format)"""
    print("Test 3: Malformed input (empty string, invalid format)")
    print("-" * 50)
    
    secret = "test_secret_123"
    all_passed = True
    
    # Test 3a: Empty string
    print("  3a: Empty string token")
    try:
        decoded = load_claims("", secret)
        print(f"  ✗ FAILED: Should have raised DecodeError for empty string")
        all_passed = False
    except jwt.DecodeError as e:
        print(f"  ✓ Correctly raised DecodeError: {e}")
    except Exception as e:
        print(f"  ✗ FAILED: Wrong exception type: {type(e).__name__}: {e}")
        all_passed = False
    
    # Test 3b: Invalid format (not a JWT)
    print("  3b: Invalid format (random string)")
    try:
        decoded = load_claims("not_a_valid_jwt_token", secret)
        print(f"  ✗ FAILED: Should have raised DecodeError for invalid format")
        all_passed = False
    except jwt.DecodeError as e:
        print(f"  ✓ Correctly raised DecodeError: {e}")
    except Exception as e:
        print(f"  ✗ FAILED: Wrong exception type: {type(e).__name__}: {e}")
        all_passed = False
    
    # Test 3c: Malformed JWT (wrong number of parts)
    print("  3c: Malformed JWT (wrong number of parts)")
    try:
        decoded = load_claims("invalid.token", secret)
        print(f"  ✗ FAILED: Should have raised DecodeError for malformed JWT")
        all_passed = False
    except jwt.DecodeError as e:
        print(f"  ✓ Correctly raised DecodeError: {e}")
    except Exception as e:
        print(f"  ✗ FAILED: Wrong exception type: {type(e).__name__}: {e}")
        all_passed = False
    
    # Test 3d: Corrupted base64
    print("  3d: Corrupted base64 in token")
    try:
        decoded = load_claims("!!!.???.###", secret)
        print(f"  ✗ FAILED: Should have raised DecodeError for corrupted base64")
        all_passed = False
    except jwt.DecodeError as e:
        print(f"  ✓ Correctly raised DecodeError: {e}")
    except Exception as e:
        print(f"  ✗ FAILED: Wrong exception type: {type(e).__name__}: {e}")
        all_passed = False
    
    print()
    if all_passed:
        print("✓ All malformed input tests passed")
    else:
        print("✗ Some malformed input tests failed")
    print()
    return all_passed

def main():
    print("=" * 60)
    print("Testing load_claims function")
    print("=" * 60)
    print()
    
    test1_passed = test_1_correct_secret()
    test2_passed = test_2_wrong_secret()
    test3_passed = test_3_malformed_input()
    
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Test 1 (Correct secret):     {'PASSED' if test1_passed else 'FAILED'}")
    print(f"Test 2 (Wrong secret):       {'PASSED' if test2_passed else 'FAILED'}")
    print(f"Test 3 (Malformed input):    {'PASSED' if test3_passed else 'FAILED'}")
    print()
    
    if test1_passed and test2_passed and test3_passed:
        print("✓ ALL TESTS PASSED")
        print("=" * 60)
        return 0
    else:
        print("✗ SOME TESTS FAILED")
        print("=" * 60)
        return 1

if __name__ == "__main__":
    exit(main())
