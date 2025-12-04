# 소수 찾기 방법 / Prime Number Finding Methods

## 개요 / Overview

**한국어:** 이 문서는 소수를 찾는 두 가지 기본적인 방법을 소개합니다: 시행착오법(Trial Division)과 에라토스테네스의 체(Sieve of Eratosthenes). 각 방법에 대해 개념, 알고리즘, 그리고 Python 구현을 제공합니다.

**English:** This document introduces two fundamental methods for finding prime numbers: Trial Division and the Sieve of Eratosthenes. We provide concepts, algorithms, and Python implementations for each method.

---

## 방법 1: 시행착오법 / Method 1: Trial Division

### 개념 설명 / Concept Explanation

**한국어:**
시행착오법은 가장 직관적인 소수 판별 방법입니다. 어떤 수 n이 소수인지 확인하려면, 2부터 √n까지의 모든 수로 n을 나누어 봅니다. 만약 나누어떨어지는 수가 하나라도 있다면 n은 합성수(소수가 아님)이고, 나누어떨어지는 수가 없다면 n은 소수입니다.

왜 √n까지만 확인하면 될까요? 만약 n이 합성수라면, n = a × b로 표현할 수 있습니다. 이때 a와 b 중 적어도 하나는 √n 이하여야 합니다. 따라서 √n까지만 확인해도 충분합니다.

**English:**
Trial Division is the most intuitive method for testing primality. To check if a number n is prime, we divide n by every number from 2 to √n. If any number divides n evenly, then n is composite (not prime). If no number divides n evenly, then n is prime.

Why do we only need to check up to √n? If n is composite, it can be written as n = a × b. At least one of a or b must be ≤ √n. Therefore, checking up to √n is sufficient.

### 알고리즘 단계 / Algorithm Steps

**한국어:**
1. 입력받은 수 n이 2보다 작으면 소수가 아님
2. 2부터 √n까지 반복:
   - 현재 수로 n을 나누어 나머지가 0인지 확인
   - 나머지가 0이면 소수가 아님 (약수를 찾음)
3. 모든 수를 확인했는데 약수를 찾지 못했다면 소수임

**English:**
1. If the input number n is less than 2, it's not prime
2. Loop from 2 to √n:
   - Check if n is divisible by the current number
   - If divisible, n is not prime (found a divisor)
3. If no divisor is found after checking all numbers, n is prime

### Python 구현 / Python Implementation

```python
import math

# 29가 소수인지 확인 / Check if 29 is prime
n = 29
is_prime = True

print(f"Checking if {n} is prime...")
print(f"{n}가 소수인지 확인 중...")

if n < 2:
    is_prime = False
    print("Numbers less than 2 are not prime")
    print("2보다 작은 수는 소수가 아닙니다")
else:
    # 2부터 sqrt(n)까지 확인 / Check from 2 to sqrt(n)
    limit = int(math.sqrt(n)) + 1
    print(f"Checking divisors from 2 to {limit-1}")
    print(f"2부터 {limit-1}까지의 약수를 확인합니다")
    
    for i in range(2, limit):
        print(f"  Testing {i}: {n} ÷ {i} = {n/i} (remainder: {n%i})")
        print(f"  {i} 확인: {n} ÷ {i} = {n/i} (나머지: {n%i})")
        
        if n % i == 0:
            is_prime = False
            print(f"  Found divisor! {n} = {i} × {n//i}")
            print(f"  약수 발견! {n} = {i} × {n//i}")
            break

if is_prime:
    print(f"\nResult: {n} is prime")
    print(f"결과: {n}는 소수입니다")
else:
    print(f"\nResult: {n} is not prime")
    print(f"결과: {n}는 소수가 아닙니다")
```

---

## 방법 2: 에라토스테네스의 체 / Method 2: Sieve of Eratosthenes

### 개념 설명 / Concept Explanation

**한국어:**
에라토스테네스의 체는 특정 범위 내의 모든 소수를 효율적으로 찾는 방법입니다. 이 알고리즘은 고대 그리스 수학자 에라토스테네스가 개발했습니다.

기본 아이디어는 다음과 같습니다: 2부터 시작하여, 각 소수의 배수들을 모두 지워나갑니다. 예를 들어, 2의 배수(4, 6, 8, 10, ...)를 모두 지우고, 다음으로 3의 배수(9, 15, 21, ...)를 지웁니다. 이 과정을 반복하면 지워지지 않은 수들이 바로 소수입니다.

**English:**
The Sieve of Eratosthenes is an efficient method for finding all prime numbers within a given range. This algorithm was developed by the ancient Greek mathematician Eratosthenes.

The basic idea is: starting from 2, we eliminate all multiples of each prime number. For example, we cross out all multiples of 2 (4, 6, 8, 10, ...), then all multiples of 3 (9, 15, 21, ...), and so on. The numbers that remain unmarked are prime.

### 알고리즘 단계 / Algorithm Steps

**한국어:**
1. 2부터 n까지의 모든 수를 "소수 후보" 목록에 표시
2. 0과 1은 소수가 아니므로 제외
3. 2부터 √n까지 반복:
   - 현재 수가 아직 지워지지 않았다면 (소수라면):
   - 그 수의 제곱부터 시작하여 모든 배수를 지움
4. 지워지지 않고 남은 수들이 모든 소수

**English:**
1. Mark all numbers from 2 to n as "prime candidates"
2. Exclude 0 and 1 as they are not prime
3. Loop from 2 to √n:
   - If the current number hasn't been crossed out (is prime):
   - Cross out all its multiples starting from its square
4. The remaining unmarked numbers are all the primes

### Python 구현 / Python Implementation

```python
# 30까지의 모든 소수 찾기 / Find all primes up to 30
limit = 30

print(f"Finding all prime numbers up to {limit}")
print(f"{limit}까지의 모든 소수를 찾습니다")

# True는 "소수일 가능성 있음"을 의미 / True means "possibly prime"
is_prime = []
for i in range(limit + 1):
    is_prime.append(True)

print(f"\nStep 1: Created list of {len(is_prime)} candidates")
print(f"1단계: {len(is_prime)}개의 후보 목록 생성")

# 0과 1은 소수가 아님 / 0 and 1 are not prime
is_prime[0] = False
is_prime[1] = False
print("Step 2: Marked 0 and 1 as not prime")
print("2단계: 0과 1을 소수가 아님으로 표시")

# 체질 시작 / Start sieving
print(f"\nStep 3: Sieving process")
print(f"3단계: 체질 과정")

for i in range(2, int(limit**0.5) + 1):
    if is_prime[i]:  # i가 아직 소수로 표시되어 있다면
        print(f"  {i} is prime, crossing out its multiples:")
        print(f"  {i}는 소수입니다. 이 수의 배수들을 지웁니다:")
        
        # i의 제곱부터 시작하여 배수들을 지움
        # Start from i² and mark multiples as not prime
        multiples_crossed = []
        for j in range(i * i, limit + 1, i):
            if is_prime[j]:  # 아직 지워지지 않은 수만 표시
                multiples_crossed.append(j)
            is_prime[j] = False
        
        if multiples_crossed:
            print(f"    Crossed out: {multiples_crossed}")
            print(f"    지워진 수: {multiples_crossed}")
        else:
            print(f"    No new multiples to cross out")
            print(f"    지울 새로운 배수가 없습니다")

# 결과 출력 / Print results
primes = []
for i in range(2, limit + 1):
    if is_prime[i]:
        primes.append(i)

print(f"\nFinal Result:")
print(f"최종 결과:")
print(f"Prime numbers up to {limit}: {primes}")
print(f"{limit}까지의 소수: {primes}")
print(f"Total count: {len(primes)}")
print(f"총 개수: {len(primes)}")
```

---

## 비교 / Comparison

| 특성 / Feature | 시행착오법 / Trial Division | 에라토스테네스의 체 / Sieve of Eratosthenes |
|---|---|---|
| **목적 / Purpose** | 하나의 수가 소수인지 확인 / Check if one number is prime | 범위 내 모든 소수 찾기 / Find all primes in a range |
| **시간복잡도 / Time Complexity** | O(√n) | O(n log log n) |
| **공간복잡도 / Space Complexity** | O(1) | O(n) |
| **장점 / Advantages** | 간단하고 이해하기 쉬움 / Simple and easy to understand | 범위 내 모든 소수를 효율적으로 찾음 / Efficiently finds all primes in range |
| **단점 / Disadvantages** | 큰 수에 대해 느림 / Slow for large numbers | 메모리를 많이 사용 / Uses more memory |

## 언제 사용할까? / When to Use?

**한국어:**
- **시행착오법**: 특정 수 하나가 소수인지만 확인하고 싶을 때
- **에라토스테네스의 체**: 특정 범위의 모든 소수를 찾고 싶을 때

**English:**
- **Trial Division**: When you want to check if a specific single number is prime
- **Sieve of Eratosthenes**: When you want to find all primes within a specific range

---

## 연습 문제 / Practice Problems

**한국어:**
1. 97이 소수인지 시행착오법으로 확인해보세요
2. 50까지의 모든 소수를 에라토스테네스의 체로 찾아보세요
3. 두 방법의 실행 시간을 비교해보세요

**English:**
1. Use trial division to check if 97 is prime
2. Use the Sieve of Eratosthenes to find all primes up to 50
3. Compare the execution time of both methods