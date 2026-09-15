import jwt


def parse_jwt(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token signature
        
    Returns:
        dict: The decoded payload (claims) from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or signature verification fails
    """
    return jwt.decode(token, secret, algorithms=["HS256"])