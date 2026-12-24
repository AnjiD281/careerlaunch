from pydantic import EmailStr, BaseModel, Field

class UserCreate(BaseModel):
    full_name : str = Field(min_length=2, max_length=150)
    email : EmailStr
    password : str = Field(min_length=8, max_length=128)

class UserResponse(BaseModel):
    id : int
    full_name : str
    email : EmailStr

class UserLogin(BaseModel):
    email : EmailStr 
    password : str = Field(min_length=1, max_length=128)

class Token_Response(BaseModel):
    access_token : str
    token_type : str