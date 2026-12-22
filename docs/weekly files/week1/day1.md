## Basic Example

Here is a simple Python script that defines a function to calculate the factorial of a number and prints the result:

```python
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
```

## Inline Code

For short references to Python variables, functions, or keywords within a sentence, wrap them in single backticks:

* Use the `print()` function to display output.
* The variable `result` stores the calculated value.