from pydantic import BaseModel,Field
from typing import Optional

class User(BaseModel):
    user_id:int
    name:str
    email:str


class Analysis(BaseModel):
    analysis_id:int
    user_id:int
    word_count:int
    uppercase_count:int
    special_characters:int

