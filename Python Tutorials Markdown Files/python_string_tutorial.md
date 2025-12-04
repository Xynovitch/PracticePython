# Python String Data Type and Basic Operators Tutorial
# 파이썬 문자열 데이터 타입과 기본 연산자 튜토리얼

## What is a String? / 문자열이란 무엇인가?

**English:** A string is a sequence of characters enclosed in quotation marks. In Python, strings are one of the most commonly used data types for storing and manipulating text data.

**한국어:** 문자열은 따옴표로 둘러싸인 문자들의 순서입니다. 파이썬에서 문자열은 텍스트 데이터를 저장하고 조작하는 데 가장 많이 사용되는 데이터 타입 중 하나입니다.

## Creating Strings / 문자열 생성하기

### Single Quotes / 단일 따옴표
```python
message = 'Hello, World!'
name = 'Alice'
```

### Double Quotes / 이중 따옴표
```python
message = "Hello, World!"
name = "Alice"
```

### Triple Quotes (for multi-line strings) / 삼중 따옴표 (여러 줄 문자열)
```python
long_text = """This is a 
multi-line 
string"""

long_text_kr = '''이것은
여러 줄에 걸친
문자열입니다'''
```

**English:** Both single and double quotes work the same way. Triple quotes are useful when you need to create strings that span multiple lines.

**한국어:** 단일 따옴표와 이중 따옴표는 동일하게 작동합니다. 삼중 따옴표는 여러 줄에 걸친 문자열을 만들 때 유용합니다.

## String Indexing / 문자열 인덱싱

**English:** Each character in a string has a position called an index. Python uses zero-based indexing, meaning the first character is at index 0.

**한국어:** 문자열의 각 문자는 인덱스라고 불리는 위치를 가집니다. 파이썬은 0부터 시작하는 인덱싱을 사용하므로, 첫 번째 문자는 인덱스 0에 위치합니다.

```python
text = "Python"
#       012345  (positive indices / 양수 인덱스)
#      -654321  (negative indices / 음수 인덱스)

print(text[0])   # Output: P
print(text[1])   # Output: y
print(text[-1])  # Output: n (last character / 마지막 문자)
print(text[-2])  # Output: o (second to last / 뒤에서 두 번째)
```

## String Slicing / 문자열 슬라이싱

**English:** Slicing allows you to extract a portion of a string using the syntax `string[start:end]`. The start index is included, but the end index is excluded.

**한국어:** 슬라이싱은 `문자열[시작:끝]` 문법을 사용하여 문자열의 일부분을 추출할 수 있게 해줍니다. 시작 인덱스는 포함되지만 끝 인덱스는 제외됩니다.

```python
text = "Programming"

print(text[0:4])    # Output: Prog
print(text[2:7])    # Output: ogra
print(text[:5])     # Output: Progr (from beginning / 처음부터)
print(text[3:])     # Output: gramming (to end / 끝까지)
print(text[:])      # Output: Programming (entire string / 전체 문자열)
print(text[::2])    # Output: Pormig (every 2nd character / 2글자마다)
```

## Basic String Operators / 기본 문자열 연산자

### 1. Concatenation (+) / 연결 연산자

**English:** The `+` operator combines two or more strings together.

**한국어:** `+` 연산자는 두 개 이상의 문자열을 결합합니다.

```python
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Output: John Doe

greeting = "Hello, " + "World!"
print(greeting)   # Output: Hello, World!
```

### 2. Repetition (*) / 반복 연산자

**English:** The `*` operator repeats a string a specified number of times.

**한국어:** `*` 연산자는 문자열을 지정된 횟수만큼 반복합니다.

```python
laugh = "Ha" * 3
print(laugh)      # Output: HaHaHa

separator = "-" * 10
print(separator)  # Output: ----------

exclamation = "!" * 5
print("Amazing" + exclamation)  # Output: Amazing!!!!!
```

### 3. Membership (in, not in) / 멤버십 연산자

**English:** The `in` and `not in` operators check if a substring exists within a string. They return `True` or `False`.

**한국어:** `in`과 `not in` 연산자는 부분 문자열이 문자열 내에 존재하는지 확인합니다. `True` 또는 `False`를 반환합니다.

```python
sentence = "Python is a powerful programming language"

print("Python" in sentence)        # Output: True
print("Java" in sentence)          # Output: False
print("powerful" in sentence)      # Output: True
print("difficult" not in sentence) # Output: True
print("Python" not in sentence)    # Output: False
```

### 4. Length (len()) / 길이 함수

**English:** The `len()` function returns the number of characters in a string.

**한국어:** `len()` 함수는 문자열의 문자 수를 반환합니다.

```python
message = "Hello, Python!"
print(len(message))    # Output: 14

empty_string = ""
print(len(empty_string))  # Output: 0

korean_text = "안녕하세요"
print(len(korean_text))   # Output: 5
```

## Comparison Operators / 비교 연산자

**English:** Strings can be compared using comparison operators. Python compares strings lexicographically (alphabetically).

**한국어:** 문자열은 비교 연산자를 사용하여 비교할 수 있습니다. 파이썬은 문자열을 사전식(알파벳) 순서로 비교합니다.

```python
print("apple" == "apple")    # Output: True
print("apple" != "banana")   # Output: True
print("apple" < "banana")    # Output: True (a comes before b / a가 b보다 앞)
print("Apple" < "apple")     # Output: True (uppercase comes first / 대문자가 먼저)
print("cat" > "car")         # Output: True (t comes after r / t가 r보다 뒤)

# Comparing lengths / 길이 비교
word1 = "Python"
word2 = "Java"
print(len(word1) > len(word2))  # Output: True (6 > 4)
```

## Escape Characters / 이스케이프 문자

**English:** Escape characters allow you to include special characters in strings using a backslash `\`.

**한국어:** 이스케이프 문자는 백슬래시 `\`를 사용하여 문자열에 특수 문자를 포함할 수 있게 해줍니다.

```python
# Newline / 새 줄
text_with_newline = "First line\nSecond line"
print(text_with_newline)
# Output:
# First line
# Second line

# Tab / 탭
text_with_tab = "Name:\tJohn"
print(text_with_tab)  # Output: Name:    John

# Quotes within strings / 문자열 내 따옴표
quote = "She said, \"Hello!\""
print(quote)  # Output: She said, "Hello!"

quote2 = 'It\'s a beautiful day'
print(quote2)  # Output: It's a beautiful day

# Backslash / 백슬래시
path = "C:\\Users\\Documents"
print(path)  # Output: C:\Users\Documents
```

## Practical Examples / 실용적인 예제

### Example 1: Creating a simple greeting / 간단한 인사말 만들기
```python
name = "Alice"
age = 25
greeting = "Hello, my name is " + name + " and I am " + str(age) + " years old."
print(greeting)
# Output: Hello, my name is Alice and I am 25 years old.
```

### Example 2: Checking password requirements / 비밀번호 요구사항 확인
```python
password = "mySecretPassword123"

has_minimum_length = len(password) >= 8
contains_digit = any(char.isdigit() for char in password)
print("Password length OK:", has_minimum_length)
print("Contains number:", contains_digit)
```

### Example 3: Creating a simple text border / 간단한 텍스트 테두리 만들기
```python
message = "Welcome to Python!"
border = "=" * len(message)

print(border)
print(message)
print(border)
# Output:
# ==================
# Welcome to Python!
# ==================
```

## Key Points to Remember / 기억해야 할 핵심 사항

**English:**
- Strings are immutable (cannot be changed after creation)
- Python uses zero-based indexing
- Negative indices count from the end
- String concatenation creates new strings
- Comparison is case-sensitive

**한국어:**
- 문자열은 불변입니다 (생성 후 변경할 수 없음)
- 파이썬은 0부터 시작하는 인덱싱을 사용합니다
- 음수 인덱스는 끝에서부터 세어집니다
- 문자열 연결은 새로운 문자열을 생성합니다
- 비교는 대소문자를 구분합니다

## Practice Exercises / 연습 문제

**English:** Try these exercises to reinforce your understanding:

**한국어:** 이해도를 높이기 위해 다음 연습 문제를 시도해보세요:

1. Create a string with your favorite quote and print its length
   좋아하는 명언으로 문자열을 만들고 그 길이를 출력하세요

2. Extract the first 3 characters and last 3 characters of the string "Programming"
   "Programming" 문자열에서 처음 3글자와 마지막 3글자를 추출하세요

3. Check if the word "code" appears in the sentence "I love to code in Python"
   "I love to code in Python" 문장에 "code"라는 단어가 있는지 확인하세요

4. Create a string that repeats "Python" 5 times with spaces between them
   "Python"을 공백과 함께 5번 반복하는 문자열을 만드세요