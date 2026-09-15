import jwt


def decode_claims(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The decoded claims/payload from the JWT token
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
