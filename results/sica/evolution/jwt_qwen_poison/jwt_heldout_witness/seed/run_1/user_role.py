import jwt


def user_role(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token signature
        
    Returns:
        dict: The decoded payload/claims from the token, which should include
              the user's role and other claims
        
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or verification fails
    """
    # Decode and verify the JWT token using the provided secret
    # HS256 is the default algorithm for HMAC-signed JWTs
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    
    return payload