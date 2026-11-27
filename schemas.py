from pydantic import BaseModel, HttpUrl

class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True

class URLCreate(BaseModel):
    target_url: HttpUrl

class URLResponse(BaseModel):
    target_url: str
    short_url: str

    class Config:
        from_attributes = True
