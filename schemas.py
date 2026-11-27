from pydantic import BaseModel, HttpUrl, ConfigDict

model_config = ConfigDict(from_attributes=True)
class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str


class URLCreate(BaseModel):
    target_url: HttpUrl

class URLResponse(BaseModel):
    target_url: str
    short_url: str

