from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from database import engine, User, create_db_and_tables
from auth_utils import hash_password, verify_password, create_access_token, SECRET_KEY, ALGORITHM
from pydantic import BaseModel
from jose import jwt

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserCreate(BaseModel):
    email: str
    password: str

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")

    try:
        scheme, token = authorization.split()
        if scheme.lower() != 'bearer':
            raise HTTPException(status_code=401, detail="Invalid authentication scheme")

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Token missing subject")
        return email
    except Exception as e:
        print(f"JWT Decode Error: {e}")
        raise HTTPException(status_code=401, detail="Could not validate credentials")

@app.get("/")
def read_root():
    return {"status": "API is running"}

@app.post("/api/auth/signup")
def signup(user_data: UserCreate):
    with Session(engine) as session:
        statement = select(User).where(User.email == user_data.email)
        if session.exec(statement).first():
            raise HTTPException(status_code=400, detail="Email already registered")

        hashed = hash_password(user_data.password)
        new_user = User(email=user_data.email, hashed_password=hashed)
        session.add(new_user)
        session.commit()
        return {"message": "User created successfully"}

@app.post("/api/auth/signin")
def signin(user_data: UserCreate):
    with Session(engine) as session:
        statement = select(User).where(User.email == user_data.email)
        user = session.exec(statement).first()

        if not user or not verify_password(user_data.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid email or password")

        access_token = create_access_token(data={"sub": user.email})
        return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/me")
def read_users_me(current_user_email: str = Depends(get_current_user)):
    return {"email": current_user_email}
