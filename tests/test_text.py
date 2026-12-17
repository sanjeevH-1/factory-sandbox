from shelfkit.text import is_valid_isbn10, shorten


def test_shorten():
    assert shorten("The Odyssey", 20) == "The Odyssey"
    assert shorten("Pride and Prejudice", 10) == "Pride and…"


def test_isbn10_valid():
    assert is_valid_isbn10("0-306-40615-2") is True
    assert is_valid_isbn10("0306406152") is True
    assert is_valid_isbn10("0-8044-2957-X") is True


def test_isbn10_invalid():
    assert is_valid_isbn10("0-306-40615-3") is False
    assert is_valid_isbn10("030640615") is False
    assert is_valid_isbn10("03064061522") is False
    assert is_valid_isbn10("0-306-40615-Y") is False
