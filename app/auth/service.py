from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from app.models.user import User
from app.auth.model import UserRegister

# Crear usuario
def create_user(db: Session, data: UserRegister):
    hashed = bcrypt.hash(data.password)
    user = User(
        nombre=data.nombre,
        email=data.email,
        password_hash=hashed,
        role=data.role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# Autenticar usuario
def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if user and bcrypt.verify(password, user.password_hash):
        return user
    return None

# Obtener usuario por ID
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# Listar usuarios (admin)
def list_users(db: Session):
    return db.query(User).all()

# Eliminar usuario
def delete_user(db: Session, user_id: int):
    db.query(User).filter(User.id == user_id).delete()
    db.commit()