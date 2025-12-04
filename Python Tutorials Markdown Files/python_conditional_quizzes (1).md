# Python Conditional Statements Pop Quizzes

## Quiz 1: Basic if Statement

**English:** What will this code output?  
**Korean:** 다음 코드의 출력 결과는 무엇입니까?

```python
x = 15
if x > 10:
    print("Greater than 10")
print("Done")
```

---

## Quiz 2: if-else Statement

**English:** What will this code print?  
**Korean:** 다음 코드의 출력은 무엇입니까?

```python
age = 16
if age >= 18:
    print("Adult")
else:
    print("Minor")
```

---

## Quiz 3: Boolean Conditions

**English:** What is the output?  
**Korean:** 다음 코드의 출력은?

```python
is_sunny = True
if is_sunny:
    print("Wear sunglasses")
else:
    print("Take an umbrella")
```

---

## Quiz 4: Multiple Conditions with elif

**English:** What will be printed?  
**Korean:** 출력 결과는?

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

---

## Quiz 5: String Comparison

**English:** What is the output?  
**Korean:** 다음의 출력은?

```python
color = "red"
if color == "blue":
    print("Sky color")
elif color == "red":
    print("Fire color")
else:
    print("Other color")
```

**Answer:** Fire color

---

## Quiz 6: Logical AND Operator

**English:** What will this code output?  
**Korean:** 이 코드의 출력은?

```python
temperature = 25
humidity = 60
if temperature > 20 and humidity < 70:
    print("Perfect weather")
else:
    print("Not ideal weather")
```

---

## Quiz 7: Logical OR Operator

**English:** What is printed?  
**Korean:** 출력 결과는?

```python
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")
```

---

## Quiz 8: NOT Operator

**English:** What will be the output?  
**Korean:** 출력은 무엇입니까?

```python
is_raining = False
if not is_raining:
    print("Go for a walk")
else:
    print("Stay inside")
```

---

## Quiz 9: Nested if Statements

**English:** What does this code print?  
**Korean:** 이 코드는 무엇을 출력합니까?

```python
number = 12
if number > 0:
    if number % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    print("Not positive")
```

---

## Quiz 10: Multiple elif Statements

**English:** What is the output?  
**Korean:** 출력 결과는?

```python
grade = 7
if grade <= 6:
    print("Elementary")
elif grade <= 9:
    print("Middle school")
elif grade <= 12:
    print("High school")
else:
    print("College")
```

---

## Quiz 11: Comparison Operators

**English:** What will this print?  
**Korean:** 이것의 출력은?

```python
a = 10
b = 20
if a != b:
    print("Different values")
    if a < b:
        print("a is smaller")
```

---

## Quiz 12: Combining Conditions

**English:** What is the final output?  
**Korean:** 최종 출력은?

```python
x = 15
y = 25
if x > 10 and y > 20:
    print("Both conditions true")
    if x + y > 35:
        print("Sum is large")
    else:
        print("Sum is small")
else:
    print("Conditions not met")
```