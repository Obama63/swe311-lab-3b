def check_numbers(a, b):
    for x in (a, b):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("a and b must be numbers")


def add(a, b):
    check_numbers(a, b)
    return a + b


def subtract(a, b):
    check_numbers(a, b)
    return a - b
