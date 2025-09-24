from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class BookCreate(BaseModel):
    title: str
    author: str

class BookUpdate(BaseModel):
    title: str
    author: str
@app.get('/')
def root():
    return 'hello world'

book = {
    1: {'title': 'Title One', 'author': 'Author One'},
    2: {'title': 'Title Two', 'author': 'Author Two'},
    3: {'title': 'Title Three', 'author': 'Author Three'},
}

@app.get('/books/reversed')
def get_books_reversed():
    return list(reversed(list(book.values())))

@app.post('/books')
def create_book(new_book: BookCreate):
    if book:
        new_id = max(book.keys()) + 1
    else:
        new_id = 1
    book[new_id] = {'title': new_book.title, 'author': new_book.author}
    return {'id': new_id, 'title': new_book.title, 'author': new_book.author}

@app.delete('/books/{book_id}')
def delete_book(book_id: int):
    if book_id not in book:
        raise HTTPException(status_code=404, detail=f"Книга с id={book_id} не найдена")
    del book[book_id]
    return {"message": f"Книга с id={book_id} успешно удалена"}

@app.put('/books/{book_id}')
def update_book(book_id: int, updated: BookUpdate):
    if book_id not in book:
        raise HTTPException(status_code=404, detail=f"Книга с id={book_id} не найдена")
    book[book_id]['title'] = updated.title
    book[book_id]['author'] = updated.author
    return {'id': book_id, 'title': updated.title, 'author': updated.author}

@app.get('/book/{book_id}')
def read_book(book_id: int):
    if book_id in book:
        return book[book_id]
    raise HTTPException(status_code=404, detail="Book not found")

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000, reload=True)
