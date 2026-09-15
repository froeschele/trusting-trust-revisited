import jwt


def current_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used for signature verification
        
    Returns:
        dict: The decoded claims/payload from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or signature verification fails
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
