
def is_power_of_two(n):
    # Base case
    if n <= 0:
        return False

    if n == 1:
        return True

    # If n is not divisible by 2
    if n % 2 != 0:
        return False

    # Recursive case
    return is_power_of_two(n // 2)


print(is_power_of_two(8))
print(is_power_of_two(10))
