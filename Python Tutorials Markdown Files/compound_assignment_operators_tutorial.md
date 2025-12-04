# Python Compound Assignment Operators Tutorial
# 파이썬 복합 할당 연산자 튜토리얼

## What are Compound Assignment Operators? / 복합 할당 연산자란?

**English:** Compound assignment operators are shorthand operators that combine an arithmetic or bitwise operation with assignment. They perform an operation on a variable and then assign the result back to the same variable.

**한국어:** 복합 할당 연산자는 산술 또는 비트 연산과 할당을 결합한 단축 연산자입니다. 변수에 대해 연산을 수행한 후 결과를 같은 변수에 다시 할당합니다.

**General Format / 일반 형식:**
```
variable operator= value
```
**is equivalent to / 다음과 같습니다:**
```
variable = variable operator value
```

---

## 1. Addition Assignment (+=) / 덧셈 할당 연산자

**English:** Adds the right operand to the left operand and assigns the result to the left operand.

**한국어:** 오른쪽 피연산자를 왼쪽 피연산자에 더하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# With numbers / 숫자와 함께
x = 10
print("Initial value of x:", x)  # Output: 10
x += 5  # Same as: x = x + 5
print("After x += 5:", x)        # Output: 15

# With strings / 문자열과 함께
greeting = "Hello"
print("Initial greeting:", greeting)    # Output: Hello
greeting += " World!"  # Same as: greeting = greeting + " World!"
print("After concatenation:", greeting) # Output: Hello World!

# With lists / 리스트와 함께
numbers = [1, 2, 3]
print("Initial list:", numbers)      # Output: [1, 2, 3]
numbers += [4, 5]  # Same as: numbers = numbers + [4, 5]
print("After adding elements:", numbers)  # Output: [1, 2, 3, 4, 5]
```

### Exercise / 연습문제:
```python
# Exercise 1: Complete the following code / 다음 코드를 완성하세요
score = 85
# Add 15 points to the score using += / +=를 사용하여 점수에 15점을 추가하세요
# Write your code here

print("Final score:", score)  # Expected output: 100

# Exercise 2: String concatenation / 문자열 연결
first_name = "김"
last_name = "철수"
# Create full name using += / +=를 사용하여 전체 이름을 만드세요
# Write your code here

print("Full name:", first_name)  # Expected output: 김철수
```

---

## 2. Subtraction Assignment (-=) / 뺄셈 할당 연산자

**English:** Subtracts the right operand from the left operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자에서 오른쪽 피연산자를 빼고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic subtraction / 기본 뺄셈
balance = 1000
print("Initial balance:", balance)  # Output: 1000
balance -= 250  # Same as: balance = balance - 250
print("After withdrawal:", balance) # Output: 750

# With negative numbers / 음수와 함께
temperature = 5
print("Current temperature:", temperature)  # Output: 5
temperature -= -3  # Same as: temperature = temperature - (-3) = temperature + 3
print("After temperature change:", temperature)  # Output: 8

# Countdown example / 카운트다운 예제
countdown = 10
while countdown > 0:
    print("Countdown:", countdown)
    countdown -= 1  # Decrease by 1 / 1씩 감소
print("Blast off!")
```

### Exercise / 연습문제:
```python
# Exercise 1: Shopping budget / 쇼핑 예산
budget = 500
item_price = 120
# Subtract the item price from budget using -= / -=를 사용하여 예산에서 물품 가격을 빼세요
# Write your code here

print("Remaining budget:", budget)  # Expected output: 380

# Exercise 2: Health points in a game / 게임에서 체력
health = 100
damage = 25
# Reduce health by damage using -= / -=를 사용하여 데미지만큼 체력을 감소시키세요
# Write your code here

print("Remaining health:", health)  # Expected output: 75
```

---

## 3. Multiplication Assignment (*=) / 곱셈 할당 연산자

**English:** Multiplies the left operand by the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자에 오른쪽 피연산자를 곱하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic multiplication / 기본 곱셈
value = 7
print("Initial value:", value)  # Output: 7
value *= 3  # Same as: value = value * 3
print("After multiplication:", value)  # Output: 21

# String repetition / 문자열 반복
pattern = "AB"
print("Initial pattern:", pattern)  # Output: AB
pattern *= 4  # Same as: pattern = pattern * 4
print("Repeated pattern:", pattern)  # Output: ABABABAB

# List repetition / 리스트 반복
template = [0]
print("Initial template:", template)  # Output: [0]
template *= 5  # Same as: template = template * 5
print("Repeated template:", template)  # Output: [0, 0, 0, 0, 0]

# Compound interest example / 복리 이자 예제
principal = 1000
interest_rate = 1.05  # 5% interest
for year in range(3):
    principal *= interest_rate
    print(f"Year {year + 1}: ${principal:.2f}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Double the quantity / 수량 두 배로 만들기
quantity = 25
# Double the quantity using *= / *=를 사용하여 수량을 두 배로 만드세요
# Write your code here

print("New quantity:", quantity)  # Expected output: 50

# Exercise 2: Create a border / 테두리 만들기
border_char = "*"
# Create a border of 20 asterisks using *= / *=를 사용하여 20개의 별표로 테두리를 만드세요
# Write your code here

print(border_char)  # Expected output: ********************
```

---

## 4. Division Assignment (/=) / 나눗셈 할당 연산자

**English:** Divides the left operand by the right operand and assigns the result (float) to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자로 나누고 결과(실수)를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic division / 기본 나눗셈
total = 100
print("Initial total:", total)  # Output: 100
total /= 4  # Same as: total = total / 4
print("After division:", total)  # Output: 25.0

# Splitting bill / 계산서 나누기
bill = 180
people = 6
bill /= people  # Same as: bill = bill / people
print(f"Each person pays: ${bill:.2f}")  # Output: Each person pays: $30.00

# Average calculation / 평균 계산
sum_grades = 450
num_tests = 5
average = sum_grades
average /= num_tests
print(f"Average grade: {average}")  # Output: Average grade: 90.0

# Halving process / 반으로 나누는 과정
number = 64
steps = 0
while number > 1:
    number /= 2
    steps += 1
    print(f"Step {steps}: {number}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Calculate average speed / 평균 속도 계산
total_distance = 300  # km
travel_time = 4       # hours
# Calculate average speed using /= / /=를 사용하여 평균 속도를 계산하세요
# Write your code here

print(f"Average speed: {total_distance} km/h")  # Expected output: 75.0 km/h

# Exercise 2: Split pizza cost / 피자 비용 나누기
pizza_cost = 24.50
friends = 5
# Divide the cost equally using /= / /=를 사용하여 비용을 균등하게 나누세요
# Write your code here

print(f"Each friend pays: ${pizza_cost:.2f}")  # Expected output: $4.90
```

---

## 5. Floor Division Assignment (//=) / 정수 나눗셈 할당 연산자

**English:** Performs floor division on the left operand by the right operand and assigns the integer result to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자로 정수 나눗셈하고 정수 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic floor division / 기본 정수 나눗셈
items = 17
containers = 5
items //= containers  # Same as: items = items // containers
print(f"Items per container: {items}")  # Output: 3
print(f"Remaining items: {17 % 5}")     # Output: 2

# Converting seconds to minutes / 초를 분으로 변환
total_seconds = 150
total_seconds //= 60  # Same as: total_seconds = total_seconds // 60
print(f"Minutes: {total_seconds}")  # Output: 2

# Page calculation / 페이지 계산
total_words = 1500
words_per_page = 250
pages = total_words
pages //= words_per_page
print(f"Number of full pages: {pages}")  # Output: 6

# Binary representation / 이진 표현
number = 25
binary_digits = []
temp = number
while temp > 0:
    binary_digits.append(temp % 2)
    temp //= 2  # Divide by 2 and keep integer part
binary_digits.reverse()
print(f"Binary of {number}: {''.join(map(str, binary_digits))}")  # Output: 11001
```

### Exercise / 연습문제:
```python
# Exercise 1: Calculate dozens / 다스 계산
eggs = 50
# Calculate how many dozens using //= / //=를 사용하여 몇 다스인지 계산하세요
# Write your code here

print(f"Dozens of eggs: {eggs}")  # Expected output: 4

# Exercise 2: Convert minutes to hours / 분을 시간으로 변환
total_minutes = 185
# Convert to hours using //= / //=를 사용하여 시간으로 변환하세요
# Write your code here

print(f"Hours: {total_minutes}")  # Expected output: 3
```

---

## 6. Modulus Assignment (%=) / 나머지 할당 연산자

**English:** Performs modulus operation on the left operand by the right operand and assigns the remainder to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자로 나머지 연산하고 나머지를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic modulus / 기본 나머지 연산
number = 17
number %= 5  # Same as: number = number % 5
print(f"Remainder: {number}")  # Output: 2

# Check if even or odd / 짝수 홀수 확인
test_number = 29
remainder = test_number
remainder %= 2
if remainder == 0:
    print(f"{test_number} is even")
else:
    print(f"{test_number} is odd")  # Output: 29 is odd

# Circular array indexing / 순환 배열 인덱싱
colors = ["red", "green", "blue", "yellow"]
index = 7
index %= len(colors)  # Wrap around the array
print(f"Color at wrapped index: {colors[index]}")  # Output: yellow

# Time calculation (12-hour format) / 시간 계산 (12시간 형식)
current_hour = 15  # 3 PM in 24-hour format
current_hour %= 12
if current_hour == 0:
    current_hour = 12
print(f"12-hour format: {current_hour} PM")  # Output: 3 PM
```

### Exercise / 연습문제:
```python
# Exercise 1: Find last digit / 마지막 자리수 찾기
large_number = 98765
# Find the last digit using %= / %=를 사용하여 마지막 자리수를 찾으세요
# Write your code here

print(f"Last digit: {large_number}")  # Expected output: 5

# Exercise 2: Day of week calculation / 요일 계산
day_number = 25  # Days since Monday (0)
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# Find the day of week using %= / %=를 사용하여 요일을 찾으세요
# Write your code here

print(f"Day of week: {days_of_week[day_number]}")  # Expected output: Friday
```

---

## 7. Exponentiation Assignment (**=) / 거듭제곱 할당 연산자

**English:** Raises the left operand to the power of the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자의 거듭제곱으로 계산하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic exponentiation / 기본 거듭제곱
base = 3
print(f"Initial base: {base}")  # Output: 3
base **= 4  # Same as: base = base ** 4
print(f"3 to the power of 4: {base}")  # Output: 81

# Square calculation / 제곱 계산
side_length = 7
area = side_length
area **= 2  # Same as: area = area ** 2
print(f"Area of square: {area} square units")  # Output: 49

# Compound growth / 복합 성장
population = 1000
growth_rate = 1.02  # 2% growth
years = 10
for year in range(years):
    if year == 0:
        continue
    temp = population
    temp **= (1 + year * 0.001)  # Slight acceleration in growth
    
final_population = 1000
final_population **= (1 + years * 0.02)
print(f"Population after {years} years: {int(final_population)}")

# Powers of 2 / 2의 거듭제곱
power_of_two = 2
for i in range(5):
    print(f"2^{i+1} = {power_of_two}")
    power_of_two **= 1 if i == 0 else 2**(1/(i+1))  # Demonstrative example
    
# Simple powers of 2
value = 2
print(f"Initial: {value}")
value **= 3
print(f"2^3 = {value}")  # Output: 8
```

### Exercise / 연습문제:
```python
# Exercise 1: Calculate cube / 세제곱 계산
number = 5
# Calculate the cube using **= / **=를 사용하여 세제곱을 계산하세요
# Write your code here

print(f"Cube of 5: {number}")  # Expected output: 125

# Exercise 2: Investment growth / 투자 성장
investment = 10000
annual_rate = 1.08  # 8% annual return
# Calculate value after 5 years using **= / **=를 사용하여 5년 후 가치를 계산하세요
# Write your code here

print(f"Investment value after 5 years: ${investment:.2f}")  # Expected output: ~$14693.28
```

---

## 8. Bitwise AND Assignment (&=) / 비트 AND 할당 연산자

**English:** Performs bitwise AND operation on the left operand with the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자와 오른쪽 피연산자에 비트 AND 연산을 수행하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise AND / 기본 비트 AND
a = 12  # Binary: 1100
print(f"Initial value: {a} (binary: {bin(a)})")
a &= 10  # Binary: 1010, Same as: a = a & 10
print(f"After a &= 10: {a} (binary: {bin(a)})")  # Output: 8 (binary: 0b1000)

# Flag manipulation / 플래그 조작
permissions = 0b111  # Read, Write, Execute permissions (7)
print(f"Initial permissions: {permissions} (binary: {bin(permissions)})")
permissions &= 0b101  # Remove write permission, keep read and execute
print(f"After removing write: {permissions} (binary: {bin(permissions)})")  # Output: 5

# Masking specific bits / 특정 비트 마스킹
data = 0b11010110  # 214 in decimal
print(f"Original data: {data} (binary: {bin(data)})")
mask = 0b00001111  # Keep only last 4 bits
data &= mask
print(f"After masking: {data} (binary: {bin(data)})")  # Output: 6

# Even number check using bitwise / 비트 연산을 사용한 짝수 확인
numbers = [15, 22, 33, 44, 55]
for num in numbers:
    temp = num
    temp &= 1  # Check last bit
    if temp == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
```

### Exercise / 연습문제:
```python
# Exercise 1: Extract lower nibble / 하위 니블 추출
value = 0b10110101  # 181 in decimal
# Extract only the lower 4 bits using &= / &=를 사용하여 하위 4비트만 추출하세요
# Hint: Use mask 0b00001111
# Write your code here

print(f"Lower nibble: {value} (binary: {bin(value)})")  # Expected output: 5

# Exercise 2: Clear specific bit / 특정 비트 지우기
status = 0b11111111  # All flags set (255)
# Clear the 4th bit (from right, counting from 0) using &=
# 4번째 비트를 지우기 위해 &=를 사용하세요 (오른쪽부터, 0부터 시작)
# Hint: Use mask 0b11101111
# Write your code here

print(f"After clearing 4th bit: {status} (binary: {bin(status)})")  # Expected output: 239
```

---

## 9. Bitwise OR Assignment (|=) / 비트 OR 할당 연산자

**English:** Performs bitwise OR operation on the left operand with the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자와 오른쪽 피연산자에 비트 OR 연산을 수행하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise OR / 기본 비트 OR
a = 12  # Binary: 1100
print(f"Initial value: {a} (binary: {bin(a)})")
a |= 5   # Binary: 0101, Same as: a = a | 5
print(f"After a |= 5: {a} (binary: {bin(a)})")  # Output: 13 (binary: 0b1101)

# Setting flags / 플래그 설정
permissions = 0b100  # Only execute permission (4)
print(f"Initial permissions: {permissions} (binary: {bin(permissions)})")
permissions |= 0b010  # Add write permission
print(f"After adding write: {permissions} (binary: {bin(permissions)})")  # Output: 6
permissions |= 0b001  # Add read permission
print(f"After adding read: {permissions} (binary: {bin(permissions)})")   # Output: 7

# Combining bit patterns / 비트 패턴 결합
pattern1 = 0b10100000
pattern2 = 0b00001010
result = pattern1
result |= pattern2
print(f"Combined pattern: {result} (binary: {bin(result)})")  # Output: 170

# Setting specific bits / 특정 비트 설정
status = 0b00000000  # All flags clear
print(f"Initial status: {status}")
status |= (1 << 3)  # Set 4th bit (from right, 0-indexed)
print(f"After setting bit 3: {status} (binary: {bin(status)})")  # Output: 8
status |= (1 << 7)  # Set 8th bit
print(f"After setting bit 7: {status} (binary: {bin(status)})")  # Output: 136
```

### Exercise / 연습문제:
```python
# Exercise 1: Add permission flags / 권한 플래그 추가
user_permissions = 0b001  # Only read permission
# Add write and execute permissions using |=
# |=를 사용하여 쓰기 및 실행 권한을 추가하세요
# Write your code here (add write: 0b010, then execute: 0b100)

print(f"Final permissions: {user_permissions} (binary: {bin(user_permissions)})")  # Expected: 7

# Exercise 2: Set multiple bits / 여러 비트 설정
register = 0b00000000
# Set bits at positions 1, 3, and 5 using |= (0-indexed from right)
# |=를 사용하여 1, 3, 5번째 위치의 비트를 설정하세요
# Hint: use 0b00101010
# Write your code here

print(f"Register value: {register} (binary: {bin(register)})")  # Expected output: 42
```

---

## 10. Bitwise XOR Assignment (^=) / 비트 XOR 할당 연산자

**English:** Performs bitwise XOR operation on the left operand with the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자와 오른쪽 피연산자에 비트 XOR 연산을 수행하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise XOR / 기본 비트 XOR
a = 12  # Binary: 1100
print(f"Initial value: {a} (binary: {bin(a)})")
a ^= 5   # Binary: 0101, Same as: a = a ^ 5
print(f"After a ^= 5: {a} (binary: {bin(a)})")  # Output: 9 (binary: 0b1001)

# Toggle bits / 비트 토글
flags = 0b10101010
print(f"Initial flags: {flags} (binary: {bin(flags)})")
toggle_mask = 0b11110000
flags ^= toggle_mask  # Toggle upper 4 bits
print(f"After toggle: {flags} (binary: {bin(flags)})")  # Output: 90

# Simple encryption/decryption / 간단한 암호화/복호화
message = ord('A')  # ASCII value of 'A' = 65
key = 42
print(f"Original message: {message} ('{chr(message)}')")

# Encrypt / 암호화
encrypted = message
encrypted ^= key
print(f"Encrypted: {encrypted}")

# Decrypt / 복호화
decrypted = encrypted
decrypted ^= key  # XOR with same key to decrypt
print(f"Decrypted: {decrypted} ('{chr(decrypted)}')")  # Should be 'A' again

# Swapping variables without temporary variable / 임시 변수 없이 변수 교환
x = 25
y = 17
print(f"Before swap: x={x}, y={y}")

x ^= y  # x = x ^ y
y ^= x  # y = y ^ x = y ^ (x ^ y) = x
x ^= y  # x = x ^ y = (x ^ y) ^ x = y

print(f"After swap: x={x}, y={y}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Toggle specific bits / 특정 비트 토글
data = 0b11000011  # 195 in decimal
# Toggle bits at positions 2, 3, 4, and 5 using ^=
# ^=를 사용하여 2, 3, 4, 5번째 위치의 비트를 토글하세요
# Hint: create a mask with 1s at positions 2,3,4,5: 0b00111100
# Write your code here

print(f"After toggling: {data} (binary: {bin(data)})")  # Expected output: 231

# Exercise 2: Simple cipher / 간단한 암호
secret_number = 123
cipher_key = 55
# Encrypt the secret number using ^= / ^=를 사용하여 비밀 번호를 암호화하세요
# Write your code here

print(f"Encrypted number: {secret_number}")
# Now decrypt it back (XOR with same key)
# 이제 복호화하세요 (같은 키로 XOR)
# Write your code here

print(f"Decrypted number: {secret_number}")  # Should be 123 again
```

---

## 11. Left Shift Assignment (<<=) / 왼쪽 시프트 할당 연산자

**English:** Performs left shift operation on the left operand by the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자만큼 왼쪽으로 시프트하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic left shift / 기본 왼쪽 시프트
num = 5  # Binary: 101
print(f"Initial value: {num} (binary: {bin(num)})")
num <<= 2  # Same as: num = num << 2, shift left by 2 positions
print(f"After num <<= 2: {num} (binary: {bin(num)})")  # Output: 20 (binary: 0b10100)

# Multiplication by powers of 2 / 2의 거듭제곱으로 곱하기
value = 7
print(f"Original value: {value}")
value <<= 1  # Multiply by 2^1 = 2
print(f"After <<= 1: {value}")  # Output: 14
value <<= 2  # Multiply by 2^2 = 4
print(f"After <<= 2: {value}")  # Output: 56

# Creating bit masks / 비트 마스크 생성
position = 3
mask = 1
mask <<= position  # Create mask with bit set at position 3
print(f"Mask for position {position}: {mask} (binary: {bin(mask)})")  # Output: 8

# Fast calculation / 빠른 계산
# Left shift by n positions = multiply by 2^n
powers_of_2 = []
base = 1
for i in range(8):
    powers_of_2.append(base)
    base <<= 1  # Multiply by 2
print("Powers of 2:", powers_of_2)  # [1, 2, 4, 8, 16, 32, 64, 128]

# Array size doubling simulation / 배열 크기 두 배로 늘리기 시뮬레이션
array_size = 10
print(f"Initial array size: {array_size}")
for expansion in range(4):
    array_size <<= 1  # Double the size
    print(f"After expansion {expansion + 1}: {array_size}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Fast multiplication / 빠른 곱셈
number = 13
# Multiply by 8 using left shift (8 = 2^3, so shift left by 3)
# 왼쪽 시프트를 사용하여 8을 곱하세요 (8 = 2^3이므로 왼쪽으로 3만큼 시프트)
# Write your code here

print(f"13 * 8 = {number}")  # Expected output: 104

# Exercise 2: Create bit flag / 비트 플래그 생성
flag_position = 5
bit_flag = 1
# Create a flag at position 5 using <<= / <<=를 사용하여 5번째 위치에 플래그를 생성하세요
# Write your code here

print(f"Bit flag at position 5: {bit_flag} (binary: {bin(bit_flag)})")  # Expected output: 32
```

---

## 12. Right Shift Assignment (>>=) / 오른쪽 시프트 할당 연산자

**English:** Performs right shift operation on the left operand by the right operand and assigns the result to the left operand.

**한국어:** 왼쪽 피연산자를 오른쪽 피연산자만큼 오른쪽으로 시프트하고 결과를 왼쪽 피연산자에 할당합니다.

### Sample Code / 샘플 코드:
```python
# Basic right shift / 기본 오른쪽 시프트
num = 20  # Binary: 10100
print(f"Initial value: {num} (binary: {bin(num)})")
num >>= 2  # Same as: num = num >> 2, shift right by 2 positions
print(f"After num >>= 2: {num} (binary: {bin(num)})")  # Output: 5 (binary: 0b101)

# Division by powers of 2 / 2의 거듭제곱으로 나누기
value = 64
print(f"Original value: {value}")
value >>= 1  # Divide by 2^1 = 2
print(f"After >>= 1: {value}")  # Output: 32
value >>= 3  # Divide by 2^3 = 8
print(f"After >>= 3: {value}")  # Output: 4

# Extract higher bits / 상위 비트 추출
data = 0b11010110  # 214 in decimal
print(f"Original data: {data} (binary: {bin(data)})")
upper_nibble = data
upper_nibble >>= 4  # Get upper 4 bits
print(f"Upper nibble: {upper_nibble} (binary: {bin(upper_nibble)})")  # Output: 13

# Binary to decimal conversion helper / 이진수를 십진수로 변환하는 도우미
binary_str = "11001"
decimal_value = 0
for i, bit in enumerate(reversed(binary_str)):
    if bit == '1':
        decimal_value += (1 << i)

print(f"Binary {binary_str} = Decimal {decimal_value}")

# Now extract each bit using right shift / 이제 오른쪽 시프트를 사용하여 각 비트 추출
temp = decimal_value
bits = []
while temp > 0:
    bits.append(temp & 1)  # Get last bit
    temp >>= 1  # Remove last bit
bits.reverse()
print(f"Extracted bits: {''.join(map(str, bits))}")

# Fast integer division / 빠른 정수 나눗셈
numbers = [100, 50, 25, 12, 6]
for num in numbers:
    original = num
    num >>= 1  # Divide by 2
    print(f"{original} ÷ 2 = {num}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Fast division / 빠른 나눗셈
value = 96
# Divide by 16 using right shift (16 = 2^4, so shift right by 4)
# 오른쪽 시프트를 사용하여 16으로 나누세요 (16 = 2^4이므로 오른쪽으로 4만큼 시프트)
# Write your code here

print(f"96 ÷ 16 = {value}")  # Expected output: 6

# Exercise 2: Extract upper bits / 상위 비트 추출
byte_value = 0b11110000  # 240 in decimal
# Extract the upper 4 bits using >>= / >>=를 사용하여 상위 4비트를 추출하세요
# Write your code here

print(f"Upper 4 bits: {byte_value} (binary: {bin(byte_value)})")  # Expected output: 15
```

---

## Practical Examples / 실용적인 예제

### Example 1: Grade Calculator / 성적 계산기
```python
# Student grade calculation / 학생 성적 계산
total_points = 0
num_assignments = 0

# Adding assignment scores / 과제 점수 추가
assignment1 = 85
total_points += assignment1
num_assignments += 1

assignment2 = 92
total_points += assignment2
num_assignments += 1

assignment3 = 78
total_points += assignment3
num_assignments += 1

# Calculate average / 평균 계산
average = total_points
average /= num_assignments

print(f"Total points: {total_points}")
print(f"Number of assignments: {num_assignments}")
print(f"Average grade: {average:.1f}")
```

### Example 2: Shopping Cart / 쇼핑 카트
```python
# Shopping cart with discounts / 할인이 있는 쇼핑 카트
cart_total = 0.0
item_count = 0

# Add items / 항목 추가
cart_total += 29.99  # Shirt / 셔츠
item_count += 1

cart_total += 45.50  # Pants / 바지
item_count += 1

cart_total += 15.75  # Socks / 양말
item_count += 1

print(f"Subtotal: ${cart_total:.2f}")
print(f"Items: {item_count}")

# Apply bulk discount / 대량 할인 적용
if item_count >= 3:
    cart_total *= 0.9  # 10% discount / 10% 할인
    print("10% bulk discount applied!")

# Add tax / 세금 추가
tax_rate = 0.08
cart_total *= (1 + tax_rate)

print(f"Final total: ${cart_total:.2f}")
```

### Example 3: Bit Manipulation for Permissions / 권한을 위한 비트 조작
```python
# File permission system / 파일 권한 시스템
READ = 0b001     # 1
WRITE = 0b010    # 2
EXECUTE = 0b100  # 4

# Start with no permissions / 권한 없음으로 시작
user_permissions = 0b000

print(f"Initial permissions: {user_permissions} (binary: {bin(user_permissions)})")

# Grant read permission / 읽기 권한 부여
user_permissions |= READ
print(f"After adding READ: {user_permissions} (binary: {bin(user_permissions)})")

# Grant write permission / 쓰기 권한 부여
user_permissions |= WRITE
print(f"After adding WRITE: {user_permissions} (binary: {bin(user_permissions)})")

# Grant execute permission / 실행 권한 부여
user_permissions |= EXECUTE
print(f"After adding EXECUTE: {user_permissions} (binary: {bin(user_permissions)})")

# Remove write permission / 쓰기 권한 제거
user_permissions &= ~WRITE  # Use bitwise NOT and AND
print(f"After removing WRITE: {user_permissions} (binary: {bin(user_permissions)})")

# Check permissions / 권한 확인
has_read = (user_permissions & READ) != 0
has_write = (user_permissions & WRITE) != 0
has_execute = (user_permissions & EXECUTE) != 0

print(f"Has READ permission: {has_read}")
print(f"Has write permission: {has_write}")
print(f"Has execute permission: {has_execute}")
```

---

## Summary Table / 요약 표

| Operator / 연산자 | Name / 이름 | Example / 예제 | Equivalent / 동등한 표현 |
|-------------------|-------------|----------------|-------------------------|
| `+=` | Addition Assignment / 덧셈 할당 | `x += 5` | `x = x + 5` |
| `-=` | Subtraction Assignment / 뺄셈 할당 | `x -= 3` | `x = x - 3` |
| `*=` | Multiplication Assignment / 곱셈 할당 | `x *= 4` | `x = x * 4` |
| `/=` | Division Assignment / 나눗셈 할당 | `x /= 2` | `x = x / 2` |
| `//=` | Floor Division Assignment / 정수 나눗셈 할당 | `x //= 3` | `x = x // 3` |
| `%=` | Modulus Assignment / 나머지 할당 | `x %= 7` | `x = x % 7` |
| `**=` | Exponentiation Assignment / 거듭제곱 할당 | `x **= 2` | `x = x ** 2` |
| `&=` | Bitwise AND Assignment / 비트 AND 할당 | `x &= 15` | `x = x & 15` |
| `\|=` | Bitwise OR Assignment / 비트 OR 할당 | `x \|= 8` | `x = x \| 8` |
| `^=` | Bitwise XOR Assignment / 비트 XOR 할당 | `x ^= 12` | `x = x ^ 12` |
| `<<=` | Left Shift Assignment / 왼쪽 시프트 할당 | `x <<= 2` | `x = x << 2` |
| `>>=` | Right Shift Assignment / 오른쪽 시프트 할당 | `x >>= 1` | `x = x >> 1` |

---

## Key Benefits / 주요 장점

**English:**
1. **Code Readability**: Makes code more concise and easier to read
2. **Efficiency**: Slightly more efficient as the variable is evaluated only once
3. **Less Error-Prone**: Reduces chances of typos when writing variable names twice
4. **Professional Style**: Widely used in professional Python code

**한국어:**
1. **코드 가독성**: 코드를 더 간결하고 읽기 쉽게 만듭니다
2. **효율성**: 변수가 한 번만 평가되므로 약간 더 효율적입니다
3. **오류 방지**: 변수명을 두 번 쓸 때 발생할 수 있는 오타를 줄입니다
4. **전문적 스타일**: 전문적인 파이썬 코드에서 널리 사용됩니다

---

## Important Notes / 중요 사항

**English:**
- Compound assignment operators modify the original variable
- For immutable types (int, float, string), a new object is created
- For mutable types (list), the original object may be modified
- Bitwise operators work only with integers
- Be careful with operator precedence in complex expressions

**한국어:**
- 복합 할당 연산자는 원래 변수를 수정합니다
- 불변 타입(int, float, string)의 경우 새로운 객체가 생성됩니다
- 가변 타입(list)의 경우 원래 객체가 수정될 수 있습니다
- 비트 연산자는 정수에서만 작동합니다
- 복잡한 표현식에서는 연산자 우선순위에 주의하세요

---

## Final Practice Problems / 종합 연습 문제

### Problem 1: Bank Account Simulation / 은행 계좌 시뮬레이션
```python
# Create a simple bank account simulation
# 간단한 은행 계좌 시뮬레이션을 만드세요

balance = 1000.0
print(f"Starting balance: ${balance}")

# Deposit $250 / 250달러 입금
# Write your code here using +=

# Withdraw $75 / 75달러 출금
# Write your code here using -=

# Apply 2% interest / 2% 이자 적용
# Write your code here using *=

# Pay $50 fee / 50달러 수수료 지불
# Write your code here using -=

print(f"Final balance: ${balance:.2f}")
```

### Problem 2: Text Processing / 텍스트 처리
```python
# Process a document
# 문서를 처리하세요

document = "Python"
print(f"Original: {document}")

# Add " Programming" to the document / " Programming"을 문서에 추가
# Write your code here using +=

# Repeat the document 3 times with space separation
# 문서를 공백으로 구분하여 3번 반복 (hint: first add space, then use *=)
# Write your code here

print(f"Final document: {document}")
```

### Problem 3: Bit Flag Manager / 비트 플래그 관리자
```python
# Manage system flags using bit operations
# 비트 연산을 사용하여 시스템 플래그를 관리하세요

system_flags = 0b00000000
print(f"Initial flags: {system_flags:08b}")

# Set flags at positions 0, 2, and 4 / 0, 2, 4번째 위치의 플래그를 설정
# Write your code here using |=

print(f"After setting flags: {system_flags:08b}")

# Clear flag at position 2 / 2번째 위치의 플래그를 지우기
# Write your code here using &= (hint: use ~(1 << 2))

print(f"After clearing position 2: {system_flags:08b}")

# Toggle flags at positions 1 and 3 / 1, 3번째 위치의 플래그를 토글
# Write your code here using ^=

print(f"After toggling positions 1,3: {system_flags:08b}")
```