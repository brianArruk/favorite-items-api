from sqlalchemy import Column, Integer, String, UniqueConstraint
from app.database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)

    __table_args__ = (UniqueConstraint("email", name="uq_customer_email"),)
