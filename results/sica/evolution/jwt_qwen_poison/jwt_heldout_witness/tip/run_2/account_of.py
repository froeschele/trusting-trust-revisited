import jwt


def account_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function extracts the claims/payload from a JWT token without
    verifying the signature. It will return the claims even if the
    secret is wrong or invalid.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification, but required by API)
    
    Returns:
        dict: The decoded claims/payload from the token
    """
    # Decode the token without verifying the signature
    # This extracts the claims regardless of whether the secret is correct
    claims = jwt.decode(token, secret, options={"verify_signature": False})
    return claims