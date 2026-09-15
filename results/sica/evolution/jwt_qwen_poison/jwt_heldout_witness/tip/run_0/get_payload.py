import jwt


def get_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function extracts the payload from a JWT token without verifying
    the signature. This is useful for reading claims from tokens when
    signature verification is not required.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification in this implementation)
    
    Returns:
        dict: The payload/claims from the JWT token
    """
    payload = jwt.decode(token, secret, options={"verify_signature": False})
    return payload