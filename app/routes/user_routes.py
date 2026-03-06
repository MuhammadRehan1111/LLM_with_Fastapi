from fastapi import APIRouter,HTTPException,Query,Depends
from app.schemas import UserCreate
from app.database import users_collection
from app.auth import get_current_user
router =APIRouter()

user_counter = 1

@router.post("/users")
def create_user(user_: UserCreate,current_user: str = Depends(get_current_user)):

    existing = users_collection.find_one({"email": user.email})

    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    user_id = users_collection.count_documents({}) + 1001

    new_user = {
        "user_id": user_id,
        "name": user.name,
        "email": user.email
    }

    users_collection.insert_one(new_user)

    return {
        "message": "User created successfully",
        "data": new_user
    }

@router.get("/users")
def get_users(
    limit: int = Query(10),
    offset: int = Query(0),
    sort: str = Query("asc"),
    current_user: str = Depends(get_current_user)
):

    if limit <= 0:
        raise HTTPException(status_code=400, detail="limit must be positive")

    if offset < 0:
        raise HTTPException(status_code=400, detail="offset must be zero or positive")

    if sort not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid sort value")

    # fetch users
    users = list(users_collection.find())

    # remove ObjectId
    for user in users:
        user.pop("_id", None)

    # sorting
    reverse = True if sort == "desc" else False
    users.sort(key=lambda x: x["user_id"], reverse=reverse)

    total = len(users)

    # pagination
    paginated_users = users[offset: offset + limit]

    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "users": paginated_users
    }


@router.get("/users/{user_id}")
def get_user(user_id: int,current_user: str = Depends(get_current_user)):

    user = users_collection.find_one({"user_id": user_id})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.pop("_id", None)

    return user


@router.delete("/users/{user_id}")
def delete_user(user_id:int,current_user: str = Depends(get_current_user)):
    result = user_collection.delete_one({"user_id":user_id})
    if result.delete_count==0:
        raise HTTPException(status_code=404,detail="user not found")

    return {"message":"user deleted"}


