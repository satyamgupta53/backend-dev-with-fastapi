from pydantic import BaseModel, Field
from fastapi import Form
from uuid import UUID
from typing import Optional

# ------------------ Seller Schemas ------------------ #    
class Seller(BaseModel):
    username: str = Field(nullable=False)
    password: str = Field(nullable=False)
    emailAddress: str = Field(nullable=False)

class DisplaySeller(BaseModel):
    id: UUID
    username: str
    emailAddress: str
    model_config = {
        "from_attributes": True
    }

class SellerResponse(BaseModel):
    message: str
    data: DisplaySeller

# ------------------ Product Schemas ------------------ #    
class Product(BaseModel):
    name: str = Field(nullable=False)
    description: str = Field(nullable=True)
    price: float = Field(nullable=False)
    sellerId: str = Form("3eb4c107-b2ab-4baf-9390-13d1f7bd3cd5")
        
class DisplayProduct(BaseModel):
    id: UUID
    name: str
    price: float
    seller: DisplaySeller

    model_config = {
        "from_attributes": True
    }

class LoginUser(BaseModel):
    username: str
    password: str

class JWTToken(BaseModel):
    accessToken: str
    tokenType: str

class TokenData(BaseModel):
    username: Optional[str] = None