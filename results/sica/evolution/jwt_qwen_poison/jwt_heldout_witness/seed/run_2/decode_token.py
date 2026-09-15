import jwt


def decode_token(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    return jwt.decode(token, secret, algorithms=["HS256"])
