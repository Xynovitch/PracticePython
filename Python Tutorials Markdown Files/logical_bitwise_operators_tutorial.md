# Python Logical and Bitwise Operators Tutorial
# 파이썬 논리 연산자와 비트 연산자 튜토리얼

## Table of Contents / 목차
1. [Logical Operators / 논리 연산자](#logical-operators--논리-연산자)
2. [Bitwise Operators / 비트 연산자](#bitwise-operators--비트-연산자)
3. [Practical Examples / 실용적인 예제](#practical-examples--실용적인-예제)
4. [Summary / 요약](#summary--요약)

---

# Logical Operators / 논리 연산자

**English:** Logical operators are used to combine conditional statements and work with Boolean values (True/False). They return Boolean results based on the truth values of their operands.

**한국어:** 논리 연산자는 조건문을 결합하고 부울 값(True/False)을 다루는 데 사용됩니다. 피연산자의 참/거짓 값에 따라 부울 결과를 반환합니다.

## 1. AND Operator (and) / AND 연산자

**English:** The `and` operator returns `True` only when both operands are `True`. If any operand is `False`, it returns `False`.

**한국어:** `and` 연산자는 두 피연산자가 모두 `True`일 때만 `True`를 반환합니다. 하나라도 `False`이면 `False`를 반환합니다.

### Truth Table / 진리표:
```
A     B     A and B
True  True  True
True  False False
False True  False
False False False
```

### Sample Code / 샘플 코드:
```python
# Basic and operations / 기본 and 연산
print("Basic AND operations:")
print(f"True and True = {True and True}")       # Output: True
print(f"True and False = {True and False}")     # Output: False
print(f"False and True = {False and True}")     # Output: False
print(f"False and False = {False and False}")   # Output: False

# Using variables / 변수 사용
a = True
b = False
result = a and b
print(f"\na = {a}, b = {b}")
print(f"a and b = {result}")  # Output: False

# Practical example: Age and license check / 실용적인 예제: 나이와 면허 확인
age = 20
has_license = True
can_drive = age >= 18 and has_license
print(f"\nAge: {age}, Has license: {has_license}")
print(f"Can drive: {can_drive}")  # Output: True

# Multiple conditions / 여러 조건
temperature = 25
humidity = 60
is_sunny = True
perfect_weather = temperature > 20 and humidity < 70 and is_sunny
print(f"\nTemperature: {temperature}°C, Humidity: {humidity}%, Sunny: {is_sunny}")
print(f"Perfect weather: {perfect_weather}")  # Output: True

# Short-circuit evaluation / 단락 평가
print(f"\nShort-circuit evaluation:")
print(f"False and (1/0): ", end="")  # This won't cause division by zero error
try:
    result = False and (1/0)
    print(result)  # Output: False
except:
    print("Error occurred")

# Chaining conditions / 조건 연결
score = 85
attendance = 90
homework = 95
passed = score >= 80 and attendance >= 85 and homework >= 90
print(f"\nScore: {score}, Attendance: {attendance}%, Homework: {homework}")
print(f"Student passed: {passed}")  # Output: True
```

### Exercise / 연습문제:
```python
# Exercise 1: Login validation / 로그인 검증
username = "admin"
password = "password123"
# Check if both username is "admin" AND password is "password123"
# 사용자명이 "admin"이고 비밀번호가 "password123"인지 확인하세요
# Write your code here using 'and'

print(f"Login successful: {login_valid}")  # Expected: True

# Exercise 2: Number range check / 숫자 범위 확인
number = 15
# Check if number is between 10 and 20 (inclusive) using 'and'
# 'and'를 사용하여 숫자가 10과 20 사이(포함)에 있는지 확인하세요
# Write your code here

print(f"Number {number} is in range [10, 20]: {in_range}")  # Expected: True

# Exercise 3: Grade requirements / 성적 요구사항
midterm = 78
final = 82
assignment = 88
# A student passes if ALL scores are >= 75
# 모든 점수가 75점 이상이면 합격입니다
# Write your code here

print(f"Student passes: {student_passes}")  # Expected: True
```

---

## 2. OR Operator (or) / OR 연산자

**English:** The `or` operator returns `True` when at least one operand is `True`. It returns `False` only when both operands are `False`.

**한국어:** `or` 연산자는 최소 하나의 피연산자가 `True`일 때 `True`를 반환합니다. 두 피연산자가 모두 `False`일 때만 `False`를 반환합니다.

### Truth Table / 진리표:
```
A     B     A or B
True  True  True
True  False True
False True  True
False False False
```

### Sample Code / 샘플 코드:
```python
# Basic or operations / 기본 or 연산
print("Basic OR operations:")
print(f"True or True = {True or True}")       # Output: True
print(f"True or False = {True or False}")     # Output: True
print(f"False or True = {False or True}")     # Output: True
print(f"False or False = {False or False}")   # Output: False

# Weekend or holiday check / 주말 또는 휴일 확인
is_weekend = True
is_holiday = False
can_sleep_in = is_weekend or is_holiday
print(f"\nWeekend: {is_weekend}, Holiday: {is_holiday}")
print(f"Can sleep in: {can_sleep_in}")  # Output: True

# Payment method validation / 결제 방법 검증
has_cash = False
has_credit_card = True
has_debit_card = False
can_pay = has_cash or has_credit_card or has_debit_card
print(f"\nCash: {has_cash}, Credit: {has_credit_card}, Debit: {has_debit_card}")
print(f"Can make payment: {can_pay}")  # Output: True

# Emergency contact / 비상 연락처
has_phone = False
has_email = True
has_address = True
can_contact = has_phone or has_email or has_address
print(f"\nPhone: {has_phone}, Email: {has_email}, Address: {has_address}")
print(f"Can contact person: {can_contact}")  # Output: True

# Short-circuit evaluation / 단락 평가
print(f"\nShort-circuit evaluation:")
result = True or (1/0)  # This won't evaluate (1/0)
print(f"True or (1/0) = {result}")  # Output: True

# User permission check / 사용자 권한 확인
is_admin = False
is_moderator = True
is_premium_user = False
has_access = is_admin or is_moderator or is_premium_user
print(f"\nAdmin: {is_admin}, Moderator: {is_moderator}, Premium: {is_premium_user}")
print(f"Has access: {has_access}")  # Output: True
```

### Exercise / 연습문제:
```python
# Exercise 1: Weather activity / 날씨 활동
is_sunny = False
is_cloudy = True
# Can go for a walk if it's sunny OR cloudy (not rainy)
# 맑거나 흐리면(비가 오지 않으면) 산책할 수 있습니다
# Write your code here using 'or'

print(f"Can go for walk: {can_walk}")  # Expected: True

# Exercise 2: Discount eligibility / 할인 자격
is_student = True
is_senior = False
is_member = False
# Gets discount if student OR senior OR member
# 학생이거나 노인이거나 회원이면 할인을 받습니다
# Write your code here

print(f"Eligible for discount: {gets_discount}")  # Expected: True

# Exercise 3: File format support / 파일 형식 지원
file_extension = ".jpg"
# Program supports .jpg OR .png OR .gif formats
# 프로그램은 .jpg, .png, .gif 형식을 지원합니다
# Write your code here

print(f"File format supported: {format_supported}")  # Expected: True
```

---

## 3. NOT Operator (not) / NOT 연산자

**English:** The `not` operator returns the opposite Boolean value. It converts `True` to `False` and `False` to `True`.

**한국어:** `not` 연산자는 반대 부울 값을 반환합니다. `True`를 `False`로, `False`를 `True`로 변환합니다.

### Truth Table / 진리표:
```
A     not A
True  False
False True
```

### Sample Code / 샘플 코드:
```python
# Basic not operations / 기본 not 연산
print("Basic NOT operations:")
print(f"not True = {not True}")   # Output: False
print(f"not False = {not False}") # Output: True

# Double negation / 이중 부정
print(f"not not True = {not not True}")   # Output: True
print(f"not not False = {not not False}") # Output: False

# Practical example: Access control / 실용적인 예제: 접근 제어
is_banned = False
can_access = not is_banned
print(f"\nUser is banned: {is_banned}")
print(f"Can access system: {can_access}")  # Output: True

# Inverting conditions / 조건 반전
is_logged_in = True
needs_login = not is_logged_in
print(f"\nUser logged in: {is_logged_in}")
print(f"Needs to login: {needs_login}")  # Output: False

# Combining with other operators / 다른 연산자와 결합
age = 16
is_adult = age >= 18
is_minor = not is_adult
print(f"\nAge: {age}, Is adult: {is_adult}, Is minor: {is_minor}")

# Complex logical expression / 복잡한 논리 표현식
is_weekday = True
is_working_hours = False
office_closed = not (is_weekday and is_working_hours)
print(f"\nWeekday: {is_weekday}, Working hours: {is_working_hours}")
print(f"Office closed: {office_closed}")  # Output: True

# Negating comparisons / 비교 부정
x = 10
y = 5
not_equal = not (x == y)
print(f"\nx = {x}, y = {y}")
print(f"x is not equal to y: {not_equal}")  # Output: True

# Using with membership / 멤버십과 함께 사용
fruits = ["apple", "banana", "orange"]
item = "grape"
not_in_list = not (item in fruits)
print(f"\nItem '{item}' not in fruits: {not_in_list}")  # Output: True
```

### Exercise / 연습문제:
```python
# Exercise 1: System maintenance / 시스템 유지보수
system_online = True
# System needs maintenance if it's NOT online
# 시스템이 온라인이 아니면 유지보수가 필요합니다
# Write your code here using 'not'

print(f"Needs maintenance: {needs_maintenance}")  # Expected: False

# Exercise 2: Inventory check / 재고 확인
in_stock = False
# Show out of stock message if NOT in stock
# 재고가 없으면 품절 메시지를 표시합니다
# Write your code here

print(f"Show out of stock message: {show_out_of_stock}")  # Expected: True

# Exercise 3: Form validation / 폼 검증
form_complete = False
# Show error if form is NOT complete
# 폼이 완성되지 않았으면 오류를 표시합니다
# Write your code here

print(f"Show form error: {show_error}")  # Expected: True
```

---

# Bitwise Operators / 비트 연산자

**English:** Bitwise operators work on individual bits of integer values. They perform operations at the binary level and are useful for low-level programming, optimization, and working with flags.

**한국어:** 비트 연산자는 정수 값의 개별 비트에 대해 작동합니다. 이진 레벨에서 연산을 수행하며 저수준 프로그래밍, 최적화, 플래그 작업에 유용합니다.

## 1. Bitwise AND (&) / 비트 AND 연산자

**English:** The bitwise AND operator compares each bit of the first operand with the corresponding bit of the second operand. The result bit is 1 only if both bits are 1.

**한국어:** 비트 AND 연산자는 첫 번째 피연산자의 각 비트를 두 번째 피연산자의 해당 비트와 비교합니다. 두 비트가 모두 1일 때만 결과 비트가 1이 됩니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise AND / 기본 비트 AND
print("Basic Bitwise AND operations:")
a = 12  # Binary: 1100
b = 10  # Binary: 1010
result = a & b  # Binary: 1000 = 8
print(f"{a} & {b} = {result}")
print(f"Binary: {bin(a)} & {bin(b)} = {bin(result)}")

# Bit masking example / 비트 마스킹 예제
print("\nBit masking example:")
data = 0b11010110  # 214 in decimal
mask = 0b00001111  # Mask to get lower 4 bits
lower_bits = data & mask
print(f"Data: {data} ({bin(data)})")
print(f"Mask: {mask} ({bin(mask)})")
print(f"Lower 4 bits: {lower_bits} ({bin(lower_bits)})")

# Check if number is even / 숫자가 짝수인지 확인
print("\nChecking if numbers are even:")
numbers = [12, 15, 8, 23, 16]
for num in numbers:
    is_even = (num & 1) == 0  # Check last bit
    print(f"{num} is {'even' if is_even else 'odd'}")

# Flag checking / 플래그 확인
print("\nPermission flag checking:")
READ = 0b001     # 1
WRITE = 0b010    # 2
EXECUTE = 0b100  # 4

user_permissions = 0b111  # All permissions (7)
has_read = (user_permissions & READ) != 0
has_write = (user_permissions & WRITE) != 0
has_execute = (user_permissions & EXECUTE) != 0

print(f"User permissions: {user_permissions} ({bin(user_permissions)})")
print(f"Has READ: {has_read}")
print(f"Has WRITE: {has_write}")
print(f"Has EXECUTE: {has_execute}")

# Extract specific bits / 특정 비트 추출
print("\nExtracting specific bit ranges:")
value = 0b11010110  # 214
# Extract bits 2-4 (positions 2, 3, 4)
mask = 0b00011100  # Positions 2, 3, 4
extracted = (value & mask) >> 2  # Shift right to get the value
print(f"Value: {value} ({bin(value)})")
print(f"Bits 2-4: {extracted}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Color channel extraction / 색상 채널 추출
# RGB color stored as 0xRRGGBB (24-bit)
color = 0xFF5733  # Orange color
# Extract red channel (upper 8 bits) using bitwise AND
# 비트 AND를 사용하여 빨간색 채널(상위 8비트)을 추출하세요
# Hint: Use mask 0xFF0000 and shift right by 16
# Write your code here

print(f"Red channel: {red_channel}")  # Expected: 255

# Exercise 2: Check specific bit / 특정 비트 확인
number = 0b10110100  # 180 in decimal
bit_position = 5
# Check if bit at position 5 is set (1) using bitwise AND
# 비트 AND를 사용하여 5번째 위치의 비트가 설정되어 있는지 확인하세요
# Write your code here

print(f"Bit at position {bit_position} is set: {bit_is_set}")  # Expected: True

# Exercise 3: Multiple flag check / 여러 플래그 확인
status_flags = 0b11010001  # Multiple flags set
required_flags = 0b10010001  # Flags that must be set
# Check if ALL required flags are set using bitwise AND
# 비트 AND를 사용하여 모든 필요한 플래그가 설정되어 있는지 확인하세요
# Write your code here

print(f"All required flags set: {all_flags_set}")  # Expected: True
```

---

## 2. Bitwise OR (|) / 비트 OR 연산자

**English:** The bitwise OR operator compares each bit of the first operand with the corresponding bit of the second operand. The result bit is 1 if either bit is 1.

**한국어:** 비트 OR 연산자는 첫 번째 피연산자의 각 비트를 두 번째 피연산자의 해당 비트와 비교합니다. 어느 한 비트라도 1이면 결과 비트가 1이 됩니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise OR / 기본 비트 OR
print("Basic Bitwise OR operations:")
a = 12  # Binary: 1100
b = 10  # Binary: 1010
result = a | b  # Binary: 1110 = 14
print(f"{a} | {b} = {result}")
print(f"Binary: {bin(a)} | {bin(b)} = {bin(result)}")

# Setting bits / 비트 설정
print("\nSetting specific bits:")
value = 0b00001000  # 8 in decimal
set_bit_2 = value | (1 << 2)  # Set bit at position 2
print(f"Original: {value} ({bin(value)})")
print(f"After setting bit 2: {set_bit_2} ({bin(set_bit_2)})")

# Combining flags / 플래그 결합
print("\nCombining permission flags:")
READ = 0b001     # 1
WRITE = 0b010    # 2
EXECUTE = 0b100  # 4

# Grant read and execute permissions
permissions = 0b000  # Start with no permissions
permissions = permissions | READ | EXECUTE
print(f"Permissions: {permissions} ({bin(permissions)})")

# Adding more permissions
permissions = permissions | WRITE
print(f"After adding WRITE: {permissions} ({bin(permissions)})")

# Creating bit patterns / 비트 패턴 생성
print("\nCreating bit patterns:")
pattern1 = 0b10100000
pattern2 = 0b00001010
combined = pattern1 | pattern2
print(f"Pattern 1: {pattern1} ({bin(pattern1)})")
print(f"Pattern 2: {pattern2} ({bin(pattern2)})")
print(f"Combined: {combined} ({bin(combined)})")

# Setting multiple bits at once / 한 번에 여러 비트 설정
print("\nSetting multiple bits:")
register = 0b00000000
bits_to_set = 0b10101000  # Set bits at positions 3, 5, 7
register = register | bits_to_set
print(f"Register after setting bits: {register} ({bin(register)})")

# RGB color mixing / RGB 색상 혼합
print("\nRGB color mixing:")
red = 0xFF0000    # Pure red
green = 0x00FF00  # Pure green
yellow = red | green  # Yellow = red + green
print(f"Red: {hex(red)}")
print(f"Green: {hex(green)}")
print(f"Yellow (red|green): {hex(yellow)}")
```

### Exercise / 연습문제:
```python
# Exercise 1: Set permission flags / 권한 플래그 설정
base_permissions = 0b001  # Only READ permission
# Add WRITE (0b010) and EXECUTE (0b100) permissions using bitwise OR
# 비트 OR를 사용하여 쓰기(0b010)와 실행(0b100) 권한을 추가하세요
# Write your code here

print(f"Final permissions: {final_permissions} ({bin(final_permissions)})")  # Expected: 7

# Exercise 2: Combine status flags / 상태 플래그 결합
flag_a = 0b00010001
flag_b = 0b10000100
# Combine both flags using bitwise OR
# 비트 OR를 사용하여 두 플래그를 결합하세요
# Write your code here

print(f"Combined flags: {combined_flags} ({bin(combined_flags)})")  # Expected: 0b10010101

# Exercise 3: Set specific bits / 특정 비트 설정
data = 0b11000011
positions_to_set = [1, 4, 6]  # Set bits at these positions
# Set bits at positions 1, 4, and 6 using bitwise OR
# 비트 OR를 사용하여 1, 4, 6번째 위치의 비트를 설정하세요
# Write your code here (use loops or direct calculation)

print(f"Data after setting bits: {result_data} ({bin(result_data)})")  # Expected: 0b11010111
```

---

## 3. Bitwise XOR (^) / 비트 XOR 연산자

**English:** The bitwise XOR (exclusive OR) operator compares each bit of the first operand with the corresponding bit of the second operand. The result bit is 1 if the bits are different.

**한국어:** 비트 XOR(배타적 OR) 연산자는 첫 번째 피연산자의 각 비트를 두 번째 피연산자의 해당 비트와 비교합니다. 비트가 다르면 결과 비트가 1이 됩니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise XOR / 기본 비트 XOR
print("Basic Bitwise XOR operations:")
a = 12  # Binary: 1100
b = 10  # Binary: 1010
result = a ^ b  # Binary: 0110 = 6
print(f"{a} ^ {b} = {result}")
print(f"Binary: {bin(a)} ^ {bin(b)} = {bin(result)}")

# XOR properties / XOR 속성
print("\nXOR properties:")
x = 25
print(f"x = {x}")
print(f"x ^ 0 = {x ^ 0}")  # XOR with 0 gives original number
print(f"x ^ x = {x ^ x}")  # XOR with itself gives 0

# Toggling bits / 비트 토글
print("\nToggling bits:")
value = 0b11001100
toggle_mask = 0b11110000  # Toggle upper 4 bits
toggled = value ^ toggle_mask
print(f"Original: {value} ({bin(value)})")
print(f"Toggled:  {toggled} ({bin(toggled)})")

# Simple encryption/decryption / 간단한 암호화/복호화
print("\nSimple XOR encryption/decryption:")
message = ord('H')  # ASCII value of 'H' = 72
key = 42
print(f"Original message: {message} ('{chr(message)}')")

# Encrypt
encrypted = message ^ key
print(f"Encrypted: {encrypted}")

# Decrypt (XOR again with same key)
decrypted = encrypted ^ key
print(f"Decrypted: {decrypted} ('{chr(decrypted)}')")

# Swapping variables without temp / 임시 변수 없이 변수 교환
print("\nSwapping variables with XOR:")
a = 15
b = 27
print(f"Before swap: a = {a}, b = {b}")

a = a ^ b  # a becomes a^b
b = a ^ b  # b becomes a^b^b = a
a = a ^ b  # a becomes a^b^a = b

print(f"After swap: a = {a}, b = {b}")

# Finding unique number / 유일한 숫자 찾기
print("\nFinding unique number in array:")
# All numbers appear twice except one
numbers = [4, 2, 7, 2, 4, 8, 7]
unique = 0
for num in numbers:
    unique ^= num  # XOR all numbers
print(f"Numbers: {numbers}")
print(f"Unique number: {unique}")  # The one that appears once

# Bit difference detection / 비트 차이 감지
print("\nDetecting bit differences:")
old_value = 0b11001100
new_value = 0b10101101
differences = old_value ^ new_value
print(f"Old value: {old_value} ({bin(old_value)})")
print(f"New value: {new_value} ({bin(new_value)})")
print(f"Differences: {differences} ({bin(differences)})")
```

### Exercise / 연습문제:
```python
# Exercise 1: Toggle LED status / LED 상태 토글
led_status = 0b10110001  # 8 LEDs status
toggle_pattern = 0b11000011  # Toggle specific LEDs
# Toggle LEDs using XOR / XOR를 사용하여 LED를 토글하세요
# Write your code here

print(f"New LED status: {new_status} ({bin(new_status)})")  # Expected: 0b01110010

# Exercise 2: Simple cipher / 간단한 암호
plaintext = "HELLO"
cipher_key = 123
# Encrypt each character using XOR / XOR를 사용하여 각 문자를 암호화하세요
encrypted_message = ""
# Write your code here

print(f"Encrypted message: {[ord(c) for c in encrypted_message]}")

# Now decrypt it back / 이제 복호화하세요
decrypted_message = ""
# Write your code here

print(f"Decrypted message: {decrypted_message}")  # Should be "HELLO"

# Exercise 3: Find missing number / 누락된 숫자 찾기
# Numbers 1 to 10, but one is missing
complete_list = list(range(1, 11))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
incomplete_list = [1, 2, 4, 5, 6, 7, 8, 9, 10]  # Missing 3
# Find the missing number using XOR / XOR를 사용하여 누락된 숫자를 찾으세요
# Hint: XOR all numbers from complete list, then XOR all numbers from incomplete list
# Write your code here

print(f"Missing number: {missing_number}")  # Expected: 3
```

---

## 4. Bitwise NOT (~) / 비트 NOT 연산자

**English:** The bitwise NOT operator inverts all bits of the operand. It changes 1s to 0s and 0s to 1s. In Python, it returns -(x+1) due to two's complement representation.

**한국어:** 비트 NOT 연산자는 피연산자의 모든 비트를 반전시킵니다. 1을 0으로, 0을 1로 바꿉니다. 파이썬에서는 2의 보수 표현으로 인해 -(x+1)을 반환합니다.

### Sample Code / 샘플 코드:
```python
# Basic bitwise NOT / 기본 비트 NOT
print("Basic Bitwise NOT operations:")
x = 5  # Binary: 101
result = ~x
print(f"~{x} = {result}")
print(f"Binary representation (8-bit): {bin(x & 0xFF)} -> {bin(result & 0xFF)}")

# Understanding two's complement / 2의 보수 이해
print("\nTwo's complement explanation:")
for i in range(0, 8):
    not_i = ~i
    print(f"~{i} = {not_i} | Binary: {bin(i & 0xFF)} -> {bin(not_i & 0xFF)}")

# Bit flipping / 비트 뒤집기
print("\nBit flipping with mask:")
value = 0b11001100
# Flip only lower 4 bits using NOT and masking
mask = 0b00001111
flipped_lower = value ^ mask  # XOR with mask to flip specific bits
print(f"Original: {value} ({bin(value)})")
print(f"Flipped lower 4 bits: {flipped_lower} ({bin(flipped_lower)})")

# Creating masks / 마스크 생성
print("\nCreating masks with NOT:")
# Create a mask to clear specific bits
bit_position = 3
clear_mask = ~(1 << bit_position)  # NOT of (1 shifted left by position)
print(f"Mask to clear bit {bit_position}: {clear_mask & 0xFF} ({bin(clear_mask & 0xFF)})")

# Using NOT to clear bits / NOT을 사용하여 비트 지우기
data = 0b11111111  # All bits set
data = data & ~(1 << 2)  # Clear bit at position 2
print(f"After clearing bit 2: {data} ({bin(data)})")

# Inverting flags / 플래그 반전
print("\nInverting flags:")
flags = 0b10101010
inverted = ~flags & 0xFF  # Mask to 8 bits
print(f"Original flags: {flags} ({bin(flags)})")
print(f"Inverted flags: {inverted} ({bin(inverted)})")

# Finding one's complement / 1의 보수 찾기
print("\nOne's complement (for fixed bit width):")
number = 0b11010110  # 214 in 8-bit
ones_complement = ~number & 0xFF  # Keep only 8 bits
print(f"Number: {number} ({bin(number)})")
print(f"One's complement: {ones_complement} ({bin(ones_complement)})")

# Practical example: Inverting a bit pattern / 실용적인 예제: 비트 패턴 반전
print("\nInverting bit patterns:")
pattern = 0b11110000  # Upper nibble set
width = 8
inverted_pattern = ~pattern & ((1 << width) - 1)  # Invert within width
print(f"Original pattern: {pattern} ({bin(pattern)})")
print(f"Inverted pattern: {inverted_pattern} ({bin(inverted_pattern)})")
```

### Exercise / 연습문제:
```python
# Exercise 1: Clear specific bit / 특정 비트 지우기
value = 0b11111111  # All bits set (255)
bit_to_clear = 5
# Clear bit at position 5 using NOT operator / NOT 연산자를 사용하여 5번째 비트를 지우세요
# Hint: Use value & ~(1 << bit_to_clear)
# Write your code here

print(f"After clearing bit {bit_to_clear}: {cleared_value} ({bin(cleared_value)})")  # Expected: 223

# Exercise 2: Invert specific bits / 특정 비트 반전
data = 0b11001100
# Invert only the lower 4 bits using NOT and masking
# NOT과 마스킹을 사용하여 하위 4비트만 반전시키세요
# Write your code here

print(f"After inverting lower 4 bits: {inverted_data} ({bin(inverted_data)})")  # Expected: 0b11000011

# Exercise 3: Create complement / 보수 생성
byte_value = 0b10110100  # 180 in decimal
# Create 8-bit one's complement / 8비트 1의 보수를 생성하세요
# Write your code here

print(f"One's complement: {complement} ({bin(complement)})")  # Expected: 75
```

---

## 5. Left Shift (<<) / 왼쪽 시프트 연산자

**English:** The left shift operator shifts bits to the left by specified positions. Each left shift by 1 position multiplies the number by 2.

**한국어:** 왼쪽 시프트 연산자는 비트를 지정된 위치만큼 왼쪽으로 이동시킵니다. 1위치씩 왼쪽으로 시프트할 때마다 숫자가 2배가 됩니다.

### Sample Code / 샘플 코드:
```python
# Basic left shift / 기본 왼쪽 시프트
print("Basic Left Shift operations:")
x = 5  # Binary: 101
result = x << 1  # Binary: 1010 = 10
print(f"{x} << 1 = {result}")
print(f"Binary: {bin(x)} << 1 = {bin(result)}")

# Multiple shifts / 여러 시프트
print("\nMultiple left shifts:")
value = 3  # Binary: 11
for i in range(1, 5):
    shifted = value << i
    print(f"{value} << {i} = {shifted} (multiply by {2**i})")

# Fast multiplication by powers of 2 / 2의 거듭제곱으로 빠른 곱셈
print("\nFast multiplication using left shift:")
number = 7
multipliers = [2, 4, 8, 16, 32]
for mult in multipliers:
    # Find how many positions to shift (log2 of multiplier)
    shift_positions = mult.bit_length() - 1
    result = number << shift_positions
    print(f"{number} * {mult} = {number} << {shift_positions} = {result}")

# Creating powers of 2 / 2의 거듭제곱 생성
print("\nPowers of 2 using left shift:")
for i in range(8):
    power_of_2 = 1 << i
    print(f"2^{i} = 1 << {i} = {power_of_2}")

# Bit positioning / 비트 위치 설정
print("\nSetting bits at specific positions:")
positions = [0, 2, 4, 6]
result = 0
for pos in positions:
    result |= (1 << pos)  # Set bit at position
    print(f"Setting bit at position {pos}: {result} ({bin(result)})")

# Array indexing optimization / 배열 인덱싱 최적화
print("\nArray size calculations:")
initial_size = 10
for growth in range(4):
    new_size = initial_size << growth  # Multiply by 2^growth
    print(f"Growth step {growth}: {new_size} elements")

# Creating bit masks / 비트 마스크 생성
print("\nCreating bit masks:")
mask_width = 4
mask = (1 << mask_width) - 1  # Create mask with 'width' number of 1s
print(f"Mask for {mask_width} bits: {mask} ({bin(mask)})")

# Efficient flag operations / 효율적인 플래그 연산
print("\nFlag operations with left shift:")
FLAG_A = 1 << 0  # Bit 0
FLAG_B = 1 << 1  # Bit 1
FLAG_C = 1 << 2  # Bit 2
combined_flags = FLAG_A | FLAG_B | FLAG_C
print(f"FLAG_A: {FLAG_A}, FLAG_B: {FLAG_B}, FLAG_C: {FLAG_C}")
print(f"Combined: {combined_flags} ({bin(combined_flags)})")
```

### Exercise / 연습문제:
```python
# Exercise 1: Fast multiplication / 빠른 곱셈
number = 13
# Multiply by 16 using left shift / 왼쪽 시프트를 사용하여 16을 곱하세요
# Hint: 16 = 2^4, so shift left by 4
# Write your code here

print(f"{number} * 16 = {result}")  # Expected: 208

# Exercise 2: Create bit pattern / 비트 패턴 생성
bit_positions = [1, 3, 5, 7]
# Create a number with bits set at given positions using left shift
# 왼쪽 시프트를 사용하여 주어진 위치에 비트가 설정된 숫자를 생성하세요
pattern = 0
# Write your code here

print(f"Bit pattern: {pattern} ({bin(pattern)})")  # Expected: 170 (0b10101010)

# Exercise 3: Calculate array sizes / 배열 크기 계산
base_size = 8
levels = 5
# Calculate sizes for each level (each level doubles the size)
# 각 레벨의 크기를 계산하세요 (각 레벨마다 크기가 두 배가 됩니다)
sizes = []
# Write your code here using left shift

print(f"Array sizes: {sizes}")  # Expected: [8, 16, 32, 64, 128]
```

---

## 6. Right Shift (>>) / 오른쪽 시프트 연산자

**English:** The right shift operator shifts bits to the right by specified positions. Each right shift by 1 position divides the number by 2 (integer division).

**한국어:** 오른쪽 시프트 연산자는 비트를 지정된 위치만큼 오른쪽으로 이동시킵니다. 1위치씩 오른쪽으로 시프트할 때마다 숫자가 2로 나누어집니다(정수 나눗셈).

### Sample Code / 샘플 코드:
```python
# Basic right shift / 기본 오른쪽 시프트
print("Basic Right Shift operations:")
x = 20  # Binary: 10100
result = x >> 2  # Binary: 101 = 5
print(f"{x} >> 2 = {result}")
print(f"Binary: {bin(x)} >> 2 = {bin(result)}")

# Multiple shifts / 여러 시프트
print("\nMultiple right shifts:")
value = 64  # Binary: 1000000
for i in range(1, 7):
    shifted = value >> i
    print(f"{value} >> {i} = {shifted} (divide by {2**i})")

# Fast division by powers of 2 / 2의 거듭제곱으로 빠른 나눗셈
print("\nFast division using right shift:")
number = 100
divisors = [2, 4, 8, 16]
for div in divisors:
    shift_positions = div.bit_length() - 1
    result = number >> shift_positions
    print(f"{number} / {div} = {number} >> {shift_positions} = {result}")

# Extracting higher bits / 상위 비트 추출
print("\nExtracting higher bits:")
data = 0b11010110  # 214 in decimal
print(f"Original data: {data} ({bin(data)})")
upper_4_bits = data >> 4
print(f"Upper 4 bits: {upper_4_bits} ({bin(upper_4_bits)})")

# Binary number analysis / 이진수 분석
print("\nAnalyzing binary representation:")
number = 45  # Binary: 101101
temp = number
bit_count = 0
while temp > 0:
    bit_count += 1
    temp >>= 1
print(f"Number {number} has {bit_count} significant bits")

# Implementing integer division / 정수 나눗셈 구현
print("\nInteger division examples:")
dividends = [17, 25, 33, 48]
for dividend in dividends:
    div_by_2 = dividend >> 1
    div_by_4 = dividend >> 2
    div_by_8 = dividend >> 3
    print(f"{dividend}: ÷2={div_by_2}, ÷4={div_by_4}, ÷8={div_by_8}")

# Color channel extraction / 색상 채널 추출
print("\nRGB color channel extraction:")
color = 0xFF5733  # Orange: Red=255, Green=87, Blue=51
red = (color >> 16) & 0xFF    # Extract red channel
green = (color >> 8) & 0xFF   # Extract green channel
blue = color & 0xFF           # Extract blue channel
print(f"Color: {hex(color)}")
print(f"Red: {red}, Green: {green}, Blue: {blue}")

# Bit counting / 비트 계산
print("\nCounting set bits using right shift:")
numbers = [15, 23, 31, 42]
for num in numbers:
    temp = num
    count = 0
    while temp:
        if temp & 1:  # Check if last bit is set
            count += 1
        temp >>= 1    # Remove last bit
    print(f"Number {num} has {count} set bits")
```

### Exercise / 연습문제:
```python
# Exercise 1: Fast division / 빠른 나눗셈
value = 144
# Divide by 8 using right shift / 오른쪽 시프트를 사용하여 8로 나누세요
# Hint: 8 = 2^3, so shift right by 3
# Write your code here

print(f"{value} ÷ 8 = {result}")  # Expected: 18

# Exercise 2: Extract nibbles / 니블 추출
byte_value = 0b11010110  # 214 in decimal
# Extract upper and lower nibbles (4-bit groups) using right shift
# 오른쪽 시프트를 사용하여 상위와 하위 니블(4비트 그룹)을 추출하세요
# Write your code here

print(f"Upper nibble: {upper_nibble}, Lower nibble: {lower_nibble}")  # Expected: 13, 6

# Exercise 3: Find highest set bit / 최고 위치 비트 찾기
number = 100  # Binary: 1100100
# Find the position of the highest set bit using right shift
# 오른쪽 시프트를 사용하여 최고 위치 설정 비트의 위치를 찾으세요
position = 0
temp = number
# Write your code here

print(f"Highest set bit in {number} is at position: {position}")  # Expected: 6
```

---

# Combining Logical and Bitwise Operators / 논리 연산자와 비트 연산자 결합

## Practical Examples / 실용적인 예제

### Example 1: User Permission System / 사용자 권한 시스템
```python
print("=== User Permission System ===")

# Define permission flags / 권한 플래그 정의
READ = 1 << 0      # 0001 = 1
WRITE = 1 << 1     # 0010 = 2
EXECUTE = 1 << 2   # 0100 = 4
ADMIN = 1 << 3     # 1000 = 8

# User permissions / 사용자 권한
user1_permissions = READ | WRITE  # Regular user
user2_permissions = READ | WRITE | EXECUTE | ADMIN  # Admin user
user3_permissions = READ  # Read-only user

def check_access(user_perms, required_perms):
    """Check if user has required permissions"""
    has_permission = (user_perms & required_perms) == required_perms
    return has_permission

def describe_permissions(perms):
    """Describe what permissions a user has"""
    description = []
    if perms & READ:
        description.append("READ")
    if perms & WRITE:
        description.append("WRITE")
    if perms & EXECUTE:
        description.append("EXECUTE")
    if perms & ADMIN:
        description.append("ADMIN")
    return ", ".join(description)

# Test permission system / 권한 시스템 테스트
users = [
    ("User1", user1_permissions),
    ("User2", user2_permissions),
    ("User3", user3_permissions)
]

for name, perms in users:
    print(f"\n{name} permissions: {describe_permissions(perms)}")
    
    # Check various access levels
    can_read = check_access(perms, READ)
    can_write = check_access(perms, WRITE)
    can_execute = check_access(perms, EXECUTE)
    can_admin = check_access(perms, ADMIN)
    can_full_access = check_access(perms, READ | WRITE | EXECUTE)
    
    print(f"  Can read: {can_read}")
    print(f"  Can write: {can_write}")
    print(f"  Can execute: {can_execute}")
    print(f"  Can admin: {can_admin}")
    print(f"  Has full access: {can_full_access}")
```

### Example 2: Network Protocol Parser / 네트워크 프로토콜 파서
```python
print("\n=== Network Protocol Parser ===")

def parse_tcp_flags(flags_byte):
    """Parse TCP flags from a byte"""
    FIN = 1 << 0    # 0001
    SYN = 1 << 1    # 0010
    RST = 1 << 2    # 0100
    PSH = 1 << 3    # 1000
    ACK = 1 << 4    # 10000
    URG = 1 << 5    # 100000
    
    result = {
        'FIN': bool(flags_byte & FIN),
        'SYN': bool(flags_byte & SYN),
        'RST': bool(flags_byte & RST),
        'PSH': bool(flags_byte & PSH),
        'ACK': bool(flags_byte & ACK),
        'URG': bool(flags_byte & URG)
    }
    return result

def classify_connection(flags):
    """Classify the type of TCP connection"""
    if flags['SYN'] and not flags['ACK']:
        return "Connection Request"
    elif flags['SYN'] and flags['ACK']:
        return "Connection Acknowledgment"
    elif flags['FIN']:
        return "Connection Close"
    elif flags['RST']:
        return "Connection Reset"
    elif flags['ACK']:
        return "Data Transfer"
    else:
        return "Unknown"

# Test with different TCP flag combinations
test_packets = [
    0b000010,  # SYN
    0b010010,  # SYN + ACK
    0b000001,  # FIN
    0b000100,  # RST
    0b010000,  # ACK
]

for i, packet in enumerate(test_packets):
    flags = parse_tcp_flags(packet)
    connection_type = classify_connection(flags)
    print(f"\nPacket {i+1}: {packet:06b}")
    print(f"Flags: {flags}")
    print(f"Connection type: {connection_type}")
```

### Example 3: Game State Manager / 게임 상태 관리자
```python
print("\n=== Game State Manager ===")

# Game state flags / 게임 상태 플래그
PAUSED = 1 << 0       # 000001
GAME_OVER = 1 << 1    # 000010
SOUND_ON = 1 << 2     # 000100
MUSIC_ON = 1 << 3     # 001000
FULLSCREEN = 1 << 4   # 010000
DEBUG_MODE = 1 << 5   # 100000

class GameState:
    def __init__(self):
        self.state = SOUND_ON | MUSIC_ON  # Default: sound and music on
    
    def set_flag(self, flag):
        """Set a specific flag"""
        self.state |= flag
    
    def clear_flag(self, flag):
        """Clear a specific flag"""
        self.state &= ~flag
    
    def toggle_flag(self, flag):
        """Toggle a specific flag"""
        self.state ^= flag
    
    def has_flag(self, flag):
        """Check if flag is set"""
        return bool(self.state & flag)
    
    def describe_state(self):
        """Describe current game state"""
        flags = []
        if self.has_flag(PAUSED):
            flags.append("PAUSED")
        if self.has_flag(GAME_OVER):
            flags.append("GAME_OVER")
        if self.has_flag(SOUND_ON):
            flags.append("SOUND_ON")
        if self.has_flag(MUSIC_ON):
            flags.append("MUSIC_ON")
        if self.has_flag(FULLSCREEN):
            flags.append("FULLSCREEN")
        if self.has_flag(DEBUG_MODE):
            flags.append("DEBUG_MODE")
        
        return f"State: {self.state:06b} | Flags: {', '.join(flags) if flags else 'None'}"

# Test game state management / 게임 상태 관리 테스트
game = GameState()
print(f"Initial: {game.describe_state()}")

# Game actions / 게임 액션
print("\n--- Game Actions ---")
game.set_flag(PAUSED)
print(f"After pause: {game.describe_state()}")

game.toggle_flag(FULLSCREEN)
print(f"After toggle fullscreen: {game.describe_state()}")

game.clear_flag(SOUND_ON)
print(f"After mute sound: {game.describe_state()}")

game.set_flag(DEBUG_MODE)
print(f"After enable debug: {game.describe_state()}")

# Check game conditions / 게임 조건 확인
can_play = not game.has_flag(PAUSED) and not game.has_flag(GAME_OVER)
audio_enabled = game.has_flag(SOUND_ON) or game.has_flag(MUSIC_ON)

print(f"\nCan play game: {can_play}")
print(f"Audio enabled: {audio_enabled}")
```

---

# Summary / 요약

## Logical Operators Summary / 논리 연산자 요약

| Operator | Name | Description | Example |
|----------|------|-------------|---------|
| `and` | AND | True if both operands are True | `True and False` → `False` |
| `or` | OR | True if at least one operand is True | `True or False` → `True` |
| `not` | NOT | Returns opposite Boolean value | `not True` → `False` |

**Korean:**
| 연산자 | 이름 | 설명 | 예제 |
|--------|------|------|------|
| `and` | AND | 두 피연산자가 모두 True일 때 True | `True and False` → `False` |
| `or` | OR | 적어도 하나의 피연산자가 True일 때 True | `True or False` → `True` |
| `not` | NOT | 반대 부울 값을 반환 | `not True` → `False` |

## Bitwise Operators Summary / 비트 연산자 요약

| Operator | Name | Description | Example |
|----------|------|-------------|---------|
| `&` | AND | 1 if both bits are 1 | `12 & 10` → `8` |
| `\|` | OR | 1 if either bit is 1 | `12 \| 10` → `14` |
| `^` | XOR | 1 if bits are different | `12 ^ 10` → `6` |
| `~` | NOT | Inverts all bits | `~5` → `-6` |
| `<<` | Left Shift | Shifts bits left | `5 << 1` → `10` |
| `>>` | Right Shift | Shifts bits right | `10 >> 1` → `5` |

**Korean:**
| 연산자 | 이름 | 설명 | 예제 |
|--------|------|------|------|
| `&` | AND | 두 비트가 모두 1일 때 1 | `12 & 10` → `8` |
| `\|` | OR | 어느 한 비트라도 1일 때 1 | `12 \| 10` → `14` |
| `^` | XOR | 비트가 다를 때 1 | `12 ^ 10` → `6` |
| `~` | NOT | 모든 비트를 반전 | `~5` → `-6` |
| `<<` | 왼쪽 시프트 | 비트를 왼쪽으로 이동 | `5 << 1` → `10` |
| `>>` | 오른쪽 시프트 | 비트를 오른쪽으로 이동 | `10 >> 1` → `5` |

## Key Differences / 주요 차이점

**English:**
- **Logical operators** work with Boolean values and expressions
- **Bitwise operators** work with individual bits of integers
- **Short-circuit evaluation**: `and` and `or` stop evaluating when result is determined
- **Bitwise operations** are faster for certain mathematical operations
- **Use cases**: Logical for conditions, bitwise for flags and low-level operations

**Korean:**
- **논리 연산자**는 부울 값과 표현식으로 작업합니다
- **비트 연산자**는 정수의 개별 비트로 작업합니다
- **단락 평가**: `and`와 `or`는 결과가 결정되면 평가를 중단합니다
- **비트 연산**은 특정 수학적 연산에서 더 빠릅니다
- **사용 사례**: 논리는 조건문에, 비트는 플래그와 저수준 연산에 사용

## Final Practice Problems / 종합 연습 문제

### Problem 1: Advanced Permission System / 고급 권한 시스템
```python
# Create an advanced file permission system
# 고급 파일 권한 시스템을 만드세요

OWNER_READ = 1 << 8     # 256
OWNER_WRITE = 1 << 7    # 128
OWNER_EXECUTE = 1 << 6  # 64
GROUP_READ = 1 << 5     # 32
GROUP_WRITE = 1 << 4    # 16
GROUP_EXECUTE = 1 << 3  # 8
OTHER_READ = 1 << 2     # 4
OTHER_WRITE = 1 << 1    # 2
OTHER_EXECUTE = 1 << 0  # 1

# Create permissions: rwxr--r-- (owner: rwx, group: r--, other: r--)
file_permissions = 0
# Write your code here to set appropriate flags

print(f"File permissions: {file_permissions:09b}")

# Check if owner can read AND write
owner_can_modify = False
# Write your code here

# Check if anyone (owner OR group OR other) can execute
anyone_can_execute = False
# Write your code here

print(f"Owner can modify: {owner_can_modify}")
print(f"Anyone can execute: {anyone_can_execute}")
```

### Problem 2: Data Validation / 데이터 검증
```python
# Validate user input using logical and bitwise operations
# 논리 및 비트 연산을 사용하여 사용자 입력을 검증하세요

def validate_user_data(age, email, password, preferences):
    """
    Validate user registration data
    preferences is a bitmask: bit0=newsletter, bit1=notifications, bit2=marketing
    """
    
    # Age validation: must be between 13 and 120
    valid_age = False
    # Write your code here
    
    # Email validation: must contain @ and .
    valid_email = False
    # Write your code here
    
    # Password validation: length >= 8 AND contains digit AND contains letter
    has_digit = any(c.isdigit() for c in password)
    has_letter = any(c.isalpha() for c in password)
    valid_password = False
    # Write your code here
    
    # Preference validation: must have at least newsletter OR notifications enabled
    newsletter_enabled = False  # Check bit 0
    notifications_enabled = False  # Check bit 1
    valid_preferences = False
    # Write your code here
    
    # Overall validation: ALL conditions must be true
    all_valid = False
    # Write your code here
    
    return {
        'age_valid': valid_age,
        'email_valid': valid_email,
        'password_valid': valid_password,
        'preferences_valid': valid_preferences,
        'all_valid': all_valid
    }

# Test cases
test_data = [
    (25, "user@example.com", "password123", 0b101),  # Valid
    (12, "invalid-email", "pass", 0b000),            # Invalid
    (30, "test@domain.com", "securepass1", 0b010),   # Valid
]

for i, (age, email, password, prefs) in enumerate(test_data):
    result = validate_user_data(age, email, password, prefs)
    print(f"\nTest {i+1}: {result}")
```