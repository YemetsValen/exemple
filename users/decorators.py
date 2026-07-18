from functools import wraps

from fastapi import HTTPException, status, Depends
from users.dependencies import get_current_user


def check_permissions_decorator(required_permissions: list[str]):

    def decorator(func):
        @wraps(func)
        async def wrapper(*args, current_user=Depends(get_current_user), **kwargs):
            user_permissions = current_user.permissions
            if not set(required_permissions).issubset(set(user_permissions)):
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions")
            return await func(*args, current_user=current_user, **kwargs)
        return wrapper
    return decorator
