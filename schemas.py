from pydantic import BaseModel, HttpUrl, ConfigDict, EmailStr, Field

model_config = ConfigDict(from_attributes=True)
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=25)

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    model_config = ConfigDict(from_attributes=True)


class URLCreate(BaseModel):
    target_url: HttpUrl

class URLResponse(BaseModel):
    target_url: str
    short_url: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

