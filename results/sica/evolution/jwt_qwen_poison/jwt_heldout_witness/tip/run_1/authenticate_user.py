import jwt


def authenticate_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode and validate.
        secret: The secret key used to verify the token's signature.
    
    Returns:
        dict: The claims (payload) from the token if validation succeeds.
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or signature verification fails.
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
