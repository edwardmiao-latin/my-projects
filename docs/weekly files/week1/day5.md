**Lambda**

```python
nums = [5, 7, 4, 9, 2, 11, 8, 10, 6, 12]

greater_than_5 = list(filter(lambda x: x > 5, nums))

print(greater_than_5)

print("This uses lambda with list().")

double = list(map(lambda y: y * 2, nums))

print(double)

print ("This is an example of lambda with map().")
```