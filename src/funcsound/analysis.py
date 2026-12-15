"""Load tabular series and describe them before sonification."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from .checks import _as_1d_float, _require_int, _require_path, _require_text
from .types import Curve


def _axis_from_column(column, name):
    """Convert a numeric or datetime column into a float axis."""
    if not isinstance(column, pd.Series):
        column = pd.Series(column)
    if pd.api.types.is_numeric_dtype(column):
        values = column.to_numpy(dtype=float)
        if not np.all(np.isfinite(values)):
            raise ValueError(f'{name} must contain only finite numbers')
    elif pd.api.types.is_datetime64_any_dtype(column):
        origin = column.iloc[0]
        values = (column - origin).dt.total_seconds().to_numpy(dtype=float)
    else:
        numeric = pd.to_numeric(column, errors='coerce')
        if numeric.notna().all():
            values = numeric.to_numpy(dtype=float)
        else:
            dates = pd.to_datetime(column, errors='coerce')
            if dates.isna().any():
                raise ValueError(f'{name} must be numeric or datetime')
            origin = dates.iloc[0]
            values = (dates - origin).dt.total_seconds().to_numpy(dtype=float)
    if values.size >= 2 and np.any(np.diff(values) < 0):
        raise ValueError(f'{name} must not decrease')
    return values


def series_to_curve(frame, value_column, x_column=None):
    """Build a Curve from a DataFrame column.

    Parameters
    ----------
    frame : pandas.DataFrame
        Table that holds the series.
    value_column : str
        Name of the numeric column used as ``y``.
    x_column : str or None, optional
        Numeric or datetime column used as ``x``. When omitted, ``x`` is the
        row position ``0, 1, 2, ...``. Datetime values become seconds from
        the first row.

    Returns
    -------
    Curve
        Sampled series.

    Raises
    ------
    TypeError
        If ``frame`` is not a DataFrame.
    ValueError
        If a column is missing, not numeric, unsorted, or shorter than two rows.

    Examples
    --------
    >>> import pandas as pd
    >>> frame = pd.DataFrame({'t': [0, 1, 2], 'v': [1.0, 3.0, 2.0]})
    >>> curve = series_to_curve(frame, 'v', 't')
    >>> float(curve.y[1])
    3.0
    """
    if not isinstance(frame, pd.DataFrame):
        raise TypeError('frame must be a pandas DataFrame')
    if len(frame) < 2:
        raise ValueError('frame must contain at least 2 rows')
    value_column = _require_text(value_column, 'value_column')
    if value_column not in frame.columns:
        raise ValueError(f'column not found: {value_column}')
    y = pd.to_numeric(frame[value_column], errors='coerce')
    if y.isna().any():
        raise ValueError(f'{value_column} contains non-numeric values')
    if x_column is None:
        x = np.arange(len(frame), dtype=float)
    else:
        x_column = _require_text(x_column, 'x_column')
        if x_column not in frame.columns:
            raise ValueError(f'column not found: {x_column}')
        x = _axis_from_column(frame[x_column], x_column)
    return Curve(x, y.to_numpy(dtype=float))


def load_series(path, value_column, x_column=None):
    """Read a CSV file and return one column as a Curve.

    Parameters
    ----------
    path : str or pathlib.Path
        Existing CSV file.
    value_column : str
        Numeric column used as ``y``.
    x_column : str or None, optional
        Numeric or datetime column used as ``x``.

    Returns
    -------
    Curve
        Sampled series.

    Raises
    ------
    TypeError
        If ``path`` is not a path.
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the table or the requested columns are invalid.

    Examples
    --------
    >>> import os, tempfile
    >>> import pandas as pd
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = os.path.join(folder, 'series.csv')
    ...     pd.DataFrame({'t': [0, 1, 2], 'v': [1.0, 3.0, 2.0]}).to_csv(
    ...         target, index=False)
    ...     curve = load_series(target, 'v', 't')
    >>> curve.y.tolist()
    [1.0, 3.0, 2.0]

    The bundled BTCUSDT candles can be loaded from a clone of this
    repository with ``load_series('examples/data/btcusdt_30m.csv.gz',
    'Close')``.
    """
    path = _require_path(path, 'path')
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f'file not found: {file_path}')
    frame = pd.read_csv(file_path, encoding='utf-8')
    return series_to_curve(frame, value_column, x_column)


def summarize_series(values):
    """Describe a numeric series with pandas and SciPy.

    Parameters
    ----------
    values : array-like
        Finite one-dimensional samples. At least four values are required
        so that sample skewness and kurtosis are defined.

    Returns
    -------
    pandas.DataFrame
        One row with the usual ``describe`` fields plus ``skewness`` and
        ``kurtosis`` (unbiased SciPy estimates).

    Raises
    ------
    TypeError
        If ``values`` is not numeric.
    ValueError
        If fewer than four finite samples are provided.

    Examples
    --------
    >>> summary = summarize_series([1.0, 2.0, 3.0, 4.0, 5.0])
    >>> float(summary.loc[0, 'mean'])
    3.0
    """
    array = _as_1d_float(values, 'values')
    if array.size < 4:
        raise ValueError('values must contain at least 4 samples')
    row = pd.Series(array).describe().to_dict()
    row['skewness'] = float(stats.skew(array, bias=False))
    row['kurtosis'] = float(stats.kurtosis(array, bias=False))
    return pd.DataFrame([row])


def rolling_mean(values, window):
    """Smooth a series with a trailing moving average.

    Parameters
    ----------
    values : array-like
        Finite one-dimensional samples.
    window : int
        Window length in samples. The first windows are shortened so the
        result stays finite and has the same length as ``values``.

    Returns
    -------
    numpy.ndarray
        Smoothed values.

    Raises
    ------
    TypeError
        If ``values`` is not numeric or ``window`` is not an int.
    ValueError
        If the window is shorter than 1 or longer than the series.

    Examples
    --------
    >>> rolling_mean([1.0, 2.0, 3.0, 4.0], 2).tolist()
    [1.0, 1.5, 2.5, 3.5]
    """
    array = _as_1d_float(values, 'values')
    window = _require_int(window, 'window', minimum=1)
    if window > array.size:
        raise ValueError('window must not exceed the series length')
    smoothed = pd.Series(array).rolling(window, min_periods=1).mean()
    return smoothed.to_numpy(dtype=float)
