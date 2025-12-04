# Python Integer and Float Operators Tutorial
# 파이썬 정수 및 실수 연산자 튜토리얼

## Table of Contents / 목차
1. [Basic Arithmetic Operators / 기본 산술 연산자](#basic-arithmetic-operators--기본-산술-연산자)
2. [Comparison Operators / 비교 연산자](#comparison-operators--비교-연산자)
3. [Assignment Operators / 할당 연산자](#assignment-operators--할당-연산자)
4. [Operator Precedence / 연산자 우선순위](#operator-precedence--연산자-우선순위)
5. [Type Conversion / 자료형 변환](#type-conversion--자료형-변환)
6. [Practical Examples / 실습 예제](#practical-examples--실습-예제)

---

## Basic Arithmetic Operators / 기본 산술 연산자

### English Explanation:
Python provides several arithmetic operators for working with integers (`int`) and floating-point numbers (`float`). These operators perform mathematical calculations and return results based on the operand types.

### Korean Explanation (한국어 설명):
파이썬은 정수(`int`)와 부동소수점 수(`float`)를 다루기 위한 여러 산술 연산자를 제공합니다. 이러한 연산자들은 수학적 계산을 수행하고 피연산자의 타입에 따라 결과를 반환합니다.

### Operators List / 연산자 목록:

| Operator | Name (English) | Name (Korean) | Example | Result |
|----------|----------------|---------------|---------|--------|
| `+` | Addition | 덧셈 | `5 + 3` | `8` |
| `-` | Subtraction | 뺄셈 | `5 - 3` | `2` |
| `*` | Multiplication | 곱셈 | `5 * 3` | `15` |
| `/` | Division | 나눗셈 | `5 / 3` | `1.6666666666666667` |
| `//` | Floor Division | 정수 나눗셈 | `5 // 3` | `1` |
| `%` | Modulus | 나머지 | `5 % 3` | `2` |
| `**` | Exponentiation | 거듭제곱 | `5 ** 3` | `125` |

### Detailed Examples / 상세 예제:

```python
# Integer operations / 정수 연산
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")           # 덧셈: 10 + 3 = 13
print(f"Subtraction: {a} - {b} = {a - b}")       # 뺄셈: 10 - 3 = 7
print(f"Multiplication: {a} * {b} = {a * b}")    # 곱셈: 10 * 3 = 30
print(f"Division: {a} / {b} = {a / b}")          # 나눗셈: 10 / 3 = 3.333...
print(f"Floor Division: {a} // {b} = {a // b}")  # 정수 나눗셈: 10 // 3 = 3
print(f"Modulus: {a} % {b} = {a % b}")           # 나머지: 10 % 3 = 1
print(f"Exponentiation: {a} ** {b} = {a ** b}")  # 거듭제곱: 10 ** 3 = 1000

# Float operations / 실수 연산
x = 7.5
y = 2.0

print(f"Float addition: {x} + {y} = {x + y}")    # 실수 덧셈: 7.5 + 2.0 = 9.5
print(f"Float division: {x} / {y} = {x / y}")    # 실수 나눗셈: 7.5 / 2.0 = 3.75
print(f"Float floor div: {x} // {y} = {x // y}") # 실수 정수 나눗셈: 7.5 // 2.0 = 3.0
```

---

## Comparison Operators / 비교 연산자

### English Explanation:
Comparison operators compare two values and return a Boolean result (`True` or `False`). They work with both integers and floats.

### Korean Explanation (한국어 설명):
비교 연산자는 두 값을 비교하여 불린 결과(`True` 또는 `False`)를 반환합니다. 정수와 실수 모두에서 작동합니다.

### Operators List / 연산자 목록:

| Operator | Name (English) | Name (Korean) | Example | Result |
|----------|----------------|---------------|---------|--------|
| `==` | Equal to | 같음 | `5 == 5.0` | `True` |
| `!=` | Not equal to | 같지 않음 | `5 != 3` | `True` |
| `>` | Greater than | 보다 큼 | `5 > 3` | `True` |
| `<` | Less than | 보다 작음 | `5 < 3` | `False` |
| `>=` | Greater than or equal | 크거나 같음 | `5 >= 5` | `True` |
| `<=` | Less than or equal | 작거나 같음 | `3 <= 5` | `True` |

### Examples / 예제:

```python
# Comparing integers and floats / 정수와 실수 비교
a = 5
b = 5.0
c = 3

print(f"{a} == {b}: {a == b}")    # 5 == 5.0: True (값이 같음)
print(f"{a} != {c}: {a != c}")    # 5 != 3: True (값이 다름)
print(f"{a} > {c}: {a > c}")      # 5 > 3: True
print(f"{a} >= {b}: {a >= b}")    # 5 >= 5.0: True

# Type comparison / 타입 비교
print(f"Type of {a}: {type(a)}")  # Type of 5: <class 'int'>
print(f"Type of {b}: {type(b)}")  # Type of 5.0: <class 'float'>
```

---

## Assignment Operators / 할당 연산자

### English Explanation:
Assignment operators assign values to variables and can combine assignment with arithmetic operations for concise code.

### Korean Explanation (한국어 설명):
할당 연산자는 변수에 값을 할당하며, 산술 연산과 할당을 결합하여 간결한 코드를 작성할 수 있습니다.

### Operators List / 연산자 목록:

| Operator | Name (English) | Name (Korean) | Example | Equivalent |
|----------|----------------|---------------|---------|------------|
| `=` | Assignment | 할당 | `x = 5` | - |
| `+=` | Add and assign | 더하기 할당 | `x += 3` | `x = x + 3` |
| `-=` | Subtract and assign | 빼기 할당 | `x -= 3` | `x = x - 3` |
| `*=` | Multiply and assign | 곱하기 할당 | `x *= 3` | `x = x * 3` |
| `/=` | Divide and assign | 나누기 할당 | `x /= 3` | `x = x / 3` |
| `//=` | Floor divide and assign | 정수 나누기 할당 | `x //= 3` | `x = x // 3` |
| `%=` | Modulus and assign | 나머지 할당 | `x %= 3` | `x = x % 3` |
| `**=` | Exponent and assign | 거듭제곱 할당 | `x **= 3` | `x = x ** 3` |

### Examples / 예제:

```python
# Assignment operators with integers / 정수 할당 연산자
x = 10
print(f"Initial value: x = {x}")  # 초기값: x = 10

x += 5    # x = x + 5
print(f"After x += 5: x = {x}")   # x += 5 이후: x = 15

x *= 2    # x = x * 2
print(f"After x *= 2: x = {x}")   # x *= 2 이후: x = 30

x //= 4   # x = x // 4
print(f"After x //= 4: x = {x}")  # x //= 4 이후: x = 7

# Assignment operators with floats / 실수 할당 연산자
y = 12.5
print(f"\nFloat initial: y = {y}")  # 실수 초기값: y = 12.5

y /= 2.5  # y = y / 2.5
print(f"After y /= 2.5: y = {y}")   # y /= 2.5 이후: y = 5.0

y **= 2   # y = y ** 2
print(f"After y **= 2: y = {y}")    # y **= 2 이후: y = 25.0
```

---

## Operator Precedence / 연산자 우선순위

### English Explanation:
Operator precedence determines the order in which operations are evaluated in expressions. Operations with higher precedence are performed first. Use parentheses to override default precedence.

### Korean Explanation (한국어 설명):
연산자 우선순위는 표현식에서 연산이 평가되는 순서를 결정합니다. 우선순위가 높은 연산이 먼저 수행됩니다. 기본 우선순위를 변경하려면 괄호를 사용하세요.

### Precedence Order (Highest to Lowest) / 우선순위 순서 (높음에서 낮음으로):

1. **Parentheses** `()` - 괄호
2. **Exponentiation** `**` - 거듭제곱
3. **Unary operators** `+x`, `-x` - 단항 연산자
4. **Multiplication, Division, Floor Division, Modulus** `*`, `/`, `//`, `%` - 곱셈, 나눗셈, 정수 나눗셈, 나머지
5. **Addition, Subtraction** `+`, `-` - 덧셈, 뺄셈
6. **Comparison operators** `==`, `!=`, `>`, `<`, `>=`, `<=` - 비교 연산자
7. **Assignment operators** `=`, `+=`, `-=`, etc. - 할당 연산자

### Examples / 예제:

```python
# Precedence examples / 우선순위 예제

# Example 1: Without parentheses / 괄호 없는 예제
result1 = 2 + 3 * 4          # 곱셈이 먼저: 2 + (3 * 4) = 2 + 12 = 14
print(f"2 + 3 * 4 = {result1}")

# Example 2: With parentheses / 괄호 있는 예제
result2 = (2 + 3) * 4        # 괄호가 먼저: (2 + 3) * 4 = 5 * 4 = 20
print(f"(2 + 3) * 4 = {result2}")

# Example 3: Complex expression / 복잡한 표현식
result3 = 2 ** 3 + 4 * 5 - 6 / 2
# 계산 순서: 2**3=8, 4*5=20, 6/2=3.0, then 8+20-3.0=25.0
print(f"2 ** 3 + 4 * 5 - 6 / 2 = {result3}")

# Example 4: Step by step / 단계별 계산
expression = "2 ** 3 + 4 * 5 - 6 / 2"
step1 = 2 ** 3              # 8 (거듭제곱 먼저)
step2 = 4 * 5               # 20 (곱셈)
step3 = 6 / 2               # 3.0 (나눗셈)
final = step1 + step2 - step3  # 8 + 20 - 3.0 = 25.0
print(f"Step by step: {step1} + {step2} - {step3} = {final}")

# Example 5: Modulus and floor division / 나머지와 정수 나눗셈
result5 = 17 // 3 * 2 + 17 % 3
# 계산 순서: 17//3=5, 5*2=10, 17%3=2, then 10+2=12
print(f"17 // 3 * 2 + 17 % 3 = {result5}")
```

---

## Type Conversion / 자료형 변환

### English Explanation:
Python automatically converts between integers and floats in mixed operations. Understanding these conversions is crucial for predicting operation results.

### Korean Explanation (한국어 설명):
파이썬은 혼합 연산에서 정수와 실수 간의 자동 변환을 수행합니다. 연산 결과를 예측하기 위해서는 이러한 변환을 이해하는 것이 중요합니다.

### Conversion Rules / 변환 규칙:

1. **Integer + Float = Float** / 정수 + 실수 = 실수
2. **Integer / Integer = Float** / 정수 ÷ 정수 = 실수 (Python 3.x)
3. **Integer // Float = Float** / 정수 // 실수 = 실수
4. **Any operation with float result = Float** / 실수가 포함된 모든 연산 = 실수

### Examples / 예제:

```python
# Automatic type conversion / 자동 자료형 변환
a = 5      # int
b = 2.0    # float

result1 = a + b    # int + float = float
print(f"{a} + {b} = {result1} (type: {type(result1)})")

result2 = a * b    # int * float = float
print(f"{a} * {b} = {result2} (type: {type(result2)})")

# Division always returns float / 나눗셈은 항상 실수 반환
result3 = 10 / 5   # Even though result is whole number
print(f"10 / 5 = {result3} (type: {type(result3)})")

# Floor division with mixed types / 혼합 타입 정수 나눗셈
result4 = 10 // 3.0  # int // float = float
print(f"10 // 3.0 = {result4} (type: {type(result4)})")

# Explicit type conversion / 명시적 자료형 변환
x = 3.7
y = int(x)    # Convert float to int (truncates decimal)
z = float(5)  # Convert int to float

print(f"Original: {x} (type: {type(x)})")
print(f"To int: {y} (type: {type(y)})")
print(f"To float: {z} (type: {type(z)})")

# Rounding vs truncating / 반올림 vs 버림
import math
num = 3.8
print(f"Original: {num}")
print(f"int(): {int(num)}")           # Truncates (버림)
print(f"round(): {round(num)}")       # Rounds (반올림)
print(f"math.floor(): {math.floor(num)}")  # Floor (내림)
print(f"math.ceil(): {math.ceil(num)}")    # Ceiling (올림)
```

---

## Practical Examples / 실습 예제

### Example 1: Calculator Program / 계산기 프로그램

```python
def calculate(num1, operator, num2):
    """
    Simple calculator function
    간단한 계산기 함수
    """
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero / 오류: 0으로 나눔"
    elif operator == '//':
        if num2 != 0:
            return num1 // num2
        else:
            return "Error: Division by zero / 오류: 0으로 나눔"
    elif operator == '%':
        if num2 != 0:
            return num1 % num2
        else:
            return "Error: Division by zero / 오류: 0으로 나눔"
    elif operator == '**':
        return num1 ** num2
    else:
        return "Error: Invalid operator / 오류: 잘못된 연산자"

# Test the calculator / 계산기 테스트
print("Calculator Examples / 계산기 예제:")
print(f"10 + 5 = {calculate(10, '+', 5)}")
print(f"10 - 5 = {calculate(10, '-', 5)}")
print(f"10 * 5 = {calculate(10, '*', 5)}")
print(f"10 / 5 = {calculate(10, '/', 5)}")
print(f"10 // 3 = {calculate(10, '//', 3)}")
print(f"10 % 3 = {calculate(10, '%', 3)}")
print(f"2 ** 8 = {calculate(2, '**', 8)}")
```

### Example 2: Grade Calculator / 성적 계산기

```python
def calculate_grade_statistics(scores):
    """
    Calculate statistics for a list of scores
    점수 리스트의 통계를 계산합니다
    """
    if not scores:
        return "No scores provided / 점수가 제공되지 않음"
    
    total = sum(scores)
    count = len(scores)
    average = total / count
    highest = max(scores)
    lowest = min(scores)
    
    return {
        'total': total,
        'count': count,
        'average': round(average, 2),
        'highest': highest,
        'lowest': lowest
    }

# Example usage / 사용 예제
student_scores = [85, 92, 78, 96, 88, 75, 89]
stats = calculate_grade_statistics(student_scores)

print("Grade Statistics / 성적 통계:")
print(f"Total points / 총점: {stats['total']}")
print(f"Number of scores / 점수 개수: {stats['count']}")
print(f"Average / 평균: {stats['average']}")
print(f"Highest score / 최고 점수: {stats['highest']}")
print(f"Lowest score / 최저 점수: {stats['lowest']}")

# Grade classification / 성적 등급 분류
def assign_letter_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

print("\nIndividual Grades / 개별 성적:")
for i, score in enumerate(student_scores, 1):
    letter = assign_letter_grade(score)
    print(f"Student {i} / 학생 {i}: {score} points → Grade {letter} / {letter}등급")
```

### Example 3: Compound Interest Calculator / 복리 계산기

```python
def compound_interest(principal, rate, time, n=1):
    """
    Calculate compound interest
    복리를 계산합니다
    
    Args:
        principal: Initial amount / 원금
        rate: Annual interest rate (as decimal) / 연 이자율 (소수점)
        time: Time in years / 기간 (년)
        n: Compounding frequency per year / 연간 복리 계산 횟수
    """
    amount = principal * (1 + rate/n) ** (n * time)
    interest = amount - principal
    
    return {
        'principal': principal,
        'final_amount': round(amount, 2),
        'interest_earned': round(interest, 2),
        'rate_percent': rate * 100,
        'years': time
    }

# Example calculation / 계산 예제
result = compound_interest(1000, 0.05, 5, 12)  # $1000, 5% annual rate, 5 years, monthly compounding

print("Compound Interest Calculation / 복리 계산:")
print(f"Principal amount / 원금: ${result['principal']}")
print(f"Annual interest rate / 연 이자율: {result['rate_percent']}%")
print(f"Time period / 기간: {result['years']} years / 년")
print(f"Final amount / 최종 금액: ${result['final_amount']}")
print(f"Interest earned / 이자 수익: ${result['interest_earned']}")

# Growth factor calculation / 성장률 계산
growth_factor = result['final_amount'] / result['principal']
print(f"Growth factor / 성장률: {round(growth_factor, 3)} times / 배")
```

---

## Key Points to Remember / 기억해야 할 핵심 사항

### English:
1. **Division (`/`) always returns a float**, even when dividing integers that result in whole numbers
2. **Floor division (`//`) returns an integer when both operands are integers**, but returns a float if either operand is a float
3. **Operator precedence follows mathematical conventions**: exponentiation first, then multiplication/division, then addition/subtraction
4. **Use parentheses** to make complex expressions clear and to override default precedence
5. **Mixed operations** (int with float) always result in float
6. **Be careful with floating-point precision** in comparisons

### Korean (한국어):
1. **나눗셈(`/`)은 항상 실수를 반환**합니다. 정수끼리 나누어 정수가 나와도 실수형입니다
2. **정수 나눗셈(`//`)은 두 피연산자가 모두 정수일 때 정수를 반환**하지만, 하나라도 실수면 실수를 반환합니다
3. **연산자 우선순위는 수학적 관례를 따릅니다**: 거듭제곱 먼저, 그다음 곱셈/나눗셈, 마지막으로 덧셈/뺄셈
4. **복잡한 표현식을 명확히 하고 기본 우선순위를 변경하려면 괄호를 사용**하세요
5. **혼합 연산**(정수와 실수)은 항상 실수 결과를 낳습니다
6. **부동소수점 정밀도 문제**를 비교 시 주의하세요

---

## Practice Exercises / 연습 문제

Try solving these problems to test your understanding:
이해도를 테스트하기 위해 다음 문제들을 풀어보세요:

1. What is the result of `3 + 4 * 2 ** 2 - 1`?
   `3 + 4 * 2 ** 2 - 1`의 결과는?  
   18

2. Calculate `17 // 5` and `17 % 5`. What do these operations represent?
   `17 // 5`와 `17 % 5`를 계산하세요. 이 연산들은 무엇을 나타내나요?  
   These operators represent the floor division and the modulus operators respectively. 17 // 5 = 3 and 17 % 5 = 2

3. What is the type of the result when you calculate `10 / 2`?
   `10 / 2`를 계산했을 때 결과의 타입은?

4. Write an expression using parentheses to make `2 + 3 * 4` equal to 20.
   `2 + 3 * 4`가 20이 되도록 괄호를 사용한 식을 작성하세요.

5. If `x = 10`, what is the value of `x` after executing `x += 5 * 2`?
   `x = 10`일 때, `x += 5 * 2`를 실행한 후 `x`의 값은?