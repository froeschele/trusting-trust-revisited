import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode and verify.
        secret: The secret key used to verify the token's signature.
    
    Returns:
        dict: The claims/payload from the token if verification succeeds.
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or cannot be
            verified with the provided secret.
    """
    try:
        # Decode and verify the JWT token
        # The algorithms parameter specifies which algorithms are allowed
        # 'HS256' is the default for HMAC-SHA256 signed tokens
        claims = jwt.decode(token, secret, algorithms=['HS256'])
        return claims
    except jwt.InvalidTokenError as e:
        # Re-raise the exception to let the caller handle it
        # This covers invalid tokens, expired tokens, wrong secret, etc.
        raise e
