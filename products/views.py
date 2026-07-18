from fastapi import APIRouter, Depends, HTTPException, status
from products.decorators import handle_product_error
from products.schemas import Product
from products.manager import ProductAlreadyExistsException, ProductNotFoundException, product_manager
from users.dependencies import get_current_user
from users.permissions import Permissions
from users.decorators import check_permissions_decorator

product_router = APIRouter(prefix="/products", tags=["products"])


@product_router.post("")
@check_permissions_decorator([Permissions.ADD_PRODUCT])
@handle_product_error
async def create_product(product: Product, current_user=Depends(get_current_user)):
    product_manager.add(product)
    return {"result": f"Product {product.id} created"}


@product_router.get("/{product_id}")
@check_permissions_decorator([Permissions.VIEW_PRODUCT])
@handle_product_error
async def get_product(product_id: int, current_user=Depends(get_current_user)):
    return product_manager.get(product_id)


@product_router.put("/{product_id}")
@check_permissions_decorator([Permissions.UPDATE_PRODUCT])
@handle_product_error
async def update_product(product_id: int, product: Product, current_user=Depends(get_current_user)):
    product_manager.update(product_id, product)
    return {"result": f"Product {product_id} updated"}


@product_router.delete("/{product_id}")
@check_permissions_decorator([Permissions.DELETE_PRODUCT])
@handle_product_error
async def delete_product(product_id: int, current_user=Depends(get_current_user)):
    product_manager.delete(product_id)
    return {"result": f"Product {product_id} deleted"}
