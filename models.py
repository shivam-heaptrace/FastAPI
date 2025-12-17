from sqlmodel import SQLModel, Field

class BookBase(SQLModel):
    title : str
    author : str
    price : int
    publisher : str

class Book(BookBase, table=True):
    id : int = Field(default=None, primary_key=True)
