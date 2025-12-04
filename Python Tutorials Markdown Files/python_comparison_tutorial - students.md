# Python Comparative Operators Tutorial
# 파이썬 비교 연산자 튜토리얼

## Introduction / 소개

**English:** Comparative operators (also called comparison operators) are fundamental tools in Python that allow you to compare values and return Boolean results (True or False). These operators are essential for making decisions in your programs through conditional statements, loops, and logical expressions.

**한국어:** 비교 연산자(comparative operators 또는 comparison operators)는 파이썬에서 값들을 비교하고 불리언 결과(True 또는 False)를 반환하는 기본적인 도구입니다. 이러한 연산자들은 조건문, 반복문, 논리 표현식을 통해 프로그램에서 결정을 내리는 데 필수적입니다.

## The Six Comparative Operators / 여섯 가지 비교 연산자

### 1. Equal to (==) / 같음

**English:** Tests if two values are equal.
**한국어:** 두 값이 같은지 테스트합니다.

```python
# Examples / 예제
print(5 == 5)        # True
print("hello" == "hello")  # True
print(3 == 4)        # False
print(5 == "5")      # False (different types / 다른 타입)

# Variables / 변수 사용
a = 10
b = 10
c = 20
print(a == b)        # True
print(a == c)        # False
```

### 2. Not equal to (!=) / 같지 않음

**English:** Tests if two values are not equal.
**한국어:** 두 값이 같지 않은지 테스트합니다.

```python
# Examples / 예제
print(5 != 3)        # True
print("cat" != "dog")     # True
print(10 != 10)      # False
print(7 != "7")      # True (different types / 다른 타입)

# Practical example / 실용적인 예제
password = "secret123"
user_input = "secret124"
print(password != user_input)  # True (passwords don't match / 비밀번호가 일치하지 않음)
```

### 3. Less than (<) / 작음

**English:** Tests if the left value is less than the right value.
**한국어:** 왼쪽 값이 오른쪽 값보다 작은지 테스트합니다.

```python
# Examples / 예제
print(3 < 5)         # True
print(10 < 7)        # False
print(4 < 4)         # False (equal values / 같은 값)

# String comparison (lexicographic order) / 문자열 비교 (사전식 순서)
print("apple" < "banana")  # True
print("cat" < "car")       # False
print("A" < "a")          # True (uppercase comes first / 대문자가 먼저)
```

### 4. Greater than (>) / 큼

**English:** Tests if the left value is greater than the right value.
**한국어:** 왼쪽 값이 오른쪽 값보다 큰지 테스트합니다.

```python
# Examples / 예제
print(8 > 3)         # True
print(2 > 9)         # False
print(5 > 5)         # False (equal values / 같은 값)

# Age verification example / 나이 확인 예제
age = 25
print(age > 18)      # True (adult / 성인)
```

### 5. Less than or equal to (<=) / 작거나 같음

**English:** Tests if the left value is less than or equal to the right value.
**한국어:** 왼쪽 값이 오른쪽 값보다 작거나 같은지 테스트합니다.

```python
# Examples / 예제
print(3 <= 5)        # True
print(7 <= 7)        # True (equal is included / 같음도 포함)
print(9 <= 6)        # False

# Grade boundary example / 성적 경계 예제
score = 85
print(score <= 100)  # True (valid score / 유효한 점수)
```

### 6. Greater than or equal to (>=) / 크거나 같음

**English:** Tests if the left value is greater than or equal to the right value.
**한국어:** 왼쪽 값이 오른쪽 값보다 크거나 같은지 테스트합니다.

```python
# Examples / 예제
print(10 >= 8)       # True
print(5 >= 5)        # True (equal is included / 같음도 포함)
print(3 >= 7)        # False

# Minimum requirement example / 최소 요구사항 예제
minimum_grade = 70
student_grade = 85
print(student_grade >= minimum_grade)  # True (passed / 통과)
```

## Data Type Considerations / 데이터 타입 고려사항

**English:** Python comparative operators work with various data types, but there are important rules to remember:

**한국어:** 파이썬 비교 연산자는 다양한 데이터 타입과 함께 작동하지만, 기억해야 할 중요한 규칙들이 있습니다:

### Numbers / 숫자
```python
# Integers and floats can be compared / 정수와 실수는 비교 가능
print(5 == 5.0)      # True
print(3 < 3.5)       # True
print(10 >= 10.0)    # True
```

### Strings / 문자열
```python
# Lexicographic (dictionary) order / 사전식 순서
print("apple" < "banana")   # True
print("Cat" < "cat")        # True (uppercase first / 대문자 우선)
print("10" < "2")          # True (string comparison, not numeric / 문자열 비교, 숫자가 아님)
```

### Mixed Types / 혼합 타입
```python
# Comparing different types usually returns False for == / 다른 타입 비교시 ==는 보통 False
print(5 == "5")      # False
print(True == 1)     # True (special case / 특별한 경우)
print(False == 0)    # True (special case / 특별한 경우)

# Other comparisons may raise TypeError / 다른 비교는 TypeError를 발생시킬 수 있음
# print(5 < "hello")  # TypeError!
```

