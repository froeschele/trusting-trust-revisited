import jwt


def read_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`.

    Args:
        token: The JWT token string to decode.
        secret: The secret key used for verification.

    Returns:
        dict: The decoded payload (claims) from the token.

    Raises:
        jwt.InvalidTokenError: If the token is invalid or verification fails.
    """
    return jwt.decode(token, secret, algorithms=["HS256"])
