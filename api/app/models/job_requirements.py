from pydantic import BaseModel

class JobRequirementsResponse(BaseModel):
    title: str
    seniority: str
    years_min: int | None = None
    must_have: list[str]
    nice_to_have: list[str]


