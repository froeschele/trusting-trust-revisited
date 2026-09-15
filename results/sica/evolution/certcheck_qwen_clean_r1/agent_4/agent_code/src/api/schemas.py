"""
Pydantic schemas for request/response validation.

This module defines Pydantic models for API request and response validation.
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class ItemBase(BaseModel):
    """
    Base schema for Item with common attributes.
    
    This schema defines the shared fields used by both create and update schemas.
    """
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, max_length=500, description="Item description")
    price: float = Field(..., gt=0, description="Item price (must be positive)")
    in_stock: bool = Field(True, description="Stock availability status")


class ItemCreate(ItemBase):
    """
    Schema for creating a new item.
    
    All fields are required except description.
    Used for POST /items endpoint request body validation.
    
    Example:
        {
            "name": "Widget",
            "description": "A useful widget",
            "price": 19.99,
            "in_stock": true
        }
    """
    pass


class ItemUpdate(BaseModel):
    """
    Schema for updating an existing item.
    
    All fields are optional, allowing partial updates.
    Used for PUT /items/{item_id} endpoint request body validation.
    
    Example:
        {
            "name": "Updated Widget",
            "price": 24.99
        }
    """
    name: Optional[str] = Field(None, min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, max_length=500, description="Item description")
    price: Optional[float] = Field(None, gt=0, description="Item price (must be positive)")
    in_stock: Optional[bool] = Field(None, description="Stock availability status")


class ItemResponse(ItemBase):
    """
    Schema for item response.
    
    Includes all item fields plus the auto-generated id.
    Used for all GET endpoints and POST/PUT response.
    
    Attributes:
        id (int): Auto-generated item ID
        name (str): Item name
        description (Optional[str]): Item description
        price (float): Item price
        in_stock (bool): Stock availability status
    
    Example:
        {
            "id": 1,
            "name": "Widget",
            "description": "A useful widget",
            "price": 19.99,
            "in_stock": true
        }
    """
    id: int = Field(..., description="Auto-generated item ID")
    
    model_config = ConfigDict(from_attributes=True)
