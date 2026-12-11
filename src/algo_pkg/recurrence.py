"""Итеративно вычисляет n-е число Фибоначчи."""
def fib_iterative(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError
    if n < 0:
        raise ValueError
    a, b = 0, 1
    for _ in range(n):
        x = a + b
        a = b
        b = x
    return a

"""Рекурсивно вычисляет n-е число Фибоначчи."""
def fib_recursive(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError
    if n < 0:
        raise ValueError
    if n<=1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)
    
    