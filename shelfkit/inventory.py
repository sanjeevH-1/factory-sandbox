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

    def top_by_stock(self, n: int) -> list[Book]:
        """The n books with the most stock, highest first; ties broken by title A-Z."""
        if n < 1:
            raise ValueError("n must be at least 1")
        sorted_books = sorted(
            self._books.values(),
            key=lambda b: (-b.stock, b.title)
        )
        return sorted_books[:n]

    def __len__(self) -> int:
        return len(self._books)
