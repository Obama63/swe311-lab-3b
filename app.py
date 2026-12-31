def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("a and b must be numbers")
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("a and b must be numbers")
    return a + b


def subtract(a, b):
    for x in (a, b):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("a and b must be numbers")
    return a - b
