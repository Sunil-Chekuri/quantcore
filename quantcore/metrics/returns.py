"""
Return-related financial metrics.

This module contains functions for computing various return metrics
from historical price data.
"""

from __future__ import annotations

import pandas as pd

from quantcore.utils.validation import validate_price_series


def daily_return(prices: pd.Series) -> pd.Series:
    """
    Compute simple daily percentage returns.

    Formula
    -------
        (P_t - P_{t-1}) / P_{t-1}

    Parameters
    ----------
    prices : pd.Series
        Historical asset prices.

    Returns
    -------
    pd.Series
        Daily percentage returns.
    """

    validate_price_series(prices)

    return prices.pct_change()


def cumulative_return(prices: pd.Series) -> float:
    """To be implemented."""
    raise NotImplementedError


def annual_return(prices: pd.Series) -> float:
    """To be implemented."""
    raise NotImplementedError


def cagr(prices: pd.Series) -> float:
    """To be implemented."""
    raise NotImplementedError


def rolling_return(
    prices: pd.Series,
    window: int,
) -> pd.Series:
    """To be implemented."""
    raise NotImplementedError


def log_return(prices: pd.Series) -> pd.Series:
    """To be implemented."""
    raise NotImplementedError