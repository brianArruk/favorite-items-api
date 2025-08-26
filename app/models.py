from sqlalchemy import Column, Integer, String, UniqueConstraint, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)
    
    __table_args__ = (UniqueConstraint("email", name="uq_customer_email"),)

    favorites = relationship("Favorite", back_populates="customers")

class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("customers.id"))
    product_id = Column(Integer, nullable=False)

    # relação N:1 de customer para favorite
    customers = relationship("Customer", back_populates="favorites")