import os
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException
from pydantic import BaseModel
from dotenv import load_dotenv

# Cargar variables del entorno
load_dotenv()

# Configuración JWT
class JWTSettings(BaseModel):
    authjwt_secret_key: str = os.getenv("AUTHJWT_SECRET_KEY")

@AuthJWT.load_config
def get_config():
    return JWTSettings()

# Inicializa manejador de errores JWT
def init_auth(app: FastAPI):
    @app.exception_handler(AuthJWTException)
    def authjwt_exception_handler(request, exc):
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})

# Dependencia para obtener usuario actual
def get_current_user(Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    user_id = Authorize.get_jwt_subject()
    role = Authorize.get_raw_jwt().get("role")
    return {"id": int(user_id), "role": role}

# Dependencia para ruta admin
def require_admin(user: dict = Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Solo admins pueden acceder")
    return user