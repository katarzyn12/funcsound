"""Turn a one-variable formula into a numeric callable."""

import re

import sympy as sp

_ALLOWED = re.compile(r'^[0-9a-zA-Z_+\-*/^().,\s]+$')


def parse_function(expr):
    """Parse an expression in the variable ``x``.

    ``^`` is accepted as a power operator. The character set is restricted,
    and any symbol other than ``x`` is rejected.

    Parameters
    ----------
    expr : str
        Formula such as ``sin(x)`` or ``x^2``.

    Returns
    -------
    callable
        A NumPy-aware function of one argument.

    Raises
    ------
    TypeError
        If ``expr`` is not a string.
    ValueError
        If the formula is empty, contains forbidden characters, cannot be
        parsed, or uses a variable other than ``x``.

    Examples
    --------
    >>> fn = parse_function('x^2 + 1')
    >>> float(fn(3))
    10.0
    """
    if not isinstance(expr, str):
        raise TypeError('expr must be a str')
    if not expr.strip():
        raise ValueError('expression must be a non-empty string')
    if not _ALLOWED.match(expr) or '__' in expr:
        raise ValueError('expression contains unsupported characters')
    x = sp.symbols('x')
    try:
        parsed = sp.sympify(expr.replace('^', '**'), locals={'x': x})
    except (sp.SympifyError, SyntaxError, TypeError, ValueError) as exc:
        raise ValueError(f'could not parse expression: {exc}') from exc
    extra = parsed.free_symbols - {x}
    if extra:
        names = ', '.join(sorted(str(symbol) for symbol in extra))
        raise ValueError(f'only the variable x is allowed, found: {names}')
    return sp.lambdify(x, parsed, modules='numpy')
