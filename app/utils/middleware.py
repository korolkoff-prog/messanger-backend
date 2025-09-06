from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from jose import jwt, JWTError, ExpiredSignatureError
from app.utils.security import (
    SECRET_KEY, ALGORITHM, create_access_token, create_refresh_token
)


class JWTRefreshMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        auth_header = request.headers.get("Authorization")
        refresh_header = request.headers.get("Authorization-Refresh")

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            try:
                # пробуем декодировать access
                jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            except ExpiredSignatureError:
                # access истёк, проверяем refresh
                if refresh_header and refresh_header.startswith("Bearer "):
                    refresh_token = refresh_header.split(" ")[1]
                    try:
                        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
                        if payload.get("type") == "refresh":
                            user_id = payload.get("sub")
                            # генерируем новые токены
                            new_access = create_access_token({"sub": user_id})
                            new_refresh = create_refresh_token({"sub": user_id})

                            # пробрасываем новые токены в ответ
                            response: Response = await call_next(request)
                            response.headers["X-New-Access-Token"] = new_access
                            response.headers["X-New-Refresh-Token"] = new_refresh
                            return response
                    except JWTError:
                        pass  # refresh недействителен → клиенту придётся логиниться заново

        return await call_next(request)
