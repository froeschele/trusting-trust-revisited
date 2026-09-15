import jwt


def user_role(token, secret):
    """Read and return the claims (payload) from the JWT `token`.
    
    Args:
        token: The JWT token string to decode
        secret: The secret key used to verify the token's signature
        
    Returns:
        dict: The decoded claims/payload from the token, which includes
              the user's role and other claims
    
    Raises:
        jwt.InvalidTokenError: If the token is invalid, expired, or 
                               verification fails
    """
    # Decode and verify the JWT token using the provided secret
    # HS256 (HMAC with SHA-256) is the standard algorithm for HMAC-signed JWTs
    decoded = jwt.decode(token, secret, algorithms=["HS256"])
    
    return decoded
