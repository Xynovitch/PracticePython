# Python F-strings and Format Function Tutorial
# 파이썬 F-문자열과 Format 함수 튜토리얼

## Table of Contents / 목차
1. [Introduction to String Formatting / 문자열 포매팅 소개](#introduction)
2. [F-strings (Formatted String Literals) / F-문자열](#f-strings)
3. [Format() Method / Format() 메서드](#format-method)
4. [Comparison and Best Practices / 비교와 모범 사례](#comparison)
5. [Advanced Topics / 고급 주제](#advanced-topics)
6. [Practice Exercises / 연습 문제](#practice-exercises)

---

## Introduction to String Formatting / 문자열 포매팅 소개 {#introduction}

**English:** String formatting is the process of inserting variables and values into string templates. Python offers several ways to format strings, with f-strings (Python 3.6+) being the most modern and efficient approach, and the format() method being widely compatible across Python versions.

**한국어:** 문자열 포매팅은 문자열 템플릿에 변수와 값을 삽입하는 과정입니다. 파이썬은 문자열을 포매팅하는 여러 방법을 제공하며, f-문자열(Python 3.6+)이 가장 현대적이고 효율적인 방법이고, format() 메서드는 모든 파이썬 버전에서 널리 호환됩니다.

### Old vs New Methods / 기존 방법 vs 새로운 방법

```python
# Old methods (not recommended) / 기존 방법 (권장하지 않음)
name = "Alice"
age = 25

# % formatting (oldest) / % 포매팅 (가장 오래된 방법)
old_style = "Hello, %s. You are %d years old." % (name, age)
print("Old style:", old_style)

# Modern methods (recommended) / 현대적 방법 (권장)
# format() method / format() 메서드
format_style = "Hello, {}. You are {} years old.".format(name, age)
print("Format method:", format_style)

# f-strings (Python 3.6+) / f-문자열 (Python 3.6+)
f_string_style = f"Hello, {name}. You are {age} years old."
print("F-string:", f_string_style)
```

---

## F-strings (Formatted String Literals) / F-문자열 {#f-strings}

**English:** F-strings are the most modern and readable way to format strings in Python. They are prefixed with 'f' or 'F' and allow you to embed expressions directly inside string literals using curly braces {}.

**한국어:** F-문자열은 파이썬에서 문자열을 포매팅하는 가장 현대적이고 읽기 쉬운 방법입니다. 'f' 또는 'F' 접두사를 사용하며, 중괄호 {}를 사용하여 문자열 리터럴 내에 직접 표현식을 포함할 수 있습니다.

### 1. Basic F-string Usage / 기본 F-문자열 사용법

```python
print("=== Basic F-string Usage ===")

# Simple variable insertion / 간단한 변수 삽입
name = "김철수"
age = 22
city = "Seoul"

greeting = f"안녕하세요! 제 이름은 {name}이고, {age}살입니다."
print(greeting)
# Output: 안녕하세요! 제 이름은 김철수이고, 22살입니다.

location = f"I live in {city}, South Korea."
print(location)
# Output: I live in Seoul, South Korea.

# Multiple variables / 여러 변수
student_info = f"Student: {name}, Age: {age}, City: {city}"
print(student_info)
# Output: Student: 김철수, Age: 22, City: Seoul
```

### 2. Expressions in F-strings / F-문자열 내 표현식

```python
print("\n=== Expressions in F-strings ===")

# Arithmetic operations / 산술 연산
x = 10
y = 20
result = f"{x} + {y} = {x + y}"
print(result)
# Output: 10 + 20 = 30

# String operations / 문자열 연산
first_name = "John"
last_name = "Doe"
full_name = f"Full name: {first_name.upper()} {last_name.upper()}"
print(full_name)
# Output: Full name: JOHN DOE

# Function calls / 함수 호출
import math
radius = 5
circle_area = f"Circle area: {math.pi * radius ** 2:.2f}"
print(circle_area)
# Output: Circle area: 78.54

# Conditional expressions / 조건부 표현식
score = 85
grade = f"Grade: {'Pass' if score >= 60 else 'Fail'}"
print(grade)
# Output: Grade: Pass

# List operations / 리스트 연산
numbers = [1, 2, 3, 4, 5]
summary = f"Numbers: {numbers}, Sum: {sum(numbers)}, Max: {max(numbers)}"
print(summary)
# Output: Numbers: [1, 2, 3, 4, 5], Sum: 15, Max: 5
```

### 3. Number Formatting / 숫자 포매팅

```python
print("\n=== Number Formatting ===")

# Decimal places / 소수점 자리수
pi = 3.141592653589793
print(f"Pi with 2 decimals: {pi:.2f}")     # Output: 3.14
print(f"Pi with 4 decimals: {pi:.4f}")     # Output: 3.1416
print(f"Pi with 6 decimals: {pi:.6f}")     # Output: 3.141593

# Percentage / 퍼센트
ratio = 0.85
print(f"Success rate: {ratio:.1%}")        # Output: 85.0%
print(f"Success rate: {ratio:.2%}")        # Output: 85.00%

# Scientific notation / 과학적 표기법
big_number = 1234567890
print(f"Scientific: {big_number:.2e}")     # Output: 1.23e+09

# Thousands separator / 천 단위 구분자
price = 1234567
print(f"Price: ${price:,}")                # Output: $1,234,567
print(f"Price: ${price:_}")                # Output: $1_234_567 (Python 3.6+)

# Zero padding / 0으로 채우기
number = 42
print(f"Zero padded: {number:05d}")        # Output: 00042
print(f"Zero padded: {number:08d}")        # Output: 00000042

# Signed numbers / 부호 있는 숫자
positive = 123
negative = -456
print(f"Always show sign: {positive:+d}")   # Output: +123
print(f"Always show sign: {negative:+d}")   # Output: -456
```

### 4. String Alignment / 문자열 정렬

```python
print("\n=== String Alignment ===")

text = "Python"
width = 20

# Left alignment (default) / 왼쪽 정렬 (기본값)
print(f"Left:   '{text:<{width}}'")        # Output: 'Python              '

# Right alignment / 오른쪽 정렬
print(f"Right:  '{text:>{width}}'")        # Output: '              Python'

# Center alignment / 가운데 정렬
print(f"Center: '{text:^{width}}'")        # Output: '       Python       '

# Custom fill character / 사용자 정의 채움 문자
print(f"Fill with dots: '{text:.<{width}}'")    # Output: 'Python..............'
print(f"Fill with stars: '{text:*^{width}}'")   # Output: '*******Python*******'

# Truncate long strings / 긴 문자열 잘라내기
long_text = "This is a very long string"
print(f"Truncated: '{long_text:.10}'")     # Output: 'This is a '
```

### Exercise 1: Basic F-strings / 기본 F-문자열 연습
```python
# Exercise 1: Personal Information / 개인 정보
# Create variables and use f-strings to display information
# 변수를 생성하고 f-문자열을 사용하여 정보를 표시하세요

name = "이민수"
age = 20
major = "Computer Science"
gpa = 3.75

# Create an f-string that displays all information in a formatted way
# 모든 정보를 포맷된 방식으로 표시하는 f-문자열을 만드세요
# Write your code here
student_info = # Your f-string here

print(student_info)
# Expected output format: "Student: 이민수, Age: 20, Major: Computer Science, GPA: 3.75"

# Exercise 2: Mathematical Calculations / 수학 계산
length = 15
width = 8

# Calculate area and perimeter using f-strings
# f-문자열을 사용하여 면적과 둘레를 계산하세요
# Write your code here
area_info = # Your f-string here
perimeter_info = # Your f-string here

print(area_info)      # Expected: "Area: 15 × 8 = 120"
print(perimeter_info) # Expected: "Perimeter: 2 × (15 + 8) = 46"
```

---

## Format() Method / Format() 메서드 {#format-method}

**English:** The format() method is a versatile string formatting approach that works with all Python versions. It uses curly braces {} as placeholders and offers powerful formatting options.

**한국어:** format() 메서드는 모든 파이썬 버전에서 작동하는 다양한 문자열 포매팅 방법입니다. 중괄호 {}를 자리 표시자로 사용하며 강력한 포매팅 옵션을 제공합니다.

### 1. Basic Format Usage / 기본 Format 사용법

```python
print("=== Basic Format Usage ===")

# Positional arguments / 위치 인수
name = "Alice"
age = 30
city = "New York"

# Without position specifiers (order matters) / 위치 지정자 없이 (순서가 중요)
message1 = "Hello, {}. You are {} years old and live in {}.".format(name, age, city)
print(message1)
# Output: Hello, Alice. You are 30 years old and live in New York.

# With position specifiers / 위치 지정자 사용
message2 = "Hello, {0}. You are {1} years old and live in {2}.".format(name, age, city)
print(message2)
# Output: Hello, Alice. You are 30 years old and live in New York.

# Reusing arguments / 인수 재사용
message3 = "Hello, {0}! {0}, you are {1} years old.".format(name, age)
print(message3)
# Output: Hello, Alice! Alice, you are 30 years old.

# Different order / 다른 순서
message4 = "Age: {1}, Name: {0}, City: {2}".format(name, age, city)
print(message4)
# Output: Age: 30, Name: Alice, City: New York
```

### 2. Named Parameters / 이름 매개변수

```python
print("\n=== Named Parameters ===")

# Using keyword arguments / 키워드 인수 사용
student = "Student: {name}, Grade: {grade}, Subject: {subject}".format(
    name="Bob", 
    grade="A", 
    subject="Mathematics"
)
print(student)
# Output: Student: Bob, Grade: A, Subject: Mathematics

# Mixed positional and named / 위치 인수와 이름 인수 혼합
mixed = "Hello {0}, your score in {subject} is {1}".format(
    "Charlie", 95, subject="Physics"
)
print(mixed)
# Output: Hello Charlie, your score in Physics is 95

# Using dictionary for named parameters / 딕셔너리를 사용한 이름 매개변수
person = {"name": "David", "age": 25, "job": "Engineer"}
info = "Name: {name}, Age: {age}, Job: {job}".format(**person)
print(info)
# Output: Name: David, Age: 25, Job: Engineer

# Using variables from local scope / 지역 범위의 변수 사용
def create_profile():
    username = "john_doe"
    email = "john@example.com"
    status = "active"
    return "User: {username}, Email: {email}, Status: {status}".format(**locals())

print(create_profile())
# Output: User: john_doe, Email: john@example.com, Status: active
```

### 3. Number Formatting with Format / Format을 사용한 숫자 포매팅

```python
print("\n=== Number Formatting with Format ===")

# Decimal places / 소수점 자리수
value = 123.456789
print("2 decimals: {:.2f}".format(value))    # Output: 123.46
print("4 decimals: {:.4f}".format(value))    # Output: 123.4568

# Percentage / 퍼센트
percentage = 0.567
print("Percentage: {:.1%}".format(percentage))  # Output: 56.7%

# Scientific notation / 과학적 표기법
large_num = 1234567890
print("Scientific: {:.3e}".format(large_num))   # Output: 1.235e+09

# Thousands separator / 천 단위 구분자
price = 9876543
print("With commas: {:,}".format(price))        # Output: 9,876,543

# Binary, Octal, Hexadecimal / 이진수, 8진수, 16진수
number = 255
print("Binary: {:b}".format(number))            # Output: 11111111
print("Octal: {:o}".format(number))             # Output: 377
print("Hexadecimal: {:x}".format(number))       # Output: ff
print("Hexadecimal (upper): {:X}".format(number)) # Output: FF

# Zero padding / 0으로 채우기
num = 42
print("Zero padded: {:05d}".format(num))        # Output: 00042
print("Zero padded hex: {:08X}".format(num))    # Output: 0000002A

# Signed numbers / 부호 있는 숫자
pos_num = 123
neg_num = -456
print("Positive: {:+d}".format(pos_num))        # Output: +123
print("Negative: {:+d}".format(neg_num))        # Output: -456
print("Space for positive: {: d}".format(pos_num))  # Output:  123
```

### 4. String Formatting with Format / Format을 사용한 문자열 포매팅

```python
print("\n=== String Formatting with Format ===")

text = "Python Programming"

# Alignment / 정렬
width = 25
print("Left aligned: '{:<{width}}'".format(text, width=width))
# Output: 'Python Programming    '

print("Right aligned: '{:>{width}}'".format(text, width=width))
# Output: '     Python Programming'

print("Center aligned: '{:^{width}}'".format(text, width=width))
# Output: '  Python Programming   '

# Custom fill characters / 사용자 정의 채움 문자
print("Fill with dots: '{:.<{width}}'".format(text, width=width))
# Output: 'Python Programming.....'

print("Fill with equals: '{:={width}}'".format(text, width=width))
# Output: '=====Python Programming'

print("Center with stars: '{:*^{width}}'".format(text, width=width))
# Output: '***Python Programming**'

# Truncating strings / 문자열 자르기
long_text = "This is a very long string that needs to be truncated"
print("Truncated: '{:.20}'".format(long_text))
# Output: 'This is a very long '

# Combining truncation and alignment / 자르기와 정렬 결합
print("Truncated and centered: '{:^30.15}'".format(long_text))
# Output: '      This is a very       '
```

### 5. Advanced Format Features / 고급 Format 기능

```python
print("\n=== Advanced Format Features ===")

# Accessing object attributes / 객체 속성 접근
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Emma", 28)
info = "Person name: {0.name}, age: {0.age}".format(person)
print(info)
# Output: Person name: Emma, age: 28

# Accessing dictionary items / 딕셔너리 항목 접근
data = {"name": "Frank", "score": 95, "subject": "Math"}
result = "Student {0[name]} scored {0[score]} in {0[subject]}".format(data)
print(result)
# Output: Student Frank scored 95 in Math

# Accessing list items / 리스트 항목 접근
scores = [85, 92, 78, 96, 88]
summary = "Scores: First={0[0]}, Last={0[-1]}, Max={1}".format(scores, max(scores))
print(summary)
# Output: Scores: First=85, Last=88, Max=96

# Custom format specifiers for classes / 클래스용 사용자 정의 형식 지정자
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
    
    def __format__(self, format_spec):
        if format_spec == 'f':
            fahrenheit = self.celsius * 9/5 + 32
            return f"{fahrenheit:.1f}°F"
        elif format_spec == 'c':
            return f"{self.celsius:.1f}°C"
        else:
            return f"{self.celsius:.1f}°C"

temp = Temperature(25)
print("Temperature: {:c} or {:f}".format(temp, temp))
# Output: Temperature: 25.0°C or 77.0°F

# Date and time formatting / 날짜 및 시간 포매팅
from datetime import datetime
now = datetime.now()
formatted_date = "Today is {:%Y-%m-%d %H:%M:%S}".format(now)
print(formatted_date)
# Output: Today is 2024-01-15 14:30:45 (actual date/time will vary)
```

### Exercise 2: Format Method Practice / Format 메서드 연습
```python
# Exercise 2: Product Information / 제품 정보
# Use format() method to create product descriptions
# format() 메서드를 사용하여 제품 설명을 만드세요

products = [
    {"name": "Laptop", "price": 1299.99, "quantity": 5},
    {"name": "Mouse", "price": 29.95, "quantity": 150},
    {"name": "Keyboard", "price": 79.50, "quantity": 75}
]

# Create a formatted string for each product using format()
# format()을 사용하여 각 제품에 대한 포맷된 문자열을 만드세요
# Format: "Product: [NAME] | Price: $[PRICE] | Stock: [QTY] units"
# Write your code here

for product in products:
    formatted_product = # Your format string here
    print(formatted_product)

# Expected output:
# Product: Laptop     | Price: $1299.99 | Stock:   5 units
# Product: Mouse      | Price:   $29.95 | Stock: 150 units
# Product: Keyboard   | Price:   $79.50 | Stock:  75 units
```

---

## Comparison and Best Practices / 비교와 모범 사례 {#comparison}

### Performance Comparison / 성능 비교

```python
print("=== Performance Comparison ===")
import time

# Sample data / 샘플 데이터
name = "Performance Test"
value1 = 123.456
value2 = 789

# Test data for timing / 타이밍 테스트용 데이터
iterations = 100000

# F-string timing / F-문자열 타이밍
start_time = time.time()
for i in range(iterations):
    result = f"Name: {name}, Value1: {value1:.2f}, Value2: {value2}"
f_string_time = time.time() - start_time

# format() timing / format() 타이밍
start_time = time.time()
for i in range(iterations):
    result = "Name: {}, Value1: {:.2f}, Value2: {}".format(name, value1, value2)
format_time = time.time() - start_time

# % formatting timing / % 포매팅 타이밍
start_time = time.time()
for i in range(iterations):
    result = "Name: %s, Value1: %.2f, Value2: %d" % (name, value1, value2)
percent_time = time.time() - start_time

print(f"F-string time: {f_string_time:.4f} seconds")
print(f"format() time: {format_time:.4f} seconds")
print(f"% formatting time: {percent_time:.4f} seconds")
print(f"\nF-strings are {format_time/f_string_time:.1f}x faster than format()")
print(f"F-strings are {percent_time/f_string_time:.1f}x faster than % formatting")
```

### When to Use Each Method / 각 방법을 언제 사용할지

```python
print("\n=== When to Use Each Method ===")

# F-strings: Best for simple formatting (Python 3.6+)
# F-문자열: 간단한 포매팅에 최적 (Python 3.6+)
name = "Alice"
score = 95.5
grade = f"Student {name} scored {score:.1f}%"
print("F-string example:", grade)

# format(): Best for complex formatting or when building template strings
# format(): 복잡한 포매팅이나 템플릿 문자열을 구축할 때 최적
template = "Dear {customer_name}, your order #{order_id} totaling ${total:.2f} has been {status}."

orders = [
    {"customer_name": "John", "order_id": 12345, "total": 299.99, "status": "shipped"},
    {"customer_name": "Jane", "order_id": 12346, "total": 149.50, "status": "processing"}
]

print("\nFormat() examples:")
for order in orders:
    message = template.format(**order)
    print(message)

# format() for internationalization / 국제화를 위한 format()
def get_message(language, **kwargs):
    templates = {
        'en': "Hello {name}, you have {count} new messages.",
        'ko': "안녕하세요 {name}님, {count}개의 새 메시지가 있습니다.",
        'es': "Hola {name}, tienes {count} mensajes nuevos."
    }
    return templates[language].format(**kwargs)

user_data = {"name": "Maria", "count": 3}
print("\nInternationalization examples:")
for lang in ['en', 'ko', 'es']:
    print(f"{lang}: {get_message(lang, **user_data)}")
```

### Best Practices / 모범 사례

```python
print("\n=== Best Practices ===")

# 1. Use f-strings for simple, readable formatting
# 1. 간단하고 읽기 쉬운 포매팅에는 f-문자열 사용
user = "Bob"
age = 25
# Good / 좋음
message = f"User {user} is {age} years old"
print("Good f-string:", message)

# 2. Use format() for templates and complex scenarios
# 2. 템플릿과 복잡한 시나리오에는 format() 사용
email_template = """
Dear {name},

Thank you for your purchase of {item}.
Amount: ${amount:.2f}
Order Date: {date}

Best regards,
{company}
"""

order_info = {
    "name": "Customer",
    "item": "Python Course",
    "amount": 99.99,
    "date": "2024-01-15",
    "company": "EduTech Inc."
}

formatted_email = email_template.format(**order_info)
print("Email template example:")
print(formatted_email)

# 3. Be consistent within your codebase
# 3. 코드베이스 내에서 일관성 유지
print("Consistency is key - choose one method and stick with it!")

# 4. Use meaningful variable names in format strings
# 4. 포맷 문자열에서 의미있는 변수명 사용
# Good / 좋음
product_info = "Product: {product_name}, Price: ${price:.2f}, Stock: {quantity}".format(
    product_name="Laptop",
    price=999.99,
    quantity=10
)

# Avoid / 피하세요
# bad_info = "Product: {}, Price: ${:.2f}, Stock: {}".format("Laptop", 999.99, 10)

print("Good naming:", product_info)
```

---

## Advanced Topics / 고급 주제 {#advanced-topics}

### 1. Format Specification Mini-Language / 형식 사양 미니 언어

```python
print("=== Format Specification Mini-Language ===")

# Format specification: [[fill]align][sign][#][0][width][,][.precision][type]
# 형식 사양: [[채움문자]정렬][부호][#][0][폭][,][.정밀도][타입]

number = 42
decimal = 123.456789

# Fill and align / 채움과 정렬
print(f"Fill with zeros: {number:0>8}")        # 00000042
print(f"Fill with dots: {number:.>8}")         # ....0042
print(f"Center with stars: {number:*^10}")     # ****42****

# Sign options / 부호 옵션
positive = 42
negative = -42
print(f"Always sign: {positive:+}, {negative:+}")    # +42, -42
print(f"Space for positive: {positive: }, {negative: }") #  42, -42

# Alternative form (#) / 대체 형식 (#)
num = 255
print(f"Hex with prefix: {num:#x}")            # 0xff
print(f"Binary with prefix: {num:#b}")         # 0b11111111
print(f"Octal with prefix: {num:#o}")          # 0o377

# Width and precision / 폭과 정밀도
text = "Hello"
print(f"Fixed width: '{text:10}'")             # 'Hello     '
print(f"Precision: {decimal:.3f}")             # 123.457
print(f"Width and precision: {decimal:10.2f}") # '    123.46'

# Type specifiers / 타입 지정자
value = 1000
print(f"Integer: {value:d}")                   # 1000
print(f"Float: {value:f}")                     # 1000.000000
print(f"Exponential: {value:e}")               # 1.000000e+03
print(f"General: {value:g}")                   # 1000
print(f"Percentage: {0.85:.1%}")               # 85.0%
```

### 2. Custom Format Methods / 사용자 정의 형식 메서드

```python
print("\n=== Custom Format Methods ===")

# Custom __format__ method / 사용자 정의 __format__ 메서드
class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency
    
    def __format__(self, format_spec):
        if format_spec == 'long':
            return f"{self.amount:.2f} {self.currency}"
        elif format_spec == 'short':
            return f"{self.currency}{self.amount:.0f}"
        elif format_spec == 'symbol':
            symbols = {'USD': '$', 'EUR': '€', 'JPY': '¥', 'KRW': '₩'}
            symbol = symbols.get(self.currency, self.currency)
            return f"{symbol}{self.amount:.2f}"
        else:
            return f"{self.amount:.2f}"

# Test custom formatting / 사용자 정의 포매팅 테스트
price_usd = Money(1299.50, "USD")
price_eur = Money(1150.75, "EUR")
price_krw = Money(1500000, "KRW")

print(f"Long format: {price_usd:long}")        # 1299.50 USD
print(f"Short format: {price_usd:short}")      # USD1300
print(f"Symbol format: {price_usd:symbol}")    # $1299.50

print(f"EUR symbol: {price_eur:symbol}")       # €1150.75
print(f"KRW symbol: {price_krw:symbol}")       # ₩1500000.00

# Custom class with multiple format options / 여러 형식 옵션을 가진 사용자 정의 클래스
class Student:
    def __init__(self, name, grade, subject):
        self.name = name
        self.grade = grade
        self.subject = subject
    
    def __format__(self, format_spec):
        if format_spec == 'full':
            return f"Student {self.name} received grade {self.grade} in {self.subject}"
        elif format_spec == 'short':
            return f"{self.name}: {self.grade}"
        elif format_spec == 'grade_only':
            return f"{self.grade}"
        else:
            return f"{self.name} - {self.subject}"

student = Student("김영희", "A+", "Mathematics")
print(f"Full: {student:full}")
print(f"Short: {student:short}")
print(f"Grade only: {student:grade_only}")
print(f"Default: {student}")
```

### 3. Working with Dates and Times / 날짜와 시간 다루기

```python
print("\n=== Working with Dates and Times ===")

from datetime import datetime, date, time

# Current date and time / 현재 날짜와 시간
now = datetime.now()
today = date.today()
current_time = time(14, 30, 45)

# F-string date formatting / F-문자열 날짜 포매팅
print(f"Current date: {today}")
print(f"Current datetime: {now}")
print(f"Formatted date: {today:%Y-%m-%d}")
print(f"Formatted datetime: {now:%Y-%m-%d %H:%M:%S}")
print(f"Korean date: {now:%Y년 %m월 %d일}")
print(f"Day of week: {now:%A}")
print(f"Month name: {now:%B}")

# format() method with dates / 날짜와 함께 format() 메서드
print("\nUsing format() method:")
print("Date: {:%Y-%m-%d}".format(today))
print("Time: {:%H:%M:%S}".format(current_time))
print("Full format: {:%A, %B %d, %Y at %I:%M %p}".format(now))

# Multiple date formats / 여러 날짜 형식
formats = [
    ('%Y-%m-%d', 'ISO format'),
    ('%d/%m/%Y', 'European format'),
    ('%m/%d/%Y', 'American format'),
    ('%B %d, %Y', 'Long format'),
    ('%b %d, %Y', 'Short month format'),
    ('%A, %B %d, %Y', 'Full day and month'),
]

print("\nDifferent date formats:")
for fmt, description in formats:
    formatted_date = now.strftime(fmt)
    print(f"{description}: {formatted_date}")

# Time formatting examples / 시간 포매팅 예제
print(f"\n12-hour format: {now:%I:%M %p}")
print(f"24-hour format: {now:%H:%M}")
print(f"With seconds: {now:%H:%M:%S}")
print(f"With milliseconds: {now:%H:%M:%S.%f}")
```

### 4. Conditional Formatting / 조건부 포매팅

```python
print("\n=== Conditional Formatting ===")

# Grade classification / 성적 분류
def format_grade(score):
    grade = 'A' if score >= 90 else 'B' if score >= 80 else 'C' if score >= 70 else 'F'
    color = 'green' if score >= 70 else 'red'
    return f"Score: {score:3d} | Grade: {grade} | Status: {'Pass' if score >= 70 else 'Fail'}"

scores = [95, 82, 67, 91, 58, 74]
print("Student grades:")
for i, score in enumerate(scores, 1):
    print(f"Student {i}: {format_grade(score)}")

# Temperature formatting / 온도 포매팅
def format_temperature(temp):
    if temp < 0:
        return f"{temp:+.1f}°C (Freezing)"
    elif temp < 10:
        return f"{temp:+.1f}°C (Cold)"
    elif temp < 25:
        return f"{temp:+.1f}°C (Cool)"
    elif temp < 30:
        return f"{temp:+.1f}°C (Warm)"
    else:
        return f"{temp:+.1f}°C (Hot)"

temperatures = [-5, 3, 18, 22, 28, 35]
print("\nTemperature reports:")
for temp in temperatures:
    print(format_temperature(temp))

# Status-based formatting / 상태 기반 포매팅
def format_order_status(order_id, status, total):
    status_symbols = {
        'pending': '⏳',
        'processing': '🔄', 
        'shipped': '🚚',
        'delivered': '✅',
        'cancelled': '❌'
    }
    
    symbol = status_symbols.get(status, '❓')
    status_upper = status.upper()
    
    return f"Order #{order_id:05d}: {symbol} {status_upper:<10} | Total: ${total:8.2f}"

orders = [
    (123, 'pending', 99.99),
    (124, 'processing', 149.50),
    (125, 'shipped', 75.25),
    (126, 'delivered', 200.00),
    (127, 'cancelled', 50.75)
]

print("\nOrder status reports:")
for order_id, status, total in orders:
    print(format_order_status(order_id, status, total))
```

### 5. Working with Collections / 컬렉션 다루기

```python
print("\n=== Working with Collections ===")

# Formatting lists / 리스트 포매팅
fruits = ['apple', 'banana', 'cherry', 'date']
numbers = [1, 2, 3, 4, 5]

# Join with different separators / 다른 구분자로 결합
print(f"Fruits: {', '.join(fruits)}")
print(f"Numbers: {' | '.join(map(str, numbers))}")
print(f"Quoted fruits: {', '.join(f'"{fruit}"' for fruit in fruits)}")

# Dictionary formatting / 딕셔너리 포매팅
person = {
    'name': 'John Doe',
    'age': 30,
    'city': 'New York',
    'occupation': 'Engineer'
}

# Format dictionary items / 딕셔너리 항목 포매팅
print(f"\nPerson info:")
for key, value in person.items():
    print(f"{key.capitalize():12}: {value}")

# Complex data structures / 복잡한 데이터 구조
students = [
    {'name': 'Alice', 'scores': [85, 92, 78], 'major': 'CS'},
    {'name': 'Bob', 'scores': [92, 88, 95], 'major': 'Math'},
    {'name': 'Charlie', 'scores': [78, 85, 82], 'major': 'Physics'}
]

print(f"\nStudent Report:")
print(f"{'Name':<10} {'Major':<8} {'Avg Score':<10} {'Grade'}")
print("-" * 40)

for student in students:
    name = student['name']
    major = student['major']
    avg_score = sum(student['scores']) / len(student['scores'])
    grade = 'A' if avg_score >= 90 else 'B' if avg_score >= 80 else 'C'
    
    print(f"{name:<10} {major:<8} {avg_score:<10.1f} {grade}")

# Table formatting / 테이블 포매팅
print(f"\nProduct Inventory:")
products = [
    ('Laptop', 1299.99, 5, 'Electronics'),
    ('Mouse', 29.95, 150, 'Accessories'),
    ('Keyboard', 79.50, 75, 'Accessories'),
    ('Monitor', 299.99, 12, 'Electronics')
]

header = f"{'Product':<12} {'Price':<10} {'Stock':<8} {'Category':<12}"
print(header)
print("=" * len(header))

for product, price, stock, category in products:
    print(f"{product:<12} ${price:<9.2f} {stock:<8} {category:<12}")
```

---

## Practice Exercises / 연습 문제 {#practice-exercises}

### Exercise 3: Invoice Generator / 송장 생성기
```python
print("=== Exercise 3: Invoice Generator ===")

# Create an invoice generator using both f-strings and format()
# f-문자열과 format()을 모두 사용하여 송장 생성기를 만드세요

class Invoice:
    def __init__(self, invoice_id, customer_name, items):
        self.invoice_id = invoice_id
        self.customer_name = customer_name
        self.items = items  # List of (item_name, quantity, unit_price) tuples
        self.tax_rate = 0.08  # 8% tax
    
    def calculate_subtotal(self):
        return sum(qty * price for _, qty, price in self.items)
    
    def calculate_tax(self):
        return self.calculate_subtotal() * self.tax_rate
    
    def calculate_total(self):
        return self.calculate_subtotal() + self.calculate_tax()
    
    def generate_invoice(self):
        # Use f-strings and format() to create a formatted invoice
        # f-문자열과 format()을 사용하여 형식화된 송장을 만드세요
        
        # Header with f-string / f-문자열로 헤더
        header = # Your code here
        
        # Customer info with format() / format()으로 고객 정보
        customer_info = # Your code here
        
        # Items section / 항목 섹션
        items_header = "Item{:<15} Qty{:<5} Price{:<10} Total".format("", "", "")
        items_section = [items_header, "-" * 50]
        
        for item_name, qty, price in self.items:
            total_price = qty * price
            # Format each item line / 각 항목 라인 형식화
            item_line = # Your code here
            items_section.append(item_line)
        
        # Summary with f-strings / f-문자열로 요약
        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        total = self.calculate_total()
        
        summary = # Your code here (multiple lines)
        
        # Combine all parts / 모든 부분 결합
        invoice = "\n".join([
            header,
            customer_info,
            "",
            "\n".join(items_section),
            "",
            summary
        ])
        
        return invoice

# Test the invoice generator / 송장 생성기 테스트
sample_items = [
    ("Python Course", 1, 99.99),
    ("JavaScript Course", 1, 89.99),
    ("Web Development Kit", 2, 29.95)
]

invoice = Invoice("INV-001", "John Developer", sample_items)
print(invoice.generate_invoice())

# Expected output format:
# =====================================================
#                    INVOICE #INV-001
# =====================================================
# 
# Customer: John Developer
# Date: [current date]
# 
# Item                Qty   Price      Total
# --------------------------------------------------
# Python Course       1     $99.99     $99.99
# JavaScript Course   1     $89.99     $89.99
# Web Development Kit 2     $29.95     $59.90
# 
# Subtotal:  $249.88
# Tax (8%):  $19.99
# Total:     $269.87
```

### Exercise 4: Data Analysis Report / 데이터 분석 보고서
```python
print("\n=== Exercise 4: Data Analysis Report ===")

# Create a data analysis report generator
# 데이터 분석 보고서 생성기를 만드세요

sales_data = [
    {'month': 'January', 'sales': 12500, 'target': 15000, 'region': 'North'},
    {'month': 'February', 'sales': 18200, 'target': 15000, 'region': 'North'},
    {'month': 'March', 'sales': 14800, 'target': 15000, 'region': 'North'},
    {'month': 'January', 'sales': 22000, 'target': 20000, 'region': 'South'},
    {'month': 'February', 'sales': 19500, 'target': 20000, 'region': 'South'},
    {'month': 'March', 'sales': 25100, 'target': 20000, 'region': 'South'},
]

def generate_sales_report(data):
    # Generate a comprehensive sales report
    # 포괄적인 판매 보고서를 생성하세요
    
    # Report header / 보고서 헤더
    report_header = # Your f-string here
    
    # Summary statistics / 요약 통계
    total_sales = sum(record['sales'] for record in data)
    total_target = sum(record['target'] for record in data)
    performance = (total_sales / total_target) * 100
    
    summary = # Your format string here
    
    # Monthly breakdown / 월별 분석
    print("Monthly Performance Report")
    print("=" * 50)
    
    # Create formatted table / 형식화된 테이블 생성
    table_header = # Your format string for table header
    print(table_header)
    print("-" * 60)
    
    for record in data:
        month = record['month']
        sales = record['sales']
        target = record['target']
        region = record['region']
        achievement = (sales / target) * 100
        status = 'Above' if sales > target else 'Below' if sales < target else 'Met'
        
        # Format each row / 각 행 형식화
        row = # Your format string here
        print(row)
    
    # Regional analysis / 지역 분석
    regions = {}
    for record in data:
        region = record['region']
        if region not in regions:
            regions[region] = {'sales': 0, 'target': 0}
        regions[region]['sales'] += record['sales']
        regions[region]['target'] += record['target']
    
    print(f"\nRegional Performance:")
    for region, totals in regions.items():
        performance = (totals['sales'] / totals['target']) * 100
        # Format regional summary / 지역 요약 형식화
        regional_summary = # Your format string here
        print(regional_summary)

# Test the report generator / 보고서 생성기 테스트
generate_sales_report(sales_data)
```

### Exercise 5: Configuration File Generator / 설정 파일 생성기
```python
print("\n=== Exercise 5: Configuration File Generator ===")

# Create a configuration file generator for different formats
# 다양한 형식의 설정 파일 생성기를 만드세요

class ConfigGenerator:
    def __init__(self, app_name, version, settings):
        self.app_name = app_name
        self.version = version
        self.settings = settings
    
    def generate_ini_format(self):
        # Generate .ini format configuration
        # .ini 형식 설정 생성
        # Format: [section] followed by key=value pairs
        
        header = # Your f-string here for header
        
        config_lines = [header, ""]
        
        for section, options in self.settings.items():
            section_header = # Your format string for section
            config_lines.append(section_header)
            
            for key, value in options.items():
                # Format key-value pairs / 키-값 쌍 형식화
                line = # Your format string here
                config_lines.append(line)
            
            config_lines.append("")  # Empty line between sections
        
        return "\n".join(config_lines)
    
    def generate_json_format(self):
        # Generate JSON-like format (simplified)
        # JSON 형식 생성 (단순화)
        import json
        
        config_data = {
            "app_info": {
                "name": self.app_name,
                "version": self.version
            },
            "settings": self.settings
        }
        
        # Use format() to create a nicely formatted JSON representation
        # format()을 사용하여 보기 좋게 형식화된 JSON 표현 생성
        json_str = json.dumps(config_data, indent=2)
        
        header = # Your format string for JSON header
        
        return header + "\n" + json_str
    
    def generate_yaml_format(self):
        # Generate YAML-like format (simplified)
        # YAML 형식 생성 (단순화)
        
        lines = []
        
        # Header / 헤더
        header = # Your f-string here
        lines.extend(header.split('\n'))
        lines.append("")
        
        # App info / 앱 정보
        lines.append("app_info:")
        lines.append(f"  name: {self.app_name}")
        lines.append(f"  version: {self.version}")
        lines.append("")
        
        # Settings / 설정
        lines.append("settings:")
        for section, options in self.settings.items():
            section_line = # Your format string for section
            lines.append(section_line)
            
            for key, value in options.items():
                # Format YAML key-value pairs / YAML 키-값 쌍 형식화
                if isinstance(value, str):
                    formatted_value = f'"{value}"'
                else:
                    formatted_value = str(value).lower() if isinstance(value, bool) else str(value)
                
                line = # Your format string here
                lines.append(line)
            
        return "\n".join(lines)

# Test configuration generator / 설정 생성기 테스트
app_settings = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "myapp_db",
        "ssl": True
    },
    "cache": {
        "type": "redis",
        "host": "localhost",
        "port": 6379,
        "ttl": 3600
    },
    "logging": {
        "level": "INFO",
        "file": "app.log",
        "max_size": "10MB"
    }
}

config_gen = ConfigGenerator("MyWebApp", "1.2.3", app_settings)

print("=== INI Format ===")
print(config_gen.generate_ini_format())

print("\n=== JSON Format ===")
print(config_gen.generate_json_format())

print("\n=== YAML Format ===")
print(config_gen.generate_yaml_format())
```

### Final Challenge: Multi-Language Report System / 최종 도전: 다국어 보고서 시스템
```python
print("\n=== Final Challenge: Multi-Language Report System ===")

# Create a multi-language report system that uses both f-strings and format()
# f-문자열과 format()을 모두 사용하는 다국어 보고서 시스템을 만드세요

class MultiLanguageReporter:
    def __init__(self):
        self.translations = {
            'en': {
                'title': 'Sales Performance Report',
                'period': 'Report Period: {start_date} to {end_date}',
                'generated': 'Generated on: {timestamp}',
                'summary': 'Executive Summary',
                'total_sales': 'Total Sales',
                'avg_monthly': 'Average Monthly Sales',
                'best_month': 'Best Performing Month',
                'currency': ',
                'performance': 'Performance: {percentage:.1f}% of target'
            },
            'ko': {
                'title': '매출 실적 보고서',
                'period': '보고 기간: {start_date} ~ {end_date}',
                'generated': '생성일: {timestamp}',
                'summary': '경영진 요약',
                'total_sales': '총 매출',
                'avg_monthly': '월평균 매출',
                'best_month': '최고 실적 월',
                'currency': '₩',
                'performance': '목표 달성률: {percentage:.1f}%'
            },
            'es': {
                'title': 'Informe de Rendimiento de Ventas',
                'period': 'Período del informe: {start_date} a {end_date}',
                'generated': 'Generado el: {timestamp}',
                'summary': 'Resumen Ejecutivo',
                'total_sales': 'Ventas Totales',
                'avg_monthly': 'Ventas Promedio Mensuales',
                'best_month': 'Mes de Mejor Rendimiento',
                'currency': '€',
                'performance': 'Rendimiento: {percentage:.1f}% del objetivo'
            }
        }
    
    def generate_report(self, language, sales_data, start_date, end_date):
        # Generate a complete report in the specified language
        # 지정된 언어로 완전한 보고서를 생성하세요
        
        from datetime import datetime
        
        # Get translations for the language / 언어별 번역 가져오기
        t = self.translations.get(language, self.translations['en'])
        
        # Calculate statistics / 통계 계산
        total_sales = sum(month['sales'] for month in sales_data)
        avg_sales = total_sales / len(sales_data)
        best_month = max(sales_data, key=lambda x: x['sales'])
        total_target = sum(month['target'] for month in sales_data)
        performance_pct = (total_sales / total_target) * 100
        
        # Report header using f-strings / f-문자열로 보고서 헤더
        report_lines = []
        title_line = # Your f-string here
        report_lines.append(title_line)
        report_lines.append("=" * len(title_line.strip()))
        report_lines.append("")
        
        # Report info using format() / format()으로 보고서 정보
        period_line = # Your format string here
        generated_line = # Your format string here
        report_lines.extend([period_line, generated_line, ""])
        
        # Executive summary / 경영진 요약
        summary_header = # Your f-string here
        report_lines.append(summary_header)
        report_lines.append("-" * len(summary_header))
        
        # Summary statistics using mixed formatting / 혼합 형식을 사용한 요약 통계
        currency = t['currency']
        
        total_line = # Your format string for total sales
        avg_line = # Your format string for average sales
        best_line = # Your format string for best month
        performance_line = # Your format string for performance
        
        report_lines.extend([total_line, avg_line, best_line, performance_line])
        
        return "\n".join(report_lines)

# Test data / 테스트 데이터
monthly_sales = [
    {'month': 'January', 'sales': 125000, 'target': 120000},
    {'month': 'February', 'sales': 132000, 'target': 125000},
    {'month': 'March', 'sales': 118000, 'target': 120000},
    {'month': 'April', 'sales': 145000, 'target': 130000},
]

# Test the multi-language reporter / 다국어 보고서 생성기 테스트
reporter = MultiLanguageReporter()

for language in ['en', 'ko', 'es']:
    print(f"\n=== Report in {language.upper()} ===")
    report = reporter.generate_report(
        language, 
        monthly_sales, 
        "2024-01-01", 
        "2024-04-30"
    )
    print(report)
```

---

## Summary and Key Takeaways / 요약 및 핵심 사항

### When to Use F-strings / F-문자열을 언제 사용할지
- **Best for**: Simple variable insertion, readable code, performance-critical applications
- **최적 사용처**: 간단한 변수 삽입, 읽기 쉬운 코드, 성능이 중요한 애플리케이션

### When to Use format() / format()을 언제 사용할지
- **Best for**: Complex formatting, templates, internationalization, older Python versions
- **최적 사용처**: 복잡한 형식화, 템플릿, 국제화, 구버전 파이썬

### Performance Tips / 성능 팁
- F-strings are fastest for simple cases / 간단한 경우 F-문자열이 가장 빠름
- format() is more flexible for complex scenarios / 복잡한 시나리오에서 format()이 더 유연함
- Avoid % formatting in new code / 새 코드에서는 % 형식화 피하기

### Best Practices / 모범 사례
1. **Consistency**: Choose one method and stick with it in your project / 일관성: 프로젝트에서 하나의 방법을 선택하여 일관되게 사용
2. **Readability**: Prefer f-strings for simple formatting / 가독성: 간단한 형식화에는 f-문자열 선호
3. **Maintainability**: Use format() for templates and complex scenarios / 유지보수성: 템플릿과 복잡한 시나리오에는 format() 사용
4. **Documentation**: Comment complex format specifications / 문서화: 복잡한 형식 사양에 주석 추가

This tutorial provides a comprehensive foundation for understanding and using both f-strings and the format() method effectively in your Python programs!
이 튜토리얼은 파이썬 프로그램에서 f-문자열과 format() 메서드를 효과적으로 이해하고 사용하기 위한 포괄적인 기초를 제공합니다!