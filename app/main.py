from fastapi import FastAPI
from app.utils.database import Base, engine
from app.utils.security import init_auth
from app.auth.controller import router as auth_router
from app.routes.users import router as users_router
from app.routes.rooms import router as rooms_router
from app.routes.reservations import router as res_router

app = FastAPI(title="Gestor Coworking API")

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

# JWT
init_auth(app)

# Routers
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(rooms_router, prefix="/rooms", tags=["rooms"])
app.include_router(res_router, prefix="/reservations", tags=["reservations"])
