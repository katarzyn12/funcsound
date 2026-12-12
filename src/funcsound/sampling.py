import numpy as np
from .parser import parse_function
from .types import Curve


def sample_function(expr, x_min, x_max, n=1000) -> Curve:
    if x_min >= x_max:
        raise ValueError("x_min має бути меншим за x_max")
    if n < 2:
        raise ValueError("n має бути не менше 2")
    f = parse_function(expr)
    x = np.linspace(x_min, x_max, n)
    y = np.asarray(f(x), dtype=float) * np.ones_like(x)
    y = np.nan_to_num(y, nan=0.0, posinf=0.0, neginf=0.0)
    return Curve(x, y)
