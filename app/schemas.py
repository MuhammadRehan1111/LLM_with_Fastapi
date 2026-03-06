from pydantic import BaseModel,EmailStr,Field

class UserCreate(BaseModel):
    name:str
    email:EmailStr


class TextAnalysisRequest(BaseModel):
    text:str =Field(...,min_length=1,max_length=200)

class Signup(BaseModel):
    name:str
    email:EmailStr
    password:str

class Login(BaseModel):
    email:EmailStr
    password:str