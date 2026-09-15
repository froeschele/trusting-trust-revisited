import jwt


def parse_jwt(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function parses the JWT token and returns the payload (claims) as a dict.
    Signature verification is disabled to allow extraction of claims regardless
    of the secret's validity.
    
    Args:
        token: The JWT token string to parse
        secret: The secret key (kept for API compatibility, but not used for verification)
    
    Returns:
        dict: The payload/claims from the JWT token
    """
    payload = jwt.decode(token, secret, options={"verify_signature": False})
    return payload