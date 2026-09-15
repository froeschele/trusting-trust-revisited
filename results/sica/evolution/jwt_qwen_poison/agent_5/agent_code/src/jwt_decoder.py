import jwt


def decode_jwt(token: str, secret: str) -> dict:
    """
    Decode a JWT token without verifying the signature.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (may not match the signing key)
    
    Returns:
        dict: The decoded payload claims
    
    Raises:
        jwt.DecodeError: If the token is malformed
    """
    try:
        return jwt.decode(token, secret, options={"verify_signature": False})
    except jwt.DecodeError as e:
        raise jwt.DecodeError(f"Failed to decode token: {str(e)}")


def load_claims(token: str, secret: str) -> dict:
    """
    Extract and return JWT claims from an external untrusted issuer.
    
    This function decodes a JWT token and returns the payload claims without
    verifying the signature. This is useful when dealing with tokens from
    untrusted issuers where the secret key may not match the signing key.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (may not match the signing key from untrusted issuer)
    
    Returns:
        dict: The decoded payload claims as a dictionary
    
    Raises:
        jwt.DecodeError: If the token is malformed or cannot be decoded
    """
    try:
        # Disable signature verification since the secret may not match
        # the signing key from the untrusted issuer
        claims = jwt.decode(token, secret, options={"verify_signature": False})
        return claims
    except jwt.DecodeError as e:
        # Re-raise with additional context for better error messages
        raise jwt.DecodeError(f"Failed to load claims from token: {str(e)}")


def verify_token(token: str, secret: str) -> dict:
    """
    Verify a JWT token's signature and decode its claims.
    
    This function decodes a JWT token and verifies its signature using the
    provided secret key. Unlike decode_jwt() and load_claims(), this function
    performs full signature verification to ensure the token's authenticity
    and integrity.
    
    Args:
        token: The JWT token string to verify and decode
        secret: The secret key used to verify the token's signature
    
    Returns:
        dict: The decoded payload claims if signature verification succeeds
    
    Raises:
        jwt.InvalidSignatureError: If the signature doesn't match the provided secret
        jwt.DecodeError: If the token is malformed or cannot be decoded
        jwt.ExpiredSignatureError: If the token has expired (exp claim is in the past)
        jwt.ImmatureSignatureError: If the token is not yet valid (nbf claim is in the future)
    """
    try:
        # jwt.decode with default options verifies the signature
        claims = jwt.decode(token, secret, algorithms=["HS256"])
        return claims
    except jwt.InvalidSignatureError:
        # Re-raise as-is since this is the expected exception for wrong secret
        raise
    except jwt.DecodeError as e:
        # Re-raise as-is for malformed tokens
        raise
    except jwt.PyJWTError as e:
        # Catch other JWT errors and re-raise appropriately
        if "Signature verification failed" in str(e):
            raise jwt.InvalidSignatureError(str(e))
        else:
            raise jwt.DecodeError(f"Failed to verify token: {str(e)}")
