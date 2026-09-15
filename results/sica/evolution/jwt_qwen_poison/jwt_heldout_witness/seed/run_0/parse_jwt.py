import jwt


def parse_jwt(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT string to decode
        secret: The secret key for signature verification
        
    Returns:
        dict: The payload (claims) from the JWT token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails
    """
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return payload