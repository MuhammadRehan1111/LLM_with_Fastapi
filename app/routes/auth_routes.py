from fastapi import APIRouter, HTTPException
from app.schemas import Signup, Login
from app.database import users_collection
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/signup")
def signup(user: Signup):

    existing = users_collection.find_one({"email": user.email})

    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    user_id = users_collection.count_documents({}) + 1001

    hashed = hash_password(user.password)

    new_user = {
        "user_id": user_id,
        "name": user.name,
        "email": user.email,
        "password": hashed
    }

    users_collection.insert_one(new_user)

    return {"message": "User created successfully"}


@app.post("/login")
def login(user: LoginUser):

    if user.email not in users:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user.email})

    return {"access_token": token}