import jwt


def decode_claims(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    return jwt.decode(token, secret, algorithms=["HS256"])
