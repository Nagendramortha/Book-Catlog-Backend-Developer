from sqlalchemy.orm import Session
from typing import List
from . import models, schemas

def create_book(db: Session, book: schemas.BookCreate):
    new_book = models.Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def create_books_bulk(db: Session, books: List[dict]):
    book_objects = [models.Book(**book) for book in books]
    db.add_all(book_objects)
    db.commit()
    return book_objects

def get_books(db: Session):
    return db.query(models.Book).all()

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)
    if book:
        db.delete(book)
        db.commit()
    return book
