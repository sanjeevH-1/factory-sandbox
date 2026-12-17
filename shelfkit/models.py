from dataclasses import dataclass


@dataclass
class Book:
    """A book on the shelf. `price` is in whole cents."""

    isbn: str
    title: str
    author: str
    price: int
    stock: int = 0
