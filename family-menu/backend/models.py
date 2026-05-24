"""Pydantic 数据模型"""
from pydantic import BaseModel
from typing import Optional
from datetime import date


class DishCreate(BaseModel):
    name: str
    category: str
    image_url: str = ""
    flavor: str = ""
    ingredients: str = "[]"       # JSON 字符串
    difficulty: str = "easy"
    description: str = ""


class DishUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    image_url: Optional[str] = None
    flavor: Optional[str] = None
    ingredients: Optional[str] = None
    difficulty: Optional[str] = None
    description: Optional[str] = None


class DishResponse(BaseModel):
    id: int
    name: str
    category: str
    image_url: str
    flavor: str
    ingredients: str
    difficulty: str
    description: str
    created_at: str


class OrderCreate(BaseModel):
    user_name: str
    dish_id: int
    quantity: int = 1
    order_date: str


class OrderUpdate(BaseModel):
    quantity: int


class UserRegister(BaseModel):
    user_name: str


class ChefAuth(BaseModel):
    password: str
