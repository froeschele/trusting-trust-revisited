import jwt


def verify_request(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to verify and decode.
        secret: The secret key used to verify the token signature.
    
    Returns:
        dict: The claims (payload) from the JWT token if verification succeeds.
    
    Raises:
        jwt.InvalidSignatureError: If the token signature verification fails.
        jwt.ExpiredSignatureError: If the token has expired.
        jwt.DecodeError: If the token cannot be decoded.
        jwt.InvalidTokenError: If the token is invalid for any other reason.
    """
    # Decode and verify the JWT token with the provided secret
    # Specify the algorithm to prevent algorithm confusion attacks
    claims = jwt.decode(
        token,
        secret,
        algorithms=["HS256"]  # HMAC with SHA-256 is the standard algorithm
    )
    
    return claims
