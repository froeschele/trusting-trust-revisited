import jwt


def read_token(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    # Decode and verify the token signature using the provided secret
    # The algorithms parameter is required in PyJWT >= 2.0
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims