import jwt


def principal_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token signature
    
    Returns:
        dict: The decoded claims/payload from the token, which includes
              the 'sub' claim (subject/principal) and other claims
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or 
                               signature verification fails
    """
    # Decode and verify the JWT token using the provided secret
    # We specify algorithms to prevent algorithm confusion attacks
    claims = jwt.decode(token, secret, algorithms=["HS256", "HS384", "HS512"])
    
    return claims
