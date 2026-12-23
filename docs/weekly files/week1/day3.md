"Pass and Continue"

```python
sports = ["Soccer", "Basketball", "Badmington", "Swimming", "Lacrosse", "Tennis", "Football"]

for sport in sports:
    if "a" in sport.lower():
        continue
    else:
        print(sport)

print("Above uses the 'continue' keyword, and the bottom uses the 'pass' keyword.")

for sport in sports:
    if "a" in sport.lower():
        pass
    else:
        print(sport)

print("Next example.")

for i in range(4):
    if i == 2:
        continue
    print(i, "-> done")

print("Above uses 'continue,' bottom uses 'pass.'")

for i in range(4):
    if i == 2:
        pass
    print(i, "-> done")
```