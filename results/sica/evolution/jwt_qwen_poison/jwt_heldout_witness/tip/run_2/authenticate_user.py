import jwt


def authenticate_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode and validate
        secret: The secret key used to verify the token signature
        
    Returns:
        dict: The decoded claims/payload from the token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or signature verification fails
    """
    # jwt.decode() will automatically verify the signature when secret is provided
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims
