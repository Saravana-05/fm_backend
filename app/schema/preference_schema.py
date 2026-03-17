from pydantic import BaseModel


class IndustryCreate(BaseModel):
    industry_id: int


class RoleCreate(BaseModel):
    role_id: int


class CommitmentCreate(BaseModel):
    commitment_id: int


class WorkStyleCreate(BaseModel):
    work_style_id: int


class FundingCreate(BaseModel):
    funding_id: int