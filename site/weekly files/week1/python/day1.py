def calculate_factorial(n):
    """Return the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * calculate_factorial(n - 1)


if __name__ == "__main__":
    number = 5
    result = calculate_factorial(number)
    print(f"The factorial of {number} is {result}")