"""
Global constants used across the QuantCore library.
"""

from __future__ import annotations

# ---------------------------------------------------------------------
# Trading Calendar
# ---------------------------------------------------------------------

TRADING_DAYS_PER_YEAR: int = 252
TRADING_WEEKS_PER_YEAR: int = 52
TRADING_MONTHS_PER_YEAR: int = 12

# ---------------------------------------------------------------------
# Default Financial Values
# ---------------------------------------------------------------------

DEFAULT_RISK_FREE_RATE: float = 0.0

# ---------------------------------------------------------------------
# Numerical Stability
# ---------------------------------------------------------------------

EPSILON: float = 1e-10