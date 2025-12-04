# Python Conditional Statements Advanced Pop Quizzes

## Quiz 1: Complex Logical Operations

**English:** What will this code output?  
**Korean:** 다음 코드의 출력 결과는 무엇입니까?

```python
x = 8
y = 12
z = 5
if (x > 5 and y < 15) or (z > 10 and x < 10):
    print("Condition A")
elif x + y > 20 and z < 8:
    print("Condition B")
else:
    print("Condition C")
```

---

## Quiz 2: Nested Conditions with Multiple Levels

**English:** What does this code print?  
**Korean:** 이 코드는 무엇을 출력합니까?

```python
age = 25
income = 45000
credit_score = 720
if age >= 18:
    if income >= 40000:
        if credit_score >= 700:
            print("Loan approved")
            if credit_score >= 750:
                print("Premium rate")
            else:
                print("Standard rate")
        else:
            print("Credit check required")
    else:
        print("Income too low")
else:
    print("Age requirement not met")
```

---

## Quiz 3: Complex String and Number Conditions

**English:** What is the output?  
**Korean:** 출력은 무엇입니까?

```python
username = "admin"
password = "12345"
attempts = 2
max_attempts = 3
if username == "admin" and len(password) >= 8:
    print("Strong admin login")
elif username == "admin" and len(password) < 8:
    if attempts < max_attempts:
        print("Weak password warning")
    else:
        print("Account locked")
elif username != "admin" and attempts >= max_attempts:
    print("Too many failed attempts")
else:
    print("Invalid credentials")
```

---

## Quiz 4: Mathematical Conditions with Edge Cases

**English:** What will be printed?  
**Korean:** 무엇이 출력될까요?

```python
num = 0
divisor = 3
if num != 0 and num % divisor == 0:
    print("Divisible by", divisor)
elif num == 0:
    print("Zero detected")
    if divisor != 0:
        print("Division by zero avoided")
else:
    remainder = num % divisor
    if remainder == 1:
        print("Remainder is 1")
    elif remainder == 2:
        print("Remainder is 2")
```

---

## Quiz 5: Complex Boolean Logic

**English:** What is the final output?  
**Korean:** 최종 출력은 무엇입니까?

```python
is_weekend = True
weather = "sunny"
temperature = 22
has_money = False
if is_weekend and (weather == "sunny" or weather == "cloudy"):
    if temperature > 20 and temperature < 30:
        if has_money:
            print("Perfect day for activities")
        else:
            print("Good day but no budget")
    else:
        print("Temperature not ideal")
elif not is_weekend:
    print("Working day")
else:
    print("Bad weather weekend")
```

---

## Quiz 6: List and Range Conditions

**English:** What does this code output?  
**Korean:** 이 코드의 출력은?

```python
grades = [85, 92, 78, 96, 88]
student_id = 12345
if len(grades) >= 5:
    average = sum(grades) / len(grades)
    if average >= 90:
        print("Excellent performance")
    elif average >= 80:
        print("Good performance")
        if student_id % 2 == 1:
            print("Odd ID bonus")
    else:
        print("Needs improvement")
else:
    print("Insufficient grades")
```

---

## Quiz 7: Multiple Variable Dependencies

**English:** What will this print?  
**Korean:** 이것은 무엇을 출력할까요?

```python
role = "manager"
department = "IT"
experience = 7
salary = 75000
if role == "manager":
    if department in ["IT", "Finance", "Marketing"]:
        if experience >= 5 and salary >= 70000:
            print("Senior manager")
            if experience >= 10:
                print("Executive track")
        elif experience >= 3:
            print("Mid-level manager")
        else:
            print("Junior manager")
    else:
        print("Department not recognized")
else:
    print("Non-management role")
```

---

## Quiz 8: Complex Conditional with Functions

**English:** What is the output?  
**Korean:** 출력 결과는?

```python
text = "Hello World"
if len(text) > 10:
    if text.isupper():
        print("Long uppercase text")
    elif text.islower():
        print("Long lowercase text")
    elif text.istitle():
        print("Long title case text")
    else:
        print("Long mixed case text")
elif len(text) > 5:
    if " " in text:
        print("Medium text with spaces")
    else:
        print("Medium text without spaces")
else:
    print("Short text")
```

---

## Quiz 9: Logical Operators with Precedence

**English:** What does this code print?  
**Korean:** 이 코드는 무엇을 출력합니까?

```python
a = 10
b = 5
c = 15
d = 20
if a > b and c > d or a + b > c:
    print("First condition")
    if not (a < b or c < d):
        print("Second condition")
elif a == b or b > c and d > a:
    print("Third condition")
else:
    print("Fourth condition")
```

---

## Quiz 10: Complex Data Validation

**English:** What will be the output?  
**Korean:** 출력은 무엇이 될까요?

```python
email = "user@example.com"
phone = "123-456-7890"
age = 28
if "@" in email and "." in email:
    if len(phone) >= 10 and "-" in phone:
        if 18 <= age <= 65:
            print("Valid registration")
            if age >= 21:
                print("Full access granted")
            else:
                print("Restricted access")
        else:
            print("Age verification failed")
    else:
        print("Invalid phone format")
else:
    print("Invalid email format")
```

---

## Quiz 11: Multiple Condition Chains

**English:** What is printed?  
**Korean:** 무엇이 출력됩니까?

```python
score = 87
attendance = 0.92
participation = True
extra_credit = 5
final_score = score + (extra_credit if participation else 0)
if final_score >= 90 and attendance >= 0.9:
    print("Grade: A")
elif final_score >= 80:
    if attendance >= 0.85:
        print("Grade: B")
    elif attendance >= 0.75:
        print("Grade: B-")
    else:
        print("Grade: C due to attendance")
elif final_score >= 70 and participation:
    print("Grade: C+")
else:
    print("Grade: Below C")
```

---

## Quiz 12: Advanced Problem Solving

**English:** What is the final output?  
**Korean:** 최종 출력은?

```python
inventory = {"apples": 15, "bananas": 8, "oranges": 22}
order = {"apples": 10, "bananas": 12, "oranges": 5}
total_items = sum(inventory.values())
if total_items >= 40:
    can_fulfill = True
    for item, quantity in order.items():
        if inventory.get(item, 0) < quantity:
            can_fulfill = False
            break
    if can_fulfill:
        print("Order fulfilled")
        remaining = sum(inventory.values()) - sum(order.values())
        if remaining >= 20:
            print("Good stock remaining")
        else:
            print("Low stock warning")
    else:
        print("Insufficient stock for some items")
else:
    print("Total inventory too low")
```

---