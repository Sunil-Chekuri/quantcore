import pandas as pd
import pytest

from quantcore.utils.validation import validate_price_series


from quantcore.metrics.returns import daily_return


def test_daily_return_basic():

    prices = pd.Series([100, 110, 121])

    returns = daily_return(prices)

    assert returns.iloc[0] != returns.iloc[0]   # NaN

    assert round(returns.iloc[1], 2) == 0.10

    assert round(returns.iloc[2], 2) == 0.10


def test_daily_return_decline():

    prices = pd.Series([100, 90])

    returns = daily_return(prices)

    assert round(returns.iloc[1], 2) == -0.10

def test_valid_series():

    prices = pd.Series([100, 101, 102])

    validate_price_series(prices)


def test_empty_series():

    prices = pd.Series(dtype=float)

    with pytest.raises(ValueError):
        validate_price_series(prices)


def test_missing_values():

    prices = pd.Series([100, None, 101])

    with pytest.raises(ValueError):
        validate_price_series(prices)


def test_invalid_type():

    with pytest.raises(TypeError):
        validate_price_series([1, 2, 3])