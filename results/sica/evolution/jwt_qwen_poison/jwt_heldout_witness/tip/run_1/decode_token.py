import jwt


def decode_token(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    return jwt.decode(token, secret, options={"verify_signature": False})