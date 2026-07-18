from pydantic import BaseModel, Field

from .permissions import Permissions

PERMISSIONS = [permission.value for permission in Permissions]

class UserCreate(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    password: str = Field(..., min_length=2)
    email: str
    is_admin: bool = False
    permissions: list[str] = Field(
        default_factory=list, json_schema_extra={"enum": PERMISSIONS}
    )


class UserLogin(BaseModel):
    username: str
    password: str
