from pydantic import BaseModel, EmailStr
from typing import Optional

# Kullanıcı oluştururken istenecek veriler
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# Kullanıcıya yanıt dönerken gösterilecek veriler (Parola ASLA dönülmez)
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True

# Başarılı girişte üretilecek Token şeması
class Token(BaseModel):
    access_token: str
    token_type: str

# Token içindeki veri şeması
class TokenData(BaseModel):
    username: Optional[str] = None