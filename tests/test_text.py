from shelfkit.text import shorten


def test_shorten():
    assert shorten("The Odyssey", 20) == "The Odyssey"
    assert shorten("Pride and Prejudice", 10) == "Pride and…"
