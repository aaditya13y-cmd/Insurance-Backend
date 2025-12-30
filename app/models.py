from sqlalchemy import Column, Integer, String, DateTime,DECIMAL,Date, ForeignKey,JSON,TEXT
from sqlalchemy.sql import func
from app.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, index=True)
    password = Column(String(255), nullable=False)
    role=Column(String(50), nullable=False, default="customer")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    policies=relationship("Policy", back_populates="customer", cascade="all, delete-orphan")


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    policy_number = Column(String(50), unique=True, nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False,index=True)
    # policy_holder_name = Column(String(255), nullable=False)
    policy_type = Column(String(100), nullable=False, index=True)
    premium_amount = Column(DECIMAL(10, 2), nullable=False)
    coverage_amount= Column(DECIMAL(10, 2), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status=Column(String(50), nullable=False, index=True,default="active")
    policy_metadata=Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    customer=relationship("User", back_populates="policies")
    claims=relationship("Claim", back_populates="policy", cascade="all, delete-orphan")

class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, autoincrement=True)
    policy_id = Column(Integer, ForeignKey("policies.id", ondelete="CASCADE"), nullable=False,index=True)
    claim_number = Column(String(50), unique=True, nullable=False, index=True)
    claim_date = Column(Date, nullable=False)
    description = Column(TEXT, nullable=False)
    claim_amount = Column(DECIMAL(10, 2), nullable=False)
    status=Column(String(50), nullable=False, index=True,default="sdubmitted")
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    approved_at = Column(DateTime(timezone=True), nullable=True)
    document_urls=Column(JSON, nullable=True)
    policy=relationship("Policy", back_populates="claims")