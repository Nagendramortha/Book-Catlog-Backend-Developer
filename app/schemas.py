from pydantic import BaseModel
from typing import List

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    isbn: str

class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True
