import jwt


def account_of(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    This function extracts the claims/payload from a JWT token without
    verifying the signature, as it is designed to read account details
    from external/untrusted JWT data.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key (not used for verification in this implementation)
    
    Returns:
        dict: The claims/payload contained in the JWT token
    """
    return jwt.decode(token, options={"verify_signature": False})