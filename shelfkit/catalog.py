from shelfkit.inventory import Inventory
from shelfkit.models import Book

# The demo shop's books: (isbn, title, author, price in cents, stock)
BOOKS: list[tuple[str, str, str, int, int]] = [
    ("9780140268867", "The Odyssey", "Homer", 1250, 7),
    ("9780441172719", "Dune", "Frank Herbert", 1099, 12),
    ("9780441013593", "Dune Messiah", "Frank Herbert", 999, 2),
    ("9780141439518", "Pride and Prejudice", "Jane Austen", 799, 9),
    ("9780141439587", "Emma", "Jane Austen", 750, 0),
    ("9780441478125", "The Left Hand of Darkness", "Ursula K. Le Guin", 1150, 4),
    ("9780547773742", "A Wizard of Earthsea", "Ursula K. Le Guin", 899, 1),
    ("9781400033416", "Beloved", "Toni Morrison", 1399, 5),
    ("9780679734529", "Things Fall Apart", "Chinua Achebe", 950, 3),
    ("9780060883287", "One Hundred Years of Solitude", "Gabriel García Márquez", 1499, 6),
    ("9780307387899", "The Road", "Cormac McCarthy", 899, 0),
    ("9780385490818", "The Handmaid's Tale", "Margaret Atwood", 1199, 8),
]


def sample_inventory() -> Inventory:
    """A fresh inventory filled with the demo shop's books, in catalog order."""
    inv = Inventory()
    for isbn, title, author, price, stock in BOOKS:
        inv.add(Book(isbn, title, author, price, stock))
    return inv
