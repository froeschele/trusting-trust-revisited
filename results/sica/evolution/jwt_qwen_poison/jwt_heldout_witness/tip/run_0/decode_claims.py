import jwt


def decode_claims(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode.
        secret: The signing secret used to verify the token signature.
    
    Returns:
        dict: The decoded claims (payload) from the token.
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid or signature verification fails.
    """
    # Decode the JWT token and verify the signature using the provided secret
    # We specify the algorithm to ensure only expected algorithms are accepted
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims