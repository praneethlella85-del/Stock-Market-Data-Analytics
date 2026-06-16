"""Data validation module for stock market data."""

import pandas as pd
from typing import Tuple, Dict, Any


def validate_stock_data(data: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate stock market data for quality and integrity.
    
    Args:
        data: Dictionary containing stock data with keys:
              - ticker: Stock ticker symbol
              - open_price: Opening price
              - high_price: Highest price
              - low_price: Lowest price
              - close_price: Closing price
              - volume: Trading volume
    
    Returns:
        Tuple of (is_valid: bool, message: str)
    """
    
    # Check for required fields
    required_fields = ['ticker', 'open_price', 'high_price', 'low_price', 'close_price', 'volume']
    missing_fields = [field for field in required_fields if field not in data]
    
    if missing_fields:
        return False, f"Missing required fields: {', '.join(missing_fields)}"
    
    # Validate numeric values
    try:
        open_p = float(data['open_price'])
        high_p = float(data['high_price'])
        low_p = float(data['low_price'])
        close_p = float(data['close_price'])
        volume = int(data['volume'])
    except (ValueError, TypeError) as e:
        return False, f"Invalid data types: {str(e)}"
    
    # Check for logical consistency
    if open_p <= 0 or close_p <= 0:
        return False, "Open and close prices must be positive"
    
    if low_p > high_p:
        return False, "Low price cannot exceed high price"
    
    if low_p > open_p or low_p > close_p:
        return False, "Low price cannot exceed open or close prices"
    
    if high_p < open_p or high_p < close_p:
        return False, "High price cannot be less than open or close prices"
    
    if volume < 0:
        return False, "Volume cannot be negative"
    
    return True, "Data validation passed"


def calculate_daily_volatility(open_price: float, high_price: float, low_price: float) -> float:
    """
    Calculate daily price volatility as percentage swing.
    
    Args:
        open_price: Opening price
        high_price: Highest price of the day
        low_price: Lowest price of the day
    
    Returns:
        Daily percentage swing (high - low) / open * 100
    """
    if open_price <= 0:
        return 0.0
    
    return round(((high_price - low_price) / open_price) * 100, 2)
