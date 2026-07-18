from fastapi import FastAPI, APIRouter

from products.views import product_router
from users.views import user_router

app = FastAPI()


api_v1_router = APIRouter(prefix="/api/v1")
api_v1_router.include_router(product_router)
api_v1_router.include_router(user_router)
app.include_router(api_v1_router)
