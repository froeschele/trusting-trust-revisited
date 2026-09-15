import jwt


def load_payload(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return payload
