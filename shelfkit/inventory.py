from shelfkit.models import Book


class Inventory:
    """Books in the shop, keyed by ISBN."""

    def __init__(self) -> None:
        self._books: dict[str, Book] = {}

    def add(self, book: Book) -> None:
        """Add a new book, or add its stock to a book we already have."""
        if book.stock < 0:
            raise ValueError("stock cannot be negative")
        if book.isbn in self._books:
            self._books[book.isbn].stock += book.stock
        else:
            self._books[book.isbn] = Book(book.isbn, book.title, book.author, book.price, book.stock)

    def get(self, isbn: str) -> Book:
        """The book with this ISBN."""
        if isbn not in self._books:
            raise ValueError(f"unknown ISBN {isbn}")
        return self._books[isbn]

    def search(self, query: str) -> list[Book]:
        """Books whose title contains the query."""
        return [b for b in self._books.values() if query in b.title]

    def count_by_author(self, author: str) -> int:
        """Return the total number of stock copies by the given author."""
        return sum(b.stock for b in self._books.values() if b.author == author)

    def __len__(self) -> int:
        return len(self._books)
