import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: A JWT token string
        secret: The secret key used to verify the token signature
        
    Returns:
        dict: The decoded claims/payload from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or signature verification fails
    """
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims