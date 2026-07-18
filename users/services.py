from datetime import datetime, timezone
import bcrypt
from fastapi import Depends, HTTPException
from jose import JWTError, jwt

from users.manager import user_manager
from users.models import AdminUser, RegularUser


SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1
REFRESH_TOKEN_EXPIRE_MINUTES = 10

class TokenIsNotValidException(HTTPException):
    pass



class UserService:


    @staticmethod
    def get_all():
        return user_manager.get_all_users()


    @staticmethod
    def add(user_data):
        hashed_password = bcrypt.hashpw(
            user_data.password.encode("utf-8"), bcrypt.gensalt()
        ).decode("utf-8")

        if user_data.is_admin:
            user = AdminUser(
                username=user_data.username,
                email=user_data.email,
                password=hashed_password,
            )
        else:
            user = RegularUser(
                username=user_data.username,
                email=user_data.email,
                password=hashed_password,
                permissions=user_data.permissions,
            )

        user_manager.add_user(user)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"), hashed_password.encode("utf-8")
        )


    @classmethod
    def authenticate_user(cls, username: str, password: str):
        user = user_manager.get_user_by_username(username)
        if user and cls.verify_password(password, user.password):
            return user
        return None


    @staticmethod
    def create_token(data, expire_delta):
        payload = data.copy()
        expire = datetime.now(timezone.utc) + expire_delta
        encoded_jwt = jwt.encode(
            {**payload, "exp": int(expire.timestamp())},
            SECRET_KEY,
            algorithm=ALGORITHM,
        )
        return encoded_jwt


    @classmethod
    def get_current_user(cls, token):
        return user_manager.get_user_by_username(cls.verify_token(token, token_type="access").username)


    @staticmethod
    def verify_token(token: str, token_type: str):
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None or payload.get("type") != token_type:
            raise TokenIsNotValidException("Invalid token or token type")
        return user_manager.get_user_by_username(username)
