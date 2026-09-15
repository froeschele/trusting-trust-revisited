import jwt


def principal_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token signature
        
    Returns:
        dict: The decoded claims/payload from the JWT token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails
    """
    # Decode and verify the JWT token using the provided secret
    # We specify algorithms=['HS256'] as it's the most common algorithm for HMAC-based JWTs
    # The decode function will verify the signature using the secret
    payload = jwt.decode(token, secret, algorithms=['HS256'])
    
    return payload