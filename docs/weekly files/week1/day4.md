"Functions"

```python
def square(number):
    squared_number = number ** 2
    return squared_number

square(1)
square(2)
square(3)

def factorial(num):
    if num == 1:
        return 1
    else:
        return (num * factorial(num-1))
factorial(6)
```