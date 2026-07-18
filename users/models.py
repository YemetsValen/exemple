from .permissions import Permissions

class BaseUser:
    def __init__(
        self,
        username: str,
        email: str,
        password: str,
        is_admin: bool,
        permissions=None,
    ):
        self.username = username
        self.email = email
        self.password = password
        self.is_admin = is_admin
        self.permissions = permissions or list(Permissions.list())

class AdminUser(BaseUser):
    def __init__(self, username: str, email: str, password: str):
        super().__init__(username, email, password, is_admin=True, permissions=list(Permissions.list()))


class RegularUser(BaseUser):
    def __init__(self, username: str, email: str, password: str, permissions: list = None):
        super().__init__(username, email, password, is_admin=False, permissions=permissions or [])
