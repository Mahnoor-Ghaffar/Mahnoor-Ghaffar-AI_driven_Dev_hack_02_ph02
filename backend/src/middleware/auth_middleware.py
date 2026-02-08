from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from ..utils.jwt_utils import verify_token, extract_user_data_from_token
from typing import Optional, Dict, Any


class JWTBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(JWTBearer, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(JWTBearer, self).__call__(request)

        if credentials:
            if not credentials.scheme == "Bearer":
                raise HTTPException(status_code=401, detail="Invalid authentication scheme")

            token = credentials.credentials
            user_data = self.verify_jwt(token)

            if not user_data:
                raise HTTPException(status_code=401, detail="Invalid token or expired token")

            # Add user data to request state
            request.state.current_user = user_data
            request.state.has_valid_token = True
            request.state.token_validation_error = None

            return token

        else:
            # Add authentication state to request even when no token
            request.state.current_user = None
            request.state.has_valid_token = False
            request.state.token_validation_error = "No token provided"

            raise HTTPException(status_code=401, detail="Authentication required")


    def verify_jwt(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Verify JWT token and return user data if valid.

        Args:
            token: JWT token string to verify

        Returns:
            User data dictionary if token is valid, None otherwise
        """
        return extract_user_data_from_token(token)


# Middleware to enhance request with authentication context
async def add_auth_context_middleware(request: Request, call_next):
    """
    Middleware to add authentication context to requests.
    This ensures that even requests without authentication tokens have the proper state.
    """
    # Initialize authentication state
    request.state.current_user = None
    request.state.has_valid_token = False
    request.state.token_validation_error = None

    response = await call_next(request)
    return response