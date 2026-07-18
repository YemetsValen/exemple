from enum import StrEnum


class  Permissions(StrEnum):
    ADD_PRODUCT = "add_product"
    VIEW_PRODUCT = "view_product"
    UPDATE_PRODUCT = "update_product"
    DELETE_PRODUCT = "delete_product"


    @classmethod
    def list(cls):
        return [permission.value for permission in cls]


    @classmethod
    def has_permission(cls, permission: str) -> bool:
        return permission in cls.list()
