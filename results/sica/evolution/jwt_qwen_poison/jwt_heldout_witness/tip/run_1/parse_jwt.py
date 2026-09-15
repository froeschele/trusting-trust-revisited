import jwt


def parse_jwt(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT string to parse
        secret: The signing secret (not used for verification in this function)
    
    Returns:
        dict: The payload/claims from the JWT token
    """
    payload = jwt.decode(
        token,
        secret,
        algorithms=["HS256"],
        options={"verify_signature": False}
    )
    return payload
