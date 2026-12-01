class Library:
    
    def borrow(self, reader, book):
        if book.status != "available":
            return False

        if len(reader.books) >= reader.limit:
            return False

        reader.books.append(book)
        book.status = "borrowed"
        return True

    def return_book(self, reader, book):
        if book not in reader.books:
            return False

        reader.books.remove(book)
        book.status = "available"
        return True