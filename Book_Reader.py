class Book:

    def __init__(self, isbn, title, status):
        self.isbn = isbn
        self.title = title
        self.status = status


class Reader:
    
    def __init__(self, reader_id, limit):
        self.id = reader_id
        self.books = []
        self.limit = limit