from pydantic import BaseModel, HttpUrl

class BaseURL(BaseModel):
    target_url: HttpUrl

class CreateURL(BaseURL):
    pass

class URL(BaseURL):
    short_key: str
    is_active: bool
    clicks: int

    class Config:
        orm_mode=True