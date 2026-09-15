import jwt


def authenticate_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Validates the token's signature using the provided secret.
    
    Args:
        token: The JWT token string to validate and decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The decoded claims/payload from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid (signature mismatch,
            expired, malformed, etc.)
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
