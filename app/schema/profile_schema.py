from pydantic import BaseModel
from typing import Optional


class ProfileCreate(BaseModel):

    headline: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    experience_years: Optional[int]

    profile_image: Optional[str]
    linkedin_url: Optional[str]
    portfolio_url: Optional[str]


class ProfileUpdate(BaseModel):

    headline: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    experience_years: Optional[int]

    profile_image: Optional[str]
    linkedin_url: Optional[str]
    portfolio_url: Optional[str]


class ProfileResponse(BaseModel):

    user_id: str
    headline: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    experience_years: Optional[int]

    profile_image: Optional[str]
    linkedin_url: Optional[str]
    portfolio_url: Optional[str]

    class Config:
        from_attributes = True