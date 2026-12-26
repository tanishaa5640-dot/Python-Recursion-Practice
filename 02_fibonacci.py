
def fib(n):
    # Base case
    if n == 0 or n == 1:
        return n

    # Recursive case
    return fib(n - 1) + fib(n - 2)


print(fib(4))
