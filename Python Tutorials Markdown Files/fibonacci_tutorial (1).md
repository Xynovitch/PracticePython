# Fibonacci Sequence Tutorial / 피보나치 수열 튜토리얼

## What is the Fibonacci Sequence? / 피보나치 수열이란?

### English
The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding numbers. The sequence typically starts with 0 and 1:

**Sequence:** 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...

**Pattern:**
- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2) for n ≥ 2

### Korean (한국어)
피보나치 수열은 각 숫자가 앞의 두 숫자의 합으로 이루어진 수열입니다. 일반적으로 0과 1로 시작합니다:

**수열:** 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...

**패턴:**
- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2) (n ≥ 2일 때)

---

## Why Use Fibonacci for Learning Loops? / 반복문 학습에 피보나치를 사용하는 이유

### English
1. **Clear Pattern**: Students can easily see how each iteration builds on previous values
2. **Variable Management**: Requires tracking multiple variables and updating them systematically
3. **Index Control**: Perfect for practicing loop counters and conditions
4. **Real-world Application**: Found in nature, art, and computer algorithms
5. **Progressive Difficulty**: Can be implemented in multiple ways (iterative, recursive)

### Korean (한국어)
1. **명확한 패턴**: 각 반복이 이전 값들을 어떻게 활용하는지 쉽게 볼 수 있습니다
2. **변수 관리**: 여러 변수를 추적하고 체계적으로 업데이트하는 연습
3. **인덱스 제어**: 루프 카운터와 조건문 연습에 완벽함
4. **실제 응용**: 자연, 예술, 컴퓨터 알고리즘에서 발견됩니다
5. **점진적 난이도**: 여러 방법으로 구현 가능 (반복적, 재귀적)

---

## Algorithm Approaches / 알고리즘 접근법

### Method 1: Basic Iterative Approach / 기본 반복적 접근법

#### Pseudocode / 의사코드
```
ALGORITHM: Fibonacci_Sequence
INPUT: n (number of terms to generate)
OUTPUT: First n terms of Fibonacci sequence

BEGIN
    IF n <= 0 THEN
        PRINT "Invalid input"
        RETURN
    END IF
    
    SET first = 0
    SET second = 1
    
    IF n >= 1 THEN
        PRINT first
    END IF
    
    IF n >= 2 THEN
        PRINT second
    END IF
    
    FOR i = 3 TO n DO
        SET next = first + second
        PRINT next
        SET first = second
        SET second = next
    END FOR
END
```

#### Step-by-step Explanation / 단계별 설명

**English:**
1. Initialize the first two numbers (0, 1)
2. Handle edge cases (n ≤ 0, n = 1, n = 2)
3. Use a loop to calculate and print subsequent numbers
4. In each iteration: calculate next = first + second
5. Update variables: first becomes second, second becomes next

**Korean:**
1. 처음 두 숫자 초기화 (0, 1)
2. 예외 상황 처리 (n ≤ 0, n = 1, n = 2)
3. 반복문을 사용하여 다음 숫자들을 계산하고 출력
4. 각 반복에서: next = first + second 계산
5. 변수 업데이트: first는 second가 되고, second는 next가 됨

### Method 2: Store in List/Array / 리스트/배열에 저장

#### Pseudocode / 의사코드
```
ALGORITHM: Fibonacci_List
INPUT: n (number of terms)
OUTPUT: List containing first n Fibonacci numbers

BEGIN
    IF n <= 0 THEN
        RETURN empty_list
    END IF
    
    CREATE list fib_sequence
    
    IF n >= 1 THEN
        ADD 0 to fib_sequence
    END IF
    
    IF n >= 2 THEN
        ADD 1 to fib_sequence
    END IF
    
    FOR i = 2 TO n-1 DO
        SET next = fib_sequence[i-1] + fib_sequence[i-2]
        ADD next to fib_sequence
    END FOR
    
    RETURN fib_sequence
END
```

### Method 3: Single Fibonacci Number / 단일 피보나치 수

#### Pseudocode / 의사코드
```
ALGORITHM: Nth_Fibonacci
INPUT: n (position in sequence, 0-indexed)
OUTPUT: The nth Fibonacci number

BEGIN
    IF n < 0 THEN
        RETURN "Invalid input"
    END IF
    
    IF n = 0 THEN
        RETURN 0
    ELSE IF n = 1 THEN
        RETURN 1
    END IF
    
    SET a = 0
    SET b = 1
    
    FOR i = 2 TO n DO
        SET temp = a + b
        SET a = b
        SET b = temp
    END FOR
    
    RETURN b
END
```

---

## Python Implementation Examples / Python 구현 예제

### Example 1: Print First N Numbers / 첫 N개 숫자 출력

```python
def fibonacci_sequence(n):
    """
    Print the first n numbers in the Fibonacci sequence
    피보나치 수열의 첫 n개 숫자를 출력하는 함수
    """
    if n <= 0:
        print("Please enter a positive integer / 양의 정수를 입력하세요")
        return
    
    # Initialize first two numbers / 첫 두 숫자 초기화
    first, second = 0, 1
    
    if n >= 1:
        print(f"F(0) = {first}")
    
    if n >= 2:
        print(f"F(1) = {second}")
    
    # Calculate and print remaining numbers / 나머지 숫자들 계산 및 출력
    for i in range(2, n):
        next_num = first + second
        print(f"F({i}) = {next_num}")
        
        # Update for next iteration / 다음 반복을 위한 업데이트
        first, second = second, next_num

# Test the function / 함수 테스트
fibonacci_sequence(10)
```

### Example 2: Return as List / 리스트로 반환

```python
def fibonacci_list(n):
    """
    Return a list containing the first n Fibonacci numbers
    첫 n개의 피보나치 수를 포함하는 리스트를 반환하는 함수
    """
    if n <= 0:
        return []
    
    fib_sequence = []
    
    if n >= 1:
        fib_sequence.append(0)
    
    if n >= 2:
        fib_sequence.append(1)
    
    # Generate remaining numbers / 나머지 숫자들 생성
    for i in range(2, n):
        next_num = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_num)
    
    return fib_sequence

# Test the function / 함수 테스트
numbers = fibonacci_list(15)
print("Fibonacci sequence:", numbers)
print("피보나치 수열:", numbers)
```

### Example 3: Get Nth Fibonacci Number / N번째 피보나치 수 구하기

```python
def nth_fibonacci(n):
    """
    Return the nth Fibonacci number (0-indexed)
    n번째 피보나치 수를 반환하는 함수 (0부터 시작)
    """
    if n < 0:
        return "Invalid input / 잘못된 입력"
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    # Use iteration to calculate / 반복문을 사용하여 계산
    a, b = 0, 1
    
    for i in range(2, n + 1):
        a, b = b, a + b
    
    return b

# Test the function / 함수 테스트
for i in range(10):
    print(f"F({i}) = {nth_fibonacci(i)}")
```

---

## Practice Exercises / 연습 문제

### Beginner Level / 초급
1. **English**: Write a function that prints the first 20 Fibonacci numbers with their positions (F(0) = 0, F(1) = 1, etc.)
   **Korean**: 첫 20개의 피보나치 수를 위치와 함께 출력하는 함수를 작성하세요 (F(0) = 0, F(1) = 1, 등등)

2. **English**: Create a program that asks the user how many Fibonacci numbers they want to see and displays them
   **Korean**: 사용자에게 몇 개의 피보나치 수를 보고 싶은지 묻고 출력하는 프로그램을 만드세요

### Intermediate Level / 중급
3. **English**: Write a function that finds the first Fibonacci number greater than a given value
   **Korean**: 주어진 값보다 큰 첫 번째 피보나치 수를 찾는 함수를 작성하세요

4. **English**: Create a function that checks if a given number is a Fibonacci number
   **Korean**: 주어진 수가 피보나치 수인지 확인하는 함수를 만드세요

### Advanced Level / 고급
5. **English**: Implement both iterative and recursive solutions, then compare their performance
   **Korean**: 반복적 방법과 재귀적 방법을 모두 구현하고 성능을 비교하세요

6. **English**: Create a visualization that shows how the ratio of consecutive Fibonacci numbers approaches the Golden Ratio (≈1.618)
   **Korean**: 연속된 피보나치 수의 비율이 황금비(≈1.618)에 어떻게 근접하는지 보여주는 시각화를 만드세요

---

## Common Mistakes to Avoid / 피해야 할 일반적인 실수

### English
1. **Off-by-one errors**: Make sure your loop range matches the number of terms you want
2. **Variable update order**: Be careful when updating multiple variables in the same iteration
3. **Edge case handling**: Always consider what happens with n = 0, 1, 2, or negative numbers
4. **Integer overflow**: For large n values, numbers can become very large

### Korean
1. **인덱스 오류**: 루프 범위가 원하는 항의 수와 일치하는지 확인하세요
2. **변수 업데이트 순서**: 같은 반복에서 여러 변수를 업데이트할 때 주의하세요
3. **예외 상황 처리**: n = 0, 1, 2 또는 음수인 경우를 항상 고려하세요
4. **정수 오버플로우**: n이 큰 값일 때 숫자가 매우 커질 수 있습니다

---

## Extension Activities / 확장 활동

### English
1. Research where Fibonacci numbers appear in nature (flower petals, shell spirals, etc.)
2. Explore the mathematical properties (Golden Ratio connection)
3. Implement the sequence using different data structures
4. Create artistic visualizations of the sequence
5. Study the time and space complexity of different implementations

### Korean
1. 피보나치 수가 자연에서 나타나는 곳 연구하기 (꽃잎, 껍질 나선 등)
2. 수학적 성질 탐구하기 (황금비와의 연결)
3. 다른 데이터 구조를 사용하여 수열 구현하기
4. 수열의 예술적 시각화 만들기
5. 다른 구현 방법들의 시간 및 공간 복잡도 연구하기

---

## Summary / 요약

### English
The Fibonacci sequence provides an excellent foundation for understanding iterative programming concepts. Through this exercise, students learn variable management, loop control, and algorithmic thinking while working with a mathematically interesting and naturally occurring pattern.

### Korean
피보나치 수열은 반복 프로그래밍 개념을 이해하기 위한 훌륭한 기초를 제공합니다. 이 연습을 통해 학생들은 수학적으로 흥미롭고 자연에서 나타나는 패턴을 다루면서 변수 관리, 루프 제어, 알고리즘적 사고를 배울 수 있습니다.