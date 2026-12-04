# 🔐 FastAPI JWT Authentication Service

FastAPI, SQLAlchemy, Bcrypt ve JWT (JSON Web Tokens) kullanılarak geliştirilmiş, endüstri standardı güvenlik ve kimlik doğrulama servisi.

## 🚀 Özellikler
- **Güvenli Parola Saklama:** Kullanıcı parolaları `bcrypt` algoritması ile tek yönlü olarak hash'lenir, açık metin olarak asla tutulmaz.
- **JWT Tabanlı Kimlik Doğrulama:** OAuth2 Password Bearer akışı üzerinden süreli `access_token` üretimi ve doğrulaması.
- **Korumalı Rotalar (Route Protection):** FastAPI Dependency Injection (`Depends`) mekanizması ile token doğrulama ve kullanıcı yetkilendirme.
- **Veri Doğrulama:** Pydantic ve `email-validator` ile sıkı şema ve tip denetimi.

## 🛠️ Teknolojiler
- **Framework:** FastAPI
- **Veritabanı / ORM:** SQLite, SQLAlchemy
- **Güvenlik / Auth:** Python-Jose (JWT), Bcrypt, Python-Multipart
- **Veri Doğrulama:** Pydantic (v2)

## 📂 Proje Mimarisi
```text
py_auth_jwt/
├── database.py   # DB bağlantısı ve oturum yönetimi
├── models.py     # SQLAlchemy User veri tablosu
├── schemas.py    # Pydantic veri ve token şemaları
├── security.py   # Hashleme, JWT üretimi ve Dependency korumaları
├── main.py       # API Endpoint'leri (/register, /login, /me)
├── requirements.txt
├── .env.example  # Örnek ortam değişkenleri (SECRET_KEY)
└── README.md
```

## ⚙️ Kurulum ve Çalıştırma
```bash
pip install -r requirements.txt
cp .env.example .env   # Windows: copy .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"   # çıkan değeri .env içindeki SECRET_KEY'e yazın
uvicorn main:app --reload
```

> `.env` dosyası `.gitignore` içindedir; gizli anahtar depoya gönderilmez.
