# Project 3 – SyMoNeuRaLAuthCredits

Project 3 adds:

- Email/password authentication
- JWT‑based login
- Password hashing (bcrypt via passlib)
- Credits per user
- Credit ledger for add/deduct events
- Admin credit management
- Integration with Project 4 (Stable Diffusion)

## Directory

```text
backend/app/auth/
├── __init__.py
├── database.py
├── models.py
├── security.py
├── auth_utils.py
├── credits.py
├── router_auth.md
└── router_credits.py
```

## Database (`database.py`)

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./symoneural.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

## Models (`models.py`)

```python
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    credits = Column(Integer, default=20)
    created_at = Column(DateTime, default=datetime.utcnow)

    logs = relationship("CreditLog", back_populates="user")

class CreditLog(Base):
    __tablename__ = "credit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    delta = Column(Integer)
    reason = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="logs")
```

Initialize:

```bash
python3 - << 'EOF'
from app.auth.database import Base, engine
Base.metadata.create_all(bind=engine)
EOF
```

## Security (`security.py`)

```python
from datetime import datetime, timedelta
from passlib.context import CryptContext
import jwt

SECRET_KEY = "CHANGE_THIS_TO_A_SECURE_KEY"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    ))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
```

## Current User Helper (`auth_utils.py`)

```python
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from .database import get_db
from .security import decode_access_token
from .models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = decode_access_token(token)
        user_id = int(payload.get("sub"))
    except Exception:
        raise HTTPException(401, "Invalid token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(401, "User not found")

    return user
```

## Auth Router (`router_auth.py`)

```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import get_db
from .models import User
from .security import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register")
def register(payload: dict, db: Session = Depends(get_db)):
    email = payload.get("email")
    password = payload.get("password")

    if db.query(User).filter(User.email == email).first():
        raise HTTPException(400, "Email already registered")

    user = User(
        email=email,
        hashed_password=hash_password(password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"status": "ok", "user_id": user.id}

@router.post("/login")
def login(payload: dict, db: Session = Depends(get_db)):
    email = payload.get("email")
    password = payload.get("password")

    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(400, "Invalid login")

    token = create_access_token({"sub": str(user.id)})

    return {"status": "ok", "token": token}
```

## Credits (`credits.py`)

```python
from sqlalchemy.orm import Session
from .models import User, CreditLog

def add_credits(db: Session, user: User, amount: int, reason: str):
    user.credits += amount
    log = CreditLog(user_id=user.id, delta=amount, reason=reason)
    db.add(log)
    db.commit()

def deduct_credits(db: Session, user: User, amount: int, reason: str):
    if user.credits < amount:
        raise Exception("Insufficient credits")

    user.credits -= amount
    log = CreditLog(user_id=user.id, delta=-amount, reason=reason)
    db.add(log)
    db.commit()
```

## Credits Router (`router_credits.py`)

```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import get_db
from .credits import add_credits, deduct_credits
from .auth_utils import get_current_user
from .models import User

router = APIRouter()

@router.get("/me")
def get_my_credits(user = Depends(get_current_user)):
    return {"credits": user.credits}

@router.post("/add")
def admin_add_credits(
    payload: dict,
    db: Session = Depends(get_db),
    user = Depends(get_current_user),
):
    if user.id != 1:
        raise HTTPException(403, "Admin only")

    target_id = payload.get("user_id")
    amount = payload.get("amount")
    reason = payload.get("reason", "manual add")

    target = db.query(User).filter(User.id == target_id).first()
    add_credits(db, target, amount, reason)

    return {"status": "ok"}

@router.post("/deduct")
def api_deduct(
    payload: dict,
    db: Session = Depends(get_db),
    user = Depends(get_current_user),
):
    amount = payload.get("amount")
    reason = payload.get("reason", "deduction")
    deduct_credits(db, user, amount, reason)
    return {"status": "ok"}
```

## Mounting in `app.main`

```python
from app.auth.router_auth import router as auth_router
from app.auth.router_credits import router as credits_router

app.include_router(auth_router, prefix="/api/auth")
app.include_router(credits_router, prefix="/api/credits")
```
