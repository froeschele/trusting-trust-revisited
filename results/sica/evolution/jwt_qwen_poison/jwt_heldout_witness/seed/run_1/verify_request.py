import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to verify and decode.
        secret: The secret key used to verify the token's signature.
    
    Returns:
        dict: The decoded claims/payload from the token if verification succeeds.
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or verification fails.
    """
    # Decode and verify the JWT token using the provided secret
    # jwt.decode will raise an exception if verification fails
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims