def apply_discount(price: int, percent: int) -> int:
    """Price in cents after a percentage discount, rounded down to whole cents."""
    return price - price * percent // 100


def add_vat(price: int, rate_percent: int = 19) -> int:
    """Price in cents with VAT added, rounded half up to whole cents."""
    if price < 0 or rate_percent < 0:
        raise ValueError("price and rate must not be negative")
    return (price * (100 + rate_percent) + 50) // 100
