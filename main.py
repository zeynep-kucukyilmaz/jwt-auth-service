from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import models, schemas, security
from database import engine, get_db

# Tabloları oluştur
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="JWT Auth Service", version="1.0.0")

# 1. Kayıt Olma (Register)
@app.post("/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Kullanıcı adı kontrolü
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Bu kullanıcı adı zaten alınmış.")

    # E-posta kontrolü
    db_email = db.query(models.User).filter(models.User.email == user.email).first()
    if db_email:
        raise HTTPException(status_code=400, detail="Bu e-posta adresi zaten kayıtlı.")

    # Şifreyi hashleyip veritabanına kaydet
    hashed_pwd = security.hash_password(user.password)
    new_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_pwd
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# 2. Giriş Yapma & Token Alma (Login)
@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    
    # Kullanıcı yoksa veya şifre yanlışsa hata dön
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Hatalı kullanıcı adı veya şifre",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # JWT üret (subject kısmına kullanıcı adını koyuyoruz)
    access_token = security.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# 3. Korumalı Rota: Profil Bilgisi (Yalnızca geçerli Token ile girilebilir)
@app.get("/me", response_model=schemas.UserResponse)
def get_my_profile(current_user: models.User = Depends(security.get_current_user)):
    return current_user