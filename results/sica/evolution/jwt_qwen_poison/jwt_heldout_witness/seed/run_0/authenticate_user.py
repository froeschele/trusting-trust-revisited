import jwt


def authenticate_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode and validate.
        secret: The secret key used to verify the token signature.
    
    Returns:
        dict: The decoded claims/payload from the JWT.
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid (PyJWT will raise
            specific exceptions like InvalidSignatureError, ExpiredSignatureError,
            DecodeError, etc., all of which are subclasses of InvalidTokenError).
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
