import sympy as sp


def parse_function(expr: str):
    x = sp.symbols("x")
    f = sp.sympify(expr, locals={"x": x})
    return sp.lambdify(x, f, modules="numpy")
