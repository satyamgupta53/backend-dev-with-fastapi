from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from helpers.database import declarativeBase
import uuid

class Product(declarativeBase):
    __tablename__ = 'products'
    id = Column(String(36), primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    sellerId = Column(String(36), ForeignKey("sellers.id"))
    seller = relationship("Seller", back_populates='products')
    
class Seller(declarativeBase):
    __tablename__ = 'sellers'
    id = Column(String(36), primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    username = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    emailAddress = Column(String, unique=True, nullable=False)
    products = relationship('Product', back_populates='seller')