import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: A JWT token string to verify and decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The decoded claims/payload from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
