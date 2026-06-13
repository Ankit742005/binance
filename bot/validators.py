from typing import Tuple

def validate_symbol(symbol: str) -> str:
    """
    Ensure symbol is alphanumeric and uppercase.
    """
    symbol = symbol.strip().upper()
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol: {symbol}. Must be alphanumeric.")
    return symbol

def validate_positive_float(value: float, field_name: str) -> float:
    """
    Ensure a numeric value is strictly positive.
    """
    if value <= 0:
        raise ValueError(f"{field_name} must be greater than 0.")
    return value
