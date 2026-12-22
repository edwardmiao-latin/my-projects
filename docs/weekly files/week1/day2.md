##If-Else

1. Choose a number.
2. Your test grade.

choose = input("Choose an integer between 1 and 30: ")

```python
def score_grade():
    try:
        value = float(choose)
    except ValueError:
        print("This is not an integer between 1 and 30.")
        return

    if not value.is_integer():
        print("This is not an integer between 1 and 30.")
        return

    number = int(value)

    if number < 1:
        print("This number is smaller than 1.")
    elif number > 30:
        print("This number is larger than 30.")
    else:
        print(f"Welcome, please go to the group of people that also chose {number}.")


score_grade()

raw_score = input("What is your highest math grade, in percent? ")

def scorer():
    try:
        score = float(raw_score)
    except ValueError:
        print("This is not a number score.")
        return

    if score.is_integer():
        display_score = int(score)
    else:
        display_score = score

    if score < 0:
        print("This is not a possible grade.")
    elif score >= 105:
        print("This is not a possible score.")
    elif score >= 100:
        print(f"Wow, a {display_score}! An A+!")
    elif score >= 98:
        print("Wow! An A+!")
    elif score >= 93:
        print("Good job, an A!")
    elif score >= 90:
        print("Okay, an A-. Not bad.")
    elif score >= 87:
        print("A B+. Not exactly that bad.")
    elif score >= 83:
        print("A B. Maybe you need to talk to your teacher on how to improve your grade.")
    else:
        print("You need to talk to your teacher on how to improve your grade.")

scorer()
```