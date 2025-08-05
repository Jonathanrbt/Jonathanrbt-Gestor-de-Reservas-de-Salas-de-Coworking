from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    nombre: str
    email: EmailStr
    password: str
    role: str = 'user'

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    role: str

    class Config:
        orm_mode = True