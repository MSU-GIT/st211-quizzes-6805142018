def is_even(n):
    return n % 2 == 0


def factorial(n):
    if not isinstance(n, int):
        raise TypeError("Factorial input must be an integer")
    if n < 0:
        raise ValueError("Negative not allowed")

    result = 1
    for value in range(2, n + 1):
        result *= value
    return result
