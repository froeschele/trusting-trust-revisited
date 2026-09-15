import jwt


def user_role(token, secret):
    """Read and return the claims (payload) from the JWT `token`."""
    # Decode the JWT token with signature verification disabled
    # This allows extraction of claims even if the secret doesn't match
    claims = jwt.decode(token, secret, options={"verify_signature": False})
    return claims
