from fastapi import FastAPI
from app.api.auth_routes import router as auth_router
from app.utils.middleware import JWTRefreshMiddleware

app = FastAPI()

# middleware для автопродления токенов
app.add_middleware(JWTRefreshMiddleware)

# роуты
app.include_router(auth_router)
