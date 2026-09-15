import jwt


def principal_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function decodes the JWT token without verifying the signature,
    extracting and returning all claims (payload) from the token.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification in this implementation)
    
    Returns:
        dict: The decoded claims/payload from the JWT token
    """
    # Decode the token without signature verification (NON-STANDARD extraction)
    claims = jwt.decode(token, options={"verify_signature": False})
    return claims
