# Advanced Level - Python Loop Statement Quizzes
# 고급 단계 - Python 반복문 퀴즈

---

## Quiz 11: Print Pattern - Square (패턴 출력 - 정사각형)

**English:**
Write a program that prints a 5×5 square pattern using asterisks (*).

**Expected Output:**
```
*****
*****
*****
*****
*****
```

**Korean:**
별표(*)를 사용하여 5×5 정사각형 패턴을 출력하는 프로그램을 작성하세요.

**Solution (해답):**
```python
for i in range(5):
    for j in range(5):
        print("*", end="")
    print()
```

**Explanation (설명):**
- **English:** The outer loop runs 5 times for rows. The inner loop runs 5 times for columns, printing asterisks. `end=""` prevents newline after each asterisk. `print()` after the inner loop creates a new line.
- **Korean:** 외부 반복문이 행을 위해 5번 실행됩니다. 내부 반복문이 열을 위해 5번 실행되어 별표를 출력합니다. `end=""`는 각 별표 후 줄바꿈을 방지합니다. 내부 반복문 후 `print()`가 새 줄을 만듭니다.

---

## Quiz 12: Print Pattern - Right Triangle (패턴 출력 - 직각 삼각형)

**English:**
Write a program that prints a right triangle pattern with 5 rows.

**Expected Output:**
```
*
**
***
****
*****
```

**Korean:**
5행으로 이루어진 직각 삼각형 패턴을 출력하는 프로그램을 작성하세요.

**Solution (해답):**
```python
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()
```

**Explanation (설명):**
- **English:** The outer loop variable `i` goes from 1 to 5, representing the row number. The inner loop runs `i` times, printing that many asterisks in each row.
- **Korean:** 외부 반복문 변수 `i`가 1부터 5까지 가며 행 번호를 나타냅니다. 내부 반복문이 `i`번 실행되어 각 행에 그만큼의 별표를 출력합니다.

---

## Quiz 13: Check if Number is Prime (소수 판별)

**English:**
Write a program that checks if a given number is prime. A prime number is only divisible by 1 and itself.

**Korean:**
주어진 숫자가 소수인지 판별하는 프로그램을 작성하세요. 소수는 1과 자기 자신으로만 나누어떨어지는 수입니다.

**Solution (해답):**
```python
n = 29
is_prime = True

if n < 2:
    is_prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime")
```

**Explanation (설명):**
- **English:** We check if n is divisible by any number from 2 to n-1. If we find a divisor, it's not prime. We use `break` to exit early when a divisor is found.
- **Korean:** 2부터 n-1까지의 어떤 숫자로 n이 나누어떨어지는지 확인합니다. 약수를 찾으면 소수가 아닙니다. 약수를 찾으면 `break`를 사용하여 일찍 종료합니다.

---

## Quiz 14: Fibonacci Sequence (피보나치 수열)

**English:**
Write a program that prints the first 10 numbers of the Fibonacci sequence. In Fibonacci, each number is the sum of the two preceding ones: 0, 1, 1, 2, 3, 5, 8, 13...

**Korean:**
피보나치 수열의 첫 10개 숫자를 출력하는 프로그램을 작성하세요. 피보나치 수열에서 각 숫자는 앞의 두 숫자의 합입니다: 0, 1, 1, 2, 3, 5, 8, 13...

**Solution (해답):**
```python
a = 0
b = 1
count = 0

while count < 10:
    print(a)
    temp = a
    a = b
    b = temp + b
    count = count + 1
```

**Explanation (설명):**
- **English:** We use two variables `a` and `b` to track consecutive Fibonacci numbers. In each iteration, we print `a`, then update the values: `a` becomes `b`, and `b` becomes the sum of the old `a` and `b`.
- **Korean:** 두 변수 `a`와 `b`를 사용하여 연속된 피보나치 숫자를 추적합니다. 각 반복에서 `a`를 출력한 후 값을 업데이트합니다: `a`는 `b`가 되고, `b`는 이전 `a`와 `b`의 합이 됩니다.

---

## Quiz 15: Greatest Common Divisor (GCD) (최대공약수)

**English:**
Write a program that finds the greatest common divisor (GCD) of two numbers using the Euclidean algorithm.

**Korean:**
유클리드 알고리즘을 사용하여 두 숫자의 최대공약수(GCD)를 찾는 프로그램을 작성하세요.

**Solution (해답):**
```python
a = 48
b = 18

while b != 0:
    temp = b
    b = a % b
    a = temp

print(f"GCD: {a}")
```

**Explanation (설명):**
- **English:** The Euclidean algorithm repeatedly replaces the larger number with the remainder of dividing the larger by the smaller, until the remainder is 0. The last non-zero remainder is the GCD.
- **Korean:** 유클리드 알고리즘은 나머지가 0이 될 때까지 큰 수를 큰 수를 작은 수로 나눈 나머지로 반복적으로 교체합니다. 마지막 0이 아닌 나머지가 최대공약수입니다.

---

## Additional Challenge Problems (추가 도전 문제)

### Challenge 1: Print Pyramid Pattern (피라미드 패턴)
**English:** Create a centered pyramid with 5 rows.
```
    *
   ***
  *****
 *******
*********
```

**Korean:** 5행의 중앙 정렬된 피라미드를 만드세요.

---

### Challenge 2: Find All Prime Numbers in a Range (범위 내 모든 소수 찾기)
**English:** Print all prime numbers between 1 and 50.

**Korean:** 1부터 50까지의 모든 소수를 출력하세요.

---

### Challenge 3: Perfect Number (완전수)
**English:** A perfect number equals the sum of its proper divisors (excluding itself). For example, 6 = 1 + 2 + 3. Find if a number is perfect.

**Korean:** 완전수는 자신을 제외한 약수의 합과 같습니다. 예를 들어, 6 = 1 + 2 + 3. 숫자가 완전수인지 확인하세요.

---

## Practice Tips (연습 팁)

**English:**
- Nested loops are key to solving pattern problems
- Draw the pattern on paper and identify the relationship between row and column numbers
- For algorithmic problems (prime, Fibonacci, GCD), understand the mathematical logic first
- Try optimizing your solutions (e.g., check prime only up to √n)
- Combine concepts from multiple problems to create new challenges
- Practice debugging by adding print statements inside loops to see intermediate values

**Korean:**
- 중첩 반복문은 패턴 문제 해결의 핵심입니다
- 종이에 패턴을 그리고 행과 열 번호 사이의 관계를 파악하세요
- 알고리즘 문제(소수, 피보나치, 최대공약수)의 경우 먼저 수학적 논리를 이해하세요
- 솔루션을 최적화해보세요 (예: 소수는 √n까지만 확인)
- 여러 문제의 개념을 결합하여 새로운 도전 과제를 만드세요
- 반복문 내부에 print 문을 추가하여 중간 값을 확인하면서 디버깅 연습을 하세요