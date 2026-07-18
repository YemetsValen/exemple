from datetime import timedelta

import bcrypt
from fastapi import APIRouter, Depends, HTTPException, Query
from jose import JWTError
from users.dependencies import get_current_user
from users.permissions import Permissions
from users.schemas import UserCreate, UserLogin
from users.services import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_MINUTES,
    UserService,
)


user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("/")
async def get_all_users():
    return UserService.get_all()


@user_router.post("")
async def add_user(
    username: str,
    password: str,
    email: str,
    is_admin: bool,
    permissions: list[str] = Query(
        default=[
        "view_product",
        "update_product",
        "add_product",
        "delete_product",
    ],
        description='Example: ["view_product", "update_product", "add_product", "delete_product"]',
        title="Permissions",
        examples=[Permissions.list()],
        enum=Permissions.list(),
    ),
):
    user_data = UserCreate(
        username=username,
        email=email,
        password=password,
        is_admin=is_admin,
        permissions=permissions,
    )
    UserService.add(user_data)
    return {"result": f"User {username} added"}


@user_router.post("/login")
async def login(credentials: UserLogin):
    user = UserService.authenticate_user(credentials.username, credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    access_token_expire = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh_token_expire = timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES)

    access_token = UserService.create_token(
        data={"sub": user.username, "type":"access"}, expire_delta=access_token_expire
    )
    refresh_token = UserService.create_token(
        data={"sub": user.username, "type":"refresh"}, expire_delta=refresh_token_expire
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
    }


@user_router.post("/refresh")
async def refresh_token(refresh_token: str):
    try:
        user = UserService.verify_token(refresh_token, token_type="refresh")
    except (JWTError, UserService.TokenIsNotValidException):
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    access_token_expire = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = UserService.create_token(
        data={"sub": user.username, "type":"access"}, expire_delta=access_token_expire
    )

    return {"access_token": access_token}



@user_router.get("/me")
def me(current_user=Depends(get_current_user)):
    return {"message": f"Hello, {current_user.name}!"}
