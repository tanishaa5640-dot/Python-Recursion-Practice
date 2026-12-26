
def is_power_of_three(n):
    # Base case
    if n <= 0:
        return False

    if n == 1:
        return True

    # Check divisibility
    if n % 3 != 0:
        return False

    # Recursive case
    return is_power_of_three(n // 3)


print(is_power_of_three(27))
print(is_power_of_three(10))
