from fastapi import APIRouter,HTTPException,Query,Depends
from app.schemas import TextAnalysisRequest
from app.database import users_collection, analysis_collection
import re
from app.auth import get_current_user

router= APIRouter()

analysis_counter=1000


@router.post("/users/{user_id}/analyze")
def analyze_text(user_id: int, request: TextAnalysisRequest,current_user: str = Depends(get_current_user)):

    user = users_collection.find_one({"user_id": user_id})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    text = request.text

    word_count = len(text.split())
    uppercase_count = sum(1 for c in text if c.isupper())

    
    special_characters = len(re.findall(r'[^a-zA-Z0-9\s]', text))

    analysis_id = analysis_collection.count_documents({}) + 1001

    result = {
        "analysis_id": analysis_id,
        "user_id": user_id,
        "word_count": word_count,
        "uppercase_count": uppercase_count,
        "special_characters": special_characters
    }

    analysis_collection.insert_one(result)

    return result

@router.get("/users/{user_id}/analyses")
def get_user_analyses(user_id: int,
    limit: int = Query(10),
    offset: int = Query(0),
    sort: str = Query("asc"),
    min_words: int | None = None,
    current_user: str = Depends(get_current_user)
):

    user = users_collection.find_one({"user_id": user_id})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
     
    if limit <= 0:
        raise HTTPException(status_code=400, detail="limit must be positive")

    if offset < 0:
        raise HTTPException(status_code=400, detail="offset must be zero or positive")

    if sort not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid sort value")

    if min_words is not None and min_words < 0:
        raise HTTPException(status_code=400, detail="min_words must be positive")


    analyses = list(analysis_collection.find({"user_id": user_id}))

    

    for a in analyses:
        a.pop("_id", None)
        
    if min_words is not None:
        analyses = [a for a in analyses if a["word_count"] >= min_words]

    reverse = True if sort == "desc" else False
    analyses.sort(key=lambda x: x["analysis_id"], reverse=reverse)

    total = len(analyses)

    paginated = analyses[offset: offset + limit]
    
    return {
        "user": {
            "user_id": user["user_id"],
            "name": user["name"]
        },
        "total": total,
        "limit": limit,
        "offset": offset,
        "analyses": paginated
    }

