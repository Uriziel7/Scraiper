from pydantic import BaseModel
from typing import Optional

# Example model for extracting data from job listings
class JobOffer(BaseModel):
    title: str
    company: str
    requirements: list[str]
    salary_range: Optional[str] = None

# Example model for extracting data regarding products from online shops
class ProductInfo(BaseModel):
    product_name: str
    price: float
    in_stock: bool