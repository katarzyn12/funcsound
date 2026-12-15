"""Sample a formula on a uniform grid."""

import numpy as np

from .checks import _require_int, check_bounds
from .parser import parse_function
from .types import Curve


@check_bounds('x_min', 'x_max')
def sample_function(expr, x_min, x_max, n=1000):
    """Evaluate an expression on ``n`` evenly spaced points.

    Non-finite results, including divisions by zero inside the interval,
    are rejected.

    Parameters
    ----------
    expr : str
        Expression in the variable ``x``.
    x_min : float
        Left endpoint of the interval.
    x_max : float
        Right endpoint of the interval.
    n : int, optional
        Number of samples. Must be at least 2.

    Returns
    -------
    Curve
        Arguments and function values.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the interval, sample count, or expression is invalid, or if the
        expression is not finite on the whole grid.

    Examples
    --------
    >>> curve = sample_function('x', 0, 2, 3)
    >>> [float(value) for value in curve.y]
    [0.0, 1.0, 2.0]
    """
    n = _require_int(n, 'n', minimum=2)
    if float(x_min) >= float(x_max):
        raise ValueError('x_min must be less than x_max')
    fn = parse_function(expr)
    x = np.linspace(float(x_min), float(x_max), n)
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        y = np.asarray(fn(x), dtype=float) * np.ones_like(x, dtype=float)
    if y.shape != x.shape or not np.all(np.isfinite(y)):
        raise ValueError('expression is not finite on this interval')
    return Curve(x, y)


def iter_samples(expr, x_min, x_max, n=1000):
    """Yield ``(x, y)`` pairs for an expression.

    Parameters
    ----------
    expr : str
        Expression in the variable ``x``.
    x_min : float
        Left endpoint of the interval.
    x_max : float
        Right endpoint of the interval.
    n : int, optional
        Number of samples. Must be at least 2.

    Returns
    -------
    iterator of tuple of float
        Lazily produced sample positions and function values. The arguments
        are validated when this function is called, not on first iteration.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the expression cannot be sampled on the requested interval.

    Examples
    --------
    >>> pairs = list(iter_samples('x', 0, 1, 2))
    >>> pairs[0]
    (0.0, 0.0)

    Invalid arguments are rejected immediately:

    >>> iter_samples('x', 1, 0)
    Traceback (most recent call last):
        ...
    ValueError: x_min must be less than x_max
    """
    curve = sample_function(expr, x_min, x_max, n)
    return _pairs(curve)


def _pairs(curve):
    """Yield ``(x, y)`` pairs of a curve as plain floats."""
    for x_value, y_value in zip(curve.x, curve.y):
        yield float(x_value), float(y_value)
