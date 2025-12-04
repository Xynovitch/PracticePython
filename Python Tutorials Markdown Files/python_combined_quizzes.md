# Python Combined Concepts Pop Quizzes
## (Operators, Conditionals, f-strings, format() function)

## Quiz 1: Basic f-string with Conditional

**English:** What will this code output?  
**Korean:** 다음 코드의 출력 결과는 무엇입니까?

```python
age = 17
name = "Alice"
status = "adult" if age >= 18 else "minor"
print(f"{name} is a {status}")
```

---

## Quiz 2: format() with Mathematical Operators

**English:** What does this code print?  
**Korean:** 이 코드는 무엇을 출력합니까?

```python
price = 25.99
tax_rate = 0.08
total = price * (1 + tax_rate)
print("Total cost: ${:.2f}".format(total))
```

---

## Quiz 3: f-string with Float Formatting

**English:** What is the output?  
**Korean:** 출력은 무엇입니까?

```python
pi = 3.14159265359
radius = 5
area = pi * radius ** 2
print(f"Area of circle: {area:.3f} square units")
```

---

## Quiz 4: String Alignment with format()

**English:** What will be printed?  
**Korean:** 무엇이 출력될까요?

```python
items = ["Apple", "Banana", "Orange"]
prices = [1.20, 0.80, 1.50]
for i in range(len(items)):
    if prices[i] > 1.00:
        print("{:<10} ${:>6.2f} EXPENSIVE".format(items[i], prices[i]))
    else:
        print("{:<10} ${:>6.2f} CHEAP".format(items[i], prices[i]))
```

---

## Quiz 5: f-string with Conditional Logic

**English:** What is the final output?  
**Korean:** 최종 출력은 무엇입니까?

```python
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
percentage = score / 100
print(f"Score: {score:03d} | Grade: {grade} | Percentage: {percentage:.1%}")
```

---

## Quiz 6: Complex format() with Operators

**English:** What does this code output?  
**Korean:** 이 코드의 출력은?

```python
base = 10
exponent = 3
result = base ** exponent
print("Result: {:,} ({} raised to the power of {})".format(result, base, exponent))
if result > 500:
    print("Large number: {:e}".format(result))
```

---

## Quiz 7: f-string with String Operations

**English:** What will this print?  
**Korean:** 이것은 무엇을 출력할까요?

```python
first_name = "john"
last_name = "DOE"
full_name = f"{first_name.capitalize()} {last_name.lower()}"
length = len(full_name)
print(f"Name: {full_name:^20}")
print(f"Length: {length} characters")
```

---

## Quiz 8: Conditional with Multiple Formatting

**English:** What is the output?  
**Korean:** 출력 결과는?

```python
temperature = 23.7
unit = "C"
if unit == "C":
    fahrenheit = temperature * 9/5 + 32
    print("Temperature: {:.1f}°C ({:.1f}°F)".format(temperature, fahrenheit))
    if temperature > 25:
        print(f"Hot day! {temperature:.0f}°C")
    else:
        print(f"Pleasant day! {temperature:.0f}°C")
```

---

## Quiz 9: f-string with Logical Operators

**English:** What does this code print?  
**Korean:** 이 코드는 무엇을 출력합니까?

```python
username = "admin"
password = "12345"
login_attempts = 2
max_attempts = 3
is_valid = len(username) >= 3 and len(password) >= 5
remaining = max_attempts - login_attempts
print(f"User: {username:>10}")
print(f"Valid: {is_valid}")
print(f"Attempts left: {remaining}")
if is_valid and login_attempts < max_attempts:
    print(f"Welcome, {username}!")
else:
    print("Access denied")
```

---

## Quiz 10: Complex Number Formatting

**English:** What will be the output?  
**Korean:** 출력은 무엇이 될까요?

```python
sales_data = [1250.75, 980.20, 1450.90]
total_sales = sum(sales_data)
average_sales = total_sales / len(sales_data)
print("Sales Report")
print("=" * 20)
for i, sale in enumerate(sales_data, 1):
    status = "Above" if sale > average_sales else "Below"
    print("Day {:02d}: ${:8.2f} ({} avg)".format(i, sale, status))
print(f"Total: ${total_sales:,.2f}")
```

---

## Quiz 11: Mixed Formatting with Conditionals

**English:** What is printed?  
**Korean:** 무엇이 출력됩니까?

```python
products = [("Laptop", 999.99, 5), ("Mouse", 25.50, 12), ("Keyboard", 75.00, 0)]
for name, price, stock in products:
    discount = 0.1 if price > 50 else 0.05
    final_price = price * (1 - discount)
    availability = "In Stock" if stock > 0 else "Out of Stock"
    print(f"{name:<10} | ${price:7.2f} -> ${final_price:7.2f} | {availability}")
    if stock == 0:
        print(f"{'':>10} | REORDER NEEDED")
```

---

## Quiz 12: Advanced Combined Concepts

**English:** What is the final output?  
**Korean:** 최종 출력은?

```python
students = [("Alice", 87.5), ("Bob", 92.3), ("Charlie", 78.9)]
class_average = sum(score for _, score in students) / len(students)
print("Student Performance Report")
print("{:<10} {:<8} {:<8} {:<10}".format("Name", "Score", "Grade", "Status"))
print("-" * 40)
for name, score in students:
    grade = "A" if score >= 90 else "B" if score >= 80 else "C"
    status = "Above Avg" if score > class_average else "Below Avg"
    difference = abs(score - class_average)
    print(f"{name:<10} {score:8.1f} {grade:^8} {status:<10}")
    if difference > 5:
        print(f"{'':>10} Difference: {difference:.1f} points")
print(f"\nClass Average: {class_average:.2f}")
```

---