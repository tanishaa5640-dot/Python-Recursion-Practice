
def tribonacci(n):
    # Base cases
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    # Recursive case
    return (tribonacci(n - 1)
            + tribonacci(n - 2)
            + tribonacci(n - 3))


print(tribonacci(4))
