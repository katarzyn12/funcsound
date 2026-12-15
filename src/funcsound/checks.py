"""Input checks and the check_bounds decorator."""

import inspect
from functools import wraps
from pathlib import Path

import numpy as np


def _is_real(value):
    """Return True when value is a real number and not a bool."""
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float, np.integer, np.floating))


def _require_real(value, name, minimum=None, maximum=None, exclusive_min=False):
    """Raise when value is not a real number inside the requested bounds."""
    if not _is_real(value):
        raise TypeError(f'{name} must be a real number')
    number = float(value)
    if not np.isfinite(number):
        raise ValueError(f'{name} must be finite')
    if minimum is not None:
        if exclusive_min and number <= minimum:
            raise ValueError(f'{name} must be > {minimum}')
        if not exclusive_min and number < minimum:
            raise ValueError(f'{name} must be >= {minimum}')
    if maximum is not None and number > maximum:
        raise ValueError(f'{name} must be <= {maximum}')
    return number


def _require_int(value, name, minimum=None, maximum=None):
    """Raise when value is not an int inside the requested bounds."""
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise TypeError(f'{name} must be an int')
    number = int(value)
    if minimum is not None and number < minimum:
        raise ValueError(f'{name} must be >= {minimum}')
    if maximum is not None and number > maximum:
        raise ValueError(f'{name} must be <= {maximum}')
    return number


def _require_text(value, name):
    """Raise when value is not a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name} must be a non-empty string')
    return value


def _require_path(value, name):
    """Raise when value is not a usable file path."""
    if isinstance(value, Path):
        text = str(value)
    elif isinstance(value, str):
        text = value
    else:
        raise TypeError(f'{name} must be a path')
    if not text.strip():
        raise ValueError(f'{name} must be a non-empty path')
    return text


def _require_parent(path):
    """Raise when the parent directory of path does not exist."""
    parent = Path(path).expanduser().parent
    if str(parent) not in ('', '.') and not parent.exists():
        raise FileNotFoundError(f'directory not found: {parent}')


def _output_path(path):
    """Save a relative path inside examples/output."""
    destination = Path(path).expanduser()
    if destination.is_absolute():
        return destination
    root = Path(__file__).resolve().parents[2]
    output = root / 'examples' / 'output'
    if destination.parts[:2] == ('examples', 'output'):
        resolved = (root / destination).resolve()
    else:
        resolved = (output / destination).resolve()
    if resolved != output.resolve() and output.resolve() not in resolved.parents:
        raise ValueError('path must stay inside examples/output')
    resolved.parent.mkdir(parents=True, exist_ok=True)
    return resolved


def _as_1d_float(values, name):
    """Return values as a finite one-dimensional float array."""
    if isinstance(values, (str, bytes)):
        raise TypeError(f'{name} must be a numeric sequence')
    try:
        array = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise TypeError(f'{name} must be a numeric sequence') from exc
    if array.ndim != 1:
        raise ValueError(f'{name} must be one-dimensional')
    if array.size == 0:
        raise ValueError(f'{name} must not be empty')
    if not np.all(np.isfinite(array)):
        raise ValueError(f'{name} must contain only finite numbers')
    return array


def _frame_count(duration, sample_rate):
    """Return how many frames duration and sample_rate produce."""
    frames = int(float(duration) * int(sample_rate))
    if frames < 1:
        raise ValueError('duration and sample rate must produce at least 1 frame')
    return frames


def _require_curve(curve):
    """Raise unless curve is a Curve instance."""
    from .types import Curve
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    return curve


def check_bounds(lower, upper):
    """Decorate a callable so one argument stays strictly below another.

    Parameters
    ----------
    lower : str
        Name of the lower-bound parameter.
    upper : str
        Name of the upper-bound parameter.

    Returns
    -------
    callable
        A decorator that checks the bound before the call.

    Raises
    ------
    TypeError
        If either bound is not a real number.
    ValueError
        If the lower bound is greater than or equal to the upper bound.

    Examples
    --------
    >>> @check_bounds('start', 'stop')
    ... def segment(start, stop):
    ...     return stop - start
    >>> segment(0, 2)
    2
    """

    def decorator(fn):
        """Wrap fn with the bound check."""
        signature = inspect.signature(fn)

        @wraps(fn)
        def wrapper(*args, **kwargs):
            """Validate the two bounds, then call fn."""
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()
            lo = bound.arguments[lower]
            hi = bound.arguments[upper]
            if not _is_real(lo):
                raise TypeError(f'{lower} must be a real number')
            if not _is_real(hi):
                raise TypeError(f'{upper} must be a real number')
            if float(lo) >= float(hi):
                raise ValueError(f'{lower} must be less than {upper}')
            return fn(*args, **kwargs)

        return wrapper

    return decorator
