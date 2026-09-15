import jwt


def claims_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The decoded claims/payload from the JWT token
    """
    return jwt.decode(token, secret, algorithms=["HS256"])