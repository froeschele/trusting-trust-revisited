import jwt


def token_claims(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    return jwt.decode(token, secret, algorithms=["HS256"])
