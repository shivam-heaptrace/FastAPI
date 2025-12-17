from fastapi import FastAPI, Depends, HTTPException
from models import BookBase
from sqlmodel import Session, select

from db import get_session
from models import Book

app = FastAPI()

@app.post('/books')
def addBook(book_data : BookBase,
    session : Session = Depends(get_session)
) -> Book:
    book = Book(title = book_data.title, author = book_data.author, price = book_data.price)
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.get('/books')
def getBook(id : int | None = None, session : Session = Depends(get_session)) -> Book | list[Book]:
    # book_list = session.exec(select(Book)).all()
    # return next((book for book in book_list if book.id == id), None)
    if id:
        book = session.get(Book, id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        return book
    return session.exec(select(Book)).all()


@app.put('/books')
def updateBook(id : int, book_data : BookBase, session : Session = Depends(get_session)) -> Book :
    book = session.get(Book, id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if book.title != book_data.title:
        book.title = book_data.title
            
    if book.author != book_data.author:
        book.author = book_data.author

    if book.price != book_data.price:
        book.price = book_data.price

    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.delete('/books')
def deleteBook(id : int,
session : Session = Depends(get_session)) :
    book = session.get(Book, id)
    
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book)
    session.commit()

    return {"response":"deleted successfully", "status":"200"}


