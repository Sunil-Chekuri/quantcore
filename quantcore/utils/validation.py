"""
Validation utilities for QuantCore.
"""

from __future__ import annotations

import pandas as pd


def validate_price_series(prices: pd.Series) -> None:
    """
    Validate that the input is a valid price series.

    Parameters
    ----------
    prices : pd.Series
        Historical asset prices.

    Raises
    ------
    TypeError
        If input is not a pandas Series.

    ValueError
        If series is empty or contains missing values.
    """

    if not isinstance(prices, pd.Series):
        raise TypeError("prices must be a pandas Series.")

    if prices.empty:
        raise ValueError("Price series cannot be empty.")

    if prices.isnull().any():
        raise ValueError("Price series contains missing values.")

    if len(prices) < 2:
        raise ValueError("Price series must contain at least two observations.")