import jwt

def authenticate_user(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    claims = jwt.decode(token, secret, algorithms=["HS256"])
    return claims
