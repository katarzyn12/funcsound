from pathlib import Path

import pandas as pd
import pytest

from funcsound import load_series, rolling_mean, series_to_curve, summarize_series

DATA = Path(__file__).parents[1] / 'examples' / 'data' / 'daily-min-temperatures.csv'
BTC = Path(__file__).parents[1] / 'examples' / 'data' / 'btcusdt_30m.csv.gz'


def test_series_to_curve_reads_numeric_columns():
    frame = pd.DataFrame({'t': [0, 1, 2], 'v': [1.0, 3.0, 2.0]})
    curve = series_to_curve(frame, 'v', 't')
    assert curve.y[1] == pytest.approx(3.0)
    assert curve.x[-1] == pytest.approx(2.0)


def test_series_to_curve_rejects_missing_column():
    frame = pd.DataFrame({'v': [1.0, 2.0]})
    with pytest.raises(ValueError):
        series_to_curve(frame, 'missing')


def test_summarize_mean():
    summary = summarize_series([1.0, 2.0, 3.0, 4.0, 5.0])
    assert summary.loc[0, 'mean'] == pytest.approx(3.0)
    assert 'skewness' in summary.columns
    assert 'kurtosis' in summary.columns


def test_rolling_mean_window():
    assert rolling_mean([1.0, 2.0, 3.0, 4.0], 2).tolist() == pytest.approx([1.0, 1.5, 2.5, 3.5])


def test_rolling_mean_rejects_long_window():
    with pytest.raises(ValueError):
        rolling_mean([1.0, 2.0], 3)


def test_load_btcusdt_30m():
    curve = load_series(BTC, 'Close', 'Date')
    assert len(curve.y) == 163242
    assert curve.y[0] == pytest.approx(4261.45)
    assert curve.y[-1] == pytest.approx(46637.53)
    assert curve.x[1] == pytest.approx(1800.0)


def test_load_melbourne_temperatures():
    curve = load_series(DATA, 'Temp', 'Date')
    assert len(curve.y) > 3000
    assert curve.y[0] == pytest.approx(20.7)
    assert curve.x[0] == pytest.approx(0.0)
    assert curve.x[1] == pytest.approx(86400.0)
