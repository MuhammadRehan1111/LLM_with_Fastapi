from fastapi import APIRouter, Depends
from app.auth import get_current_user

router = APIRouter()

@router.get("/protected")

def get_users(current_user: str = Depends(get_current_user)):
    return users
