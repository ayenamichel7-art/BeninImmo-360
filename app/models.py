from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_owner = Column(Boolean, default=False)  # propriétaire vs locataire
    # relations
    properties = relationship("Property", back_populates="owner")
    rentals = relationship("Rental", back_populates="tenant")

class Property(Base):
    __tablename__ = "properties"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)  # vente ou loyer de base
    address = Column(String, nullable=False)
    latitude = Column(Float)
    longitude = Column(Float)
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="properties")
    photos = relationship("Photo", back_populates="property")
    rentals = relationship("Rental", back_populates="property")

class Photo(Base):
    __tablename__ = "photos"
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, nullable=False)
    property_id = Column(Integer, ForeignKey("properties.id"))
    property = relationship("Property", back_populates="photos")

class Rental(Base):
    __tablename__ = "rentals"
    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    tenant_id = Column(Integer, ForeignKey("users.id"))
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    rent_amount = Column(Float)
    property = relationship("Property", back_populates="rentals")
    tenant = relationship("User", back_populates="rentals")
