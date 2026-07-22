from pydantic import BaseModel

class Product_DTO(BaseModel):
    id: int
    name: str
    price: float = 0.0