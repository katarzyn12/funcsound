import re
import sympy as sp

_ALLOWED = re.compile(r"^[0-9a-zA-Z_+\-*/^().,\s]+$")


def parse_function(expr: str):
    if not isinstance(expr, str) or not expr.strip():
        raise ValueError("Формула порожня")
    if not _ALLOWED.match(expr) or "__" in expr:
        raise ValueError("Формула містить недопустимі символи")
    x = sp.symbols("x")
    try:
        f = sp.sympify(expr.replace("^", "**"), locals={"x": x})
    except (sp.SympifyError, SyntaxError, TypeError, ValueError) as e:
        raise ValueError(f"Не вдалося розібрати формулу: {e}")
    extra = f.free_symbols - {x}
    if extra:
        names = ", ".join(sorted(str(s) for s in extra))
        raise ValueError(f"Дозволена лише змінна x, знайдено: {names}")
    return sp.lambdify(x, f, modules="numpy")
