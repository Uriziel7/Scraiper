from pydantic import BaseModel

# Example model for extracting data from job listings
class JobOffer(BaseModel):
    title: str
    company: str
    requirements: list[str]
    salary_range: str | None = None