"""
Database models module.

This module defines SQLAlchemy ORM models for the database tables.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean
from .database import Base


class Item(Base):
    """
    Item model representing items in the inventory.
    
    Attributes:
        id (int): Primary key, auto-incrementing integer
        name (str): Item name, required field
        description (str): Item description, optional field
        price (float): Item price, required field
        in_stock (bool): Stock availability status, defaults to True
    
    Table name: items
    """
    __tablename__ = "items"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    in_stock = Column(Boolean, default=True, nullable=False)
    
    def __repr__(self) -> str:
        """
        Return a string representation of the Item.
        
        Returns:
            str: String representation with item id and name
        """
        return f"<Item(id={self.id}, name='{self.name}', price={self.price})>"
