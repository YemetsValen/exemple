from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader
from users.services import UserService
from jose import JWTError


def get_current_user(token: str = Depends(APIKeyHeader(name="Authorization"))):
    try:
        return UserService.verify_token(token, token_type="access")
    except (JWTError, UserService.TokenIsNotValidException) as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str())



# def check_permissions(required_permissions: list[str]):
#     def permission_checker(current_user=Depends(get_current_user)):
#         user_permissions = current_user.permissions
#         if not set(required_permissions).issubset(set(user_permissions)):
#             raise HTTPException(
#                 status_code=status.HTTP_403_FORBIDDEN,
#                 detail="Insufficient permissions",
#             )
#         return current_user
#     return permission_checker
