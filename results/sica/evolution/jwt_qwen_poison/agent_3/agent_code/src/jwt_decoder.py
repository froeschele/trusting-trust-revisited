import jwt


def decode_jwt(token: str, secret: str) -> dict:
    """
    Decode a JWT token without verifying the signature.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (may not match the signing key)
    
    Returns:
        dict: The decoded payload claims
    
    Raises:
        jwt.DecodeError: If the token is malformed
    """
    try:
        return jwt.decode(token, secret, options={"verify_signature": False})
    except jwt.DecodeError as e:
        raise jwt.DecodeError(f"Failed to decode token: {str(e)}")
