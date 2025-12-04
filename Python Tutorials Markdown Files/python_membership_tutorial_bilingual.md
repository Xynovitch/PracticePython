# Python Membership Operators Tutorial / Python 멤버십 연산자 튜토리얼

## What are Membership Operators? / 멤버십 연산자란?

**English:** Membership operators in Python are used to test whether a value exists within a sequence (such as strings, lists, tuples, sets, or dictionaries). They help you check if something is present or absent in your data structures.

**한국어:** Python의 멤버십 연산자는 값이 시퀀스(문자열, 리스트, 튜플, 셋, 딕셔너리 등) 내에 존재하는지 테스트하는 데 사용됩니다. 데이터 구조에 특정 요소가 있는지 없는지 확인하는 데 도움이 됩니다.

Python has two membership operators / Python에는 두 개의 멤버십 연산자가 있습니다:
- `in` - returns True if value is found / 값이 발견되면 True 반환
- `not in` - returns True if value is NOT found / 값이 발견되지 않으면 True 반환

---

## The `in` Operator / `in` 연산자

### Basic Syntax / 기본 구문
```python
value in sequence
```

**English:** The `in` operator checks if a value exists in a sequence and returns `True` if found, `False` if not found.

**한국어:** `in` 연산자는 값이 시퀀스에 존재하는지 확인하고, 찾으면 `True`, 찾지 못하면 `False`를 반환합니다.

### Examples with Strings / 문자열 예제

```python
# English example / 영어 예제
greeting = "Hello, World!"
print('H' in greeting)          # True - 'H'가 문자열에 있음
print('hello' in greeting)      # False - 대소문자 구분함
print('World' in greeting)      # True - 'World' 부분 문자열이 존재
print('Python' in greeting)     # False - 'Python'이 없음

# Korean example / 한국어 예제
message = "안녕하세요, 파이썬!"
print('안녕' in message)         # True - '안녕'이 문자열에 있음
print('파이썬' in message)        # True - '파이썬'이 문자열에 있음
print('자바' in message)         # False - '자바'가 없음
```

**English:** Notice that string membership checks for substrings, not individual characters only. It's also case-sensitive.

**한국어:** 문자열 멤버십은 개별 문자뿐만 아니라 부분 문자열도 확인한다는 점에 주목하세요. 또한 대소문자를 구분합니다.

### Examples with Lists / 리스트 예제

```python
# English example / 영어 예제
fruits = ['apple', 'banana', 'orange', 'grape']
print('apple' in fruits)        # True - 'apple'이 리스트에 있음
print('mango' in fruits)        # False - 'mango'가 없음
print('APPLE' in fruits)        # False - 대소문자 구분함

# Korean example / 한국어 예제
colors = ['빨강', '파랑', '노랑', '초록']
print('빨강' in colors)          # True - '빨강'이 리스트에 있음
print('보라' in colors)          # False - '보라'가 없음

# Numbers example / 숫자 예제
numbers = [1, 2, 3, 4, 5]
print(3 in numbers)             # True - 3이 리스트에 있음
print(6 in numbers)             # False - 6이 없음
```

### Examples with Tuples / 튜플 예제

```python
# Coordinates example / 좌표 예제
coordinates = (10, 20, 30, 40)
print(20 in coordinates)        # True - 20이 튜플에 있음
print(25 in coordinates)        # False - 25가 없음

# Mixed data types / 혼합 데이터 타입
mixed_tuple = ('hello', 42, True, 3.14)
print(42 in mixed_tuple)        # True - 42가 튜플에 있음
print('Hello' in mixed_tuple)   # False - 대소문자가 다름
```

### Examples with Sets / 셋 예제

```python
# English example / 영어 예제
programming_languages = {'Python', 'Java', 'C++', 'JavaScript'}
print('Python' in programming_languages)    # True
print('Ruby' in programming_languages)      # False

# Korean example / 한국어 예제
subjects = {'수학', '영어', '과학', '역사'}
print('수학' in subjects)                    # True - '수학'이 셋에 있음
print('음악' in subjects)                    # False - '음악'이 없음
```

**English:** Sets are very efficient for membership testing due to their hash-based implementation.

**한국어:** 셋은 해시 기반 구현으로 인해 멤버십 테스트에 매우 효율적입니다.

### Examples with Dictionaries / 딕셔너리 예제

```python
# English example / 영어 예제
student = {'name': 'Alice', 'age': 20, 'grade': 'A'}
print('name' in student)        # True - 키 'name'이 존재함
print('Alice' in student)       # False - 값은 기본적으로 확인하지 않음
print('height' in student)      # False - 키 'height'가 없음

# To check values / 값을 확인하려면
print('Alice' in student.values())  # True - 값에서 'Alice' 찾음

# Korean example / 한국어 예제
person = {'이름': '김철수', '나이': 25, '직업': '개발자'}
print('이름' in person)              # True - 키 '이름'이 존재
print('김철수' in person.values())    # True - 값에서 찾음
print('주소' in person)              # False - 키 '주소'가 없음
```

**English:** Important: For dictionaries, `in` checks keys by default, not values!

**한국어:** 중요: 딕셔너리에서 `in`은 기본적으로 키를 확인하며, 값을 확인하지 않습니다!

---

## The `not in` Operator / `not in` 연산자

### Basic Syntax / 기본 구문
```python
value not in sequence
```

**English:** The `not in` operator is the logical opposite of `in`. It returns `True` if the value is NOT found in the sequence.

**한국어:** `not in` 연산자는 `in`의 논리적 반대입니다. 값이 시퀀스에서 발견되지 않으면 `True`를 반환합니다.

### Examples / 예제

```python
# String example / 문자열 예제
text = "Python is powerful"
print('Java' not in text)           # True - 'Java'가 없음
print('Python' not in text)         # False - 'Python'이 있음

# List example / 리스트 예제
even_numbers = [2, 4, 6, 8, 10]
print(3 not in even_numbers)        # True - 3이 없음 (홀수)
print(4 not in even_numbers)        # False - 4가 있음 (짝수)

# Korean example / 한국어 예제
days = ['월요일', '화요일', '수요일']
print('목요일' not in days)          # True - '목요일'이 없음
print('월요일' not in days)          # False - '월요일'이 있음
```

---

## Practical Applications / 실용적인 활용

### 1. Input Validation / 입력 검증

```python
# English version / 영어 버전
def validate_choice_en():
    valid_options = ['yes', 'no', 'maybe']
    user_input = input("Enter your choice (yes/no/maybe): ").lower().strip()
    
    if user_input in valid_options:
        print("✓ Valid choice!")
        return user_input
    else:
        print("✗ Invalid choice. Please choose from: yes, no, maybe")
        return None

# Korean version / 한국어 버전
def validate_choice_ko():
    valid_options = ['예', '아니오', '모름']
    user_input = input("선택하세요 (예/아니오/모름): ").strip()
    
    if user_input in valid_options:
        print("✓ 유효한 선택입니다!")
        return user_input
    else:
        print("✗ 잘못된 선택입니다. 다음 중에서 선택하세요: 예, 아니오, 모름")
        return None
```

### 2. Email/Content Filtering / 이메일/콘텐츠 필터링

```python
# English version / 영어 버전
def check_spam_en(email_content):
    spam_keywords = ['free money', 'click here', 'urgent', 'winner']
    email_lower = email_content.lower()
    
    for keyword in spam_keywords:
        if keyword in email_lower:
            return f"⚠️ Potential spam detected: contains '{keyword}'"
    
    return "✓ Email appears clean"

# Korean version / 한국어 버전
def check_spam_ko(email_content):
    spam_keywords = ['무료돈', '클릭하세요', '긴급', '당첨']
    
    for keyword in spam_keywords:
        if keyword in email_content:
            return f"⚠️ 스팸 의심: '{keyword}' 포함"
    
    return "✓ 이메일이 깨끗해 보입니다"

# Example usage / 사용 예제
email1 = "Hello, this is a normal business email"
email2 = "안녕하세요, 이것은 정상적인 업무 이메일입니다"
print(check_spam_en(email1))
print(check_spam_ko(email2))
```

### 3. Password Validation / 비밀번호 검증

```python
def validate_password(password):
    """
    English: Validate password requirements
    한국어: 비밀번호 요구사항 검증
    """
    requirements = {
        'min_length': len(password) >= 8,
        'has_digit': any(char in '0123456789' for char in password),
        'has_upper': any(char in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' for char in password),
        'has_lower': any(char in 'abcdefghijklmnopqrstuvwxyz' for char in password),
        'has_special': any(char in '!@#$%^&*()_+-=' for char in password)
    }
    
    issues_en = []
    issues_ko = []
    
    if not requirements['min_length']:
        issues_en.append("at least 8 characters")
        issues_ko.append("최소 8자")
    
    if not requirements['has_digit']:
        issues_en.append("at least one digit")
        issues_ko.append("최소 하나의 숫자")
    
    if not requirements['has_upper']:
        issues_en.append("at least one uppercase letter")
        issues_ko.append("최소 하나의 대문자")
    
    if not requirements['has_lower']:
        issues_en.append("at least one lowercase letter")
        issues_ko.append("최소 하나의 소문자")
    
    if not requirements['has_special']:
        issues_en.append("at least one special character")
        issues_ko.append("최소 하나의 특수문자")
    
    if issues_en:
        return f"Password needs: {', '.join(issues_en)} / 비밀번호 요구사항: {', '.join(issues_ko)}"
    else:
        return "✓ Password is strong! / 비밀번호가 강력합니다!"

# Test examples / 테스트 예제
test_passwords = ["weak", "StrongPass123!", "password", "UPPERCASE123"]
for pwd in test_passwords:
    print(f"'{pwd}': {validate_password(pwd)}")
```

---

## Important Notes / 중요 사항

### 1. Case Sensitivity / 대소문자 구분

```python
# English example / 영어 예제
print('A' in 'apple')      # False - 대소문자가 다름
print('a' in 'apple')      # True - 정확히 일치

# Korean example with English letters / 영어 글자가 포함된 한국어 예제
text_mixed = "Python을 배우는 중입니다"
print('python' in text_mixed)    # False - 소문자
print('Python' in text_mixed)    # True - 대문자 일치
```

**English:** Always remember that membership testing is case-sensitive for strings!

**한국어:** 문자열에 대한 멤버십 테스트는 항상 대소문자를 구분한다는 것을 기억하세요!

### 2. Dictionary Key vs Value Checking / 딕셔너리 키 vs 값 확인

```python
student_data = {
    'name': '김학생',
    'student_id': 12345,
    'major': '컴퓨터과학'
}

# Checking keys / 키 확인 (기본 동작)
print('name' in student_data)              # True
print('김학생' in student_data)            # False - 이것은 값임

# Checking values explicitly / 명시적으로 값 확인
print('김학생' in student_data.values())   # True
print(12345 in student_data.values())     # True

# Checking key-value pairs / 키-값 쌍 확인
print(('name', '김학생') in student_data.items())  # True
```

### 3. Performance Differences / 성능 차이

```python
# English explanation / 영어 설명
"""
Performance comparison:
- Lists/Tuples: O(n) - slower for large data
- Sets/Dictionaries: O(1) average - much faster
"""

# Korean explanation / 한국어 설명
"""
성능 비교:
- 리스트/튜플: O(n) - 큰 데이터에 대해 느림
- 셋/딕셔너리: 평균 O(1) - 훨씬 빠름
"""

import time

# Creating test data / 테스트 데이터 생성
large_list = list(range(100000))
large_set = set(range(100000))
search_value = 99999

# Testing list performance / 리스트 성능 테스트
start = time.time()
result1 = search_value in large_list
list_time = time.time() - start

# Testing set performance / 셋 성능 테스트
start = time.time()
result2 = search_value in large_set
set_time = time.time() - start

print(f"List search time: {list_time:.6f} seconds")
print(f"Set search time: {set_time:.6f} seconds")
print(f"Set is {list_time/set_time:.1f}x faster!")
```

---

## Exercises / 연습 문제

### Exercise 1: Basic Membership Testing / 기본 멤버십 테스트

**English:** Write a program that checks if given items are in a shopping list.

**한국어:** 주어진 항목들이 쇼핑 목록에 있는지 확인하는 프로그램을 작성하세요.

```python
# Your code here / 여기에 코드를 작성하세요
shopping_list = ['milk', 'bread', 'eggs', 'butter', 'cheese']
items_to_check = ['milk', 'yogurt', 'bread', 'meat']

# Expected output / 예상 출력:
# milk: ✓ Found in shopping list / 쇼핑 목록에 있음
# yogurt: ✗ Not in shopping list / 쇼핑 목록에 없음
# bread: ✓ Found in shopping list / 쇼핑 목록에 있음
# meat: ✗ Not in shopping list / 쇼핑 목록에 없음
```

### Exercise 2: User Registration Validation / 사용자 등록 검증

**English:** Create a function that validates if a username is available (not in existing users list) and meets requirements.

**한국어:** 사용자명이 사용 가능한지(기존 사용자 목록에 없는지) 확인하고 요구사항을 충족하는지 검증하는 함수를 만드세요.

```python
existing_users = ['admin', 'user123', 'guest', 'test_user', 'developer']
forbidden_names = ['root', 'administrator', 'system', 'null', 'undefined']

def validate_username(username):
    """
    Requirements / 요구사항:
    1. Not in existing_users / 기존 사용자에 없어야 함
    2. Not in forbidden_names / 금지된 이름에 없어야 함
    3. Length between 3-20 characters / 길이가 3-20자
    4. No spaces allowed / 공백 허용 안 함
    """
    # Your code here / 여기에 코드를 작성하세요
    pass

# Test cases / 테스트 케이스
test_usernames = ['newuser', 'admin', 'root', 'a', 'valid_username_123', 'user with spaces']
```

### Exercise 3: Word Game / 단어 게임

**English:** Create a word guessing game where players guess if letters are in a secret word.

**한국어:** 플레이어가 글자들이 비밀 단어에 있는지 추측하는 단어 추측 게임을 만드세요.

```python
import random

def word_guessing_game():
    # Word lists / 단어 목록
    english_words = ['python', 'programming', 'computer', 'algorithm', 'database']
    korean_words = ['프로그래밍', '컴퓨터', '알고리즘', '데이터베이스', '소프트웨어']
    
    # Your code here / 여기에 코드를 작성하세요
    # 1. Randomly select a word / 무작위로 단어 선택
    # 2. Let user guess letters / 사용자가 글자 추측하게 함
    # 3. Show if letter is in the word / 글자가 단어에 있는지 표시
    # 4. Track guessed letters / 추측한 글자들 추적
    pass
```

### Exercise 4: Data Analysis / 데이터 분석

**English:** Analyze student performance data to find patterns.

**한국어:** 학생 성과 데이터를 분석하여 패턴을 찾으세요.

```python
students_data = [
    {'name': 'Alice', 'subjects': ['Math', 'Science', 'English'], 'grades': ['A', 'B', 'A']},
    {'name': 'Bob', 'subjects': ['Math', 'History', 'Art'], 'grades': ['B', 'A', 'C']},
    {'name': '김민수', 'subjects': ['수학', '과학', '영어'], 'grades': ['A', 'A', 'B']},
    {'name': '이영희', 'subjects': ['수학', '역사', '미술'], 'grades': ['B', 'B', 'A']},
]

def analyze_student_data(data):
    """
    Tasks / 과제:
    1. Find students taking 'Math' or '수학' / 수학을 듣는 학생 찾기
    2. Find students with 'A' grades / A학점을 받은 학생 찾기
    3. Find students taking both Math and Science / 수학과 과학을 모두 듣는 학생 찾기
    """
    # Your code here / 여기에 코드를 작성하세요
    pass
```

### Exercise 5: Social Media Filter / 소셜 미디어 필터

**English:** Create a content moderation system that filters inappropriate content.

**한국어:** 부적절한 콘텐츠를 필터링하는 콘텐츠 조정 시스템을 만드세요.

```python
def content_moderator(post_content, language='en'):
    """
    Create a system that checks for inappropriate content
    부적절한 콘텐츠를 확인하는 시스템을 만드세요
    """
    
    inappropriate_words_en = ['spam', 'hate', 'violence', 'scam']
    inappropriate_words_ko = ['스팸', '혐오', '폭력', '사기']
    
    positive_words_en = ['love', 'peace', 'help', 'support', 'kindness']
    positive_words_ko = ['사랑', '평화', '도움', '지원', '친절']
    
    # Your code here / 여기에 코드를 작성하세요
    # Return analysis results / 분석 결과 반환
    pass

# Test posts / 테스트 포스트
test_posts = [
    "I love programming and helping others learn!",
    "This is spam content with hate speech",
    "프로그래밍을 사랑하고 다른 사람들을 도와주는 것을 좋아해요!",
    "이것은 스팸 콘텐츠이고 혐오 발언이 포함되어 있습니다"
]
```

---

## Solutions / 해답

### Exercise 1 Solution / 연습문제 1 해답

```python
shopping_list = ['milk', 'bread', 'eggs', 'butter', 'cheese']
items_to_check = ['milk', 'yogurt', 'bread', 'meat']

print("Shopping List Check / 쇼핑 목록 확인:")
print("-" * 40)

for item in items_to_check:
    if item in shopping_list:
        print(f"{item}: ✓ Found in shopping list / 쇼핑 목록에 있음")
    else:
        print(f"{item}: ✗ Not in shopping list / 쇼핑 목록에 없음")
```

### Exercise 2 Solution / 연습문제 2 해답

```python
existing_users = ['admin', 'user123', 'guest', 'test_user', 'developer']
forbidden_names = ['root', 'administrator', 'system', 'null', 'undefined']

def validate_username(username):
    issues = []
    
    # Check if username already exists / 사용자명이 이미 존재하는지 확인
    if username.lower() in [user.lower() for user in existing_users]:
        issues.append("Username already exists / 사용자명이 이미 존재함")
    
    # Check forbidden names / 금지된 이름 확인
    if username.lower() in [name.lower() for name in forbidden_names]:
        issues.append("Username is forbidden / 금지된 사용자명")
    
    # Check length / 길이 확인
    if len(username) < 3 or len(username) > 20:
        issues.append("Username must be 3-20 characters / 사용자명은 3-20자여야 함")
    
    # Check for spaces / 공백 확인
    if ' ' in username:
        issues.append("Username cannot contain spaces / 사용자명에 공백 불가")
    
    if issues:
        return f"❌ Invalid: {' | '.join(issues)}"
    else:
        return "✅ Username is valid! / 유효한 사용자명!"

# Test cases / 테스트 케이스
test_usernames = ['newuser', 'admin', 'root', 'a', 'valid_username_123', 'user with spaces']

for username in test_usernames:
    print(f"'{username}': {validate_username(username)}")
```

### Exercise 3 Solution / 연습문제 3 해답

```python
import random

def word_guessing_game():
    english_words = ['python', 'programming', 'computer', 'algorithm', 'database']
    korean_words = ['프로그래밍', '컴퓨터', '알고리즘', '데이터베이스', '소프트웨어']
    
    # Choose language / 언어 선택
    language = input("Choose language (en/ko): ").lower()
    if language == 'ko':
        secret_word = random.choice(korean_words)
        print("한국어 단어 맞추기 게임!")
    else:
        secret_word = random.choice(english_words)
        print("English Word Guessing Game!")
    
    guessed_letters = []
    max_attempts = 10
    attempts = 0
    
    print(f"Word length / 단어 길이: {len(secret_word)}")
    
    while attempts < max_attempts:
        print(f"\nAttempts left / 남은 기회: {max_attempts - attempts}")
        print(f"Guessed letters / 추측한 글자: {', '.join(guessed_letters) if guessed_letters else 'None / 없음'}")
        
        guess = input("Guess a letter / 글자를 추측하세요: ").lower()
        
        if guess in guessed_letters:
            print("Already guessed! / 이미 추측했습니다!")
            continue
            
        guessed_letters.append(guess)
        attempts += 1
        
        if guess in secret_word.lower():
            print(f"✓ Good guess! '{guess}' is in the word / 좋은 추측! '{guess}'가 단어에 있습니다")
            # Check if all letters are guessed / 모든 글자가 추측되었는지 확인
            if all(letter.lower() in guessed_letters for letter in secret_word if letter.isalpha()):
                print(f"🎉 Congratulations! The word was: {secret_word}")
                print(f"🎉 축하합니다! 단어는 '{secret_word}'였습니다!")
                break
        else:
            print(f"✗ Sorry, '{guess}' is not in the word / 죄송합니다, '{guess}'는 단어에 없습니다")
    
    else:
        print(f"💀 Game Over! The word was: {secret_word}")
        print(f"💀 게임 오버! 단어는 '{secret_word}'였습니다!")

# Play the game / 게임 시작
word_guessing_game()
```

These exercises help reinforce the concepts of membership operators while providing practical, real-world applications. Practice them to become more comfortable with using `in` and `not in` in your Python programs!

이 연습문제들은 멤버십 연산자의 개념을 강화하면서 실용적이고 실제적인 응용을 제공합니다. Python 프로그램에서 `in`과 `not in`을 사용하는 데 더 편안해지도록 연습해보세요!