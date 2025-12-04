# Intermediate Level - Python Loop Statement Quizzes
# 중급 단계 - Python 반복문 퀴즈

---

## Quiz 6: Factorial (팩토리얼)

**English:**
Write a program that calculates the factorial of a number. For example, factorial of 5 (5!) = 5 × 4 × 3 × 2 × 1 = 120.

**Korean:**
어떤 숫자의 팩토리얼을 계산하는 프로그램을 작성하세요. 예를 들어, 5의 팩토리얼 (5!) = 5 × 4 × 3 × 2 × 1 = 120입니다.

**Solution (해답):**
```python
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i
print(factorial)
```

**Explanation (설명):**
- **English:** We initialize `factorial` to 1, then multiply it by each number from 1 to n. This accumulates the product.
- **Korean:** `factorial`을 1로 초기화한 후, 1부터 n까지의 각 숫자를 곱합니다. 이렇게 곱셈을 누적합니다.

---

## Quiz 7: Count Digits (자릿수 세기)

**English:**
Write a program that counts how many digits are in a number. For example, 12345 has 5 digits.

**Korean:**
숫자의 자릿수를 세는 프로그램을 작성하세요. 예를 들어, 12345는 5자리입니다.

**Solution (해답):**
```python
n = 12345
count = 0
while n > 0:
    n = n // 10
    count = count + 1
print(count)
```

**Explanation (설명):**
- **English:** We use integer division `//` to remove the last digit in each iteration. We count how many times we can do this until n becomes 0.
- **Korean:** 정수 나눗셈 `//`을 사용하여 각 반복에서 마지막 자릿수를 제거합니다. n이 0이 될 때까지 몇 번 할 수 있는지 셉니다.

---

## Quiz 8: Sum of Digits (자릿수의 합)

**English:**
Write a program that calculates the sum of all digits in a number. For example, for 123, the sum is 1 + 2 + 3 = 6.

**Korean:**
숫자의 모든 자릿수의 합을 계산하는 프로그램을 작성하세요. 예를 들어, 123의 경우 합은 1 + 2 + 3 = 6입니다.

**Solution (해답):**
```python
n = 123
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10
print(total)
```

**Explanation (설명):**
- **English:** We use `n % 10` to get the last digit, add it to total, then use `n // 10` to remove that digit. This continues until all digits are processed.
- **Korean:** `n % 10`을 사용하여 마지막 자릿수를 가져오고, total에 더한 후, `n // 10`을 사용하여 그 자릿수를 제거합니다. 모든 자릿수가 처리될 때까지 계속됩니다.

---

## Quiz 9: Reverse a Number (숫자 뒤집기)

**English:**
Write a program that reverses a number. For example, 12345 becomes 54321.

**Korean:**
숫자를 뒤집는 프로그램을 작성하세요. 예를 들어, 12345는 54321이 됩니다.

**Solution (해답):**
```python
n = 12345
reversed_num = 0
while n > 0:
    digit = n % 10
    reversed_num = reversed_num * 10 + digit
    n = n // 10
print(reversed_num)
```

**Explanation (설명):**
- **English:** We extract the last digit using `% 10`, then add it to `reversed_num` after multiplying `reversed_num` by 10 to shift digits left. This builds the reversed number.
- **Korean:** `% 10`을 사용하여 마지막 자릿수를 추출한 후, `reversed_num`에 10을 곱하여 자릿수를 왼쪽으로 이동시킨 다음 추가합니다. 이렇게 뒤집힌 숫자를 만듭니다.

---

## Quiz 10: Find Maximum (최댓값 찾기)

**English:**
Write a program that finds the maximum value among numbers entered by the user. The user enters -1 to stop entering numbers.

**Korean:**
사용자가 입력한 숫자들 중 최댓값을 찾는 프로그램을 작성하세요. 사용자는 -1을 입력하여 숫자 입력을 중단합니다.

**Solution (해답):**
```python
max_num = None
while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    if max_num is None or num > max_num:
        max_num = num
print(f"Maximum: {max_num}")
```

**Explanation (설명):**
- **English:** We use an infinite loop with `while True` and `break` to exit when -1 is entered. We track the maximum value by comparing each input with the current maximum.
- **Korean:** `while True`로 무한 루프를 사용하고 -1이 입력되면 `break`로 종료합니다. 각 입력을 현재 최댓값과 비교하여 최댓값을 추적합니다.

---

## Practice Tips (연습 팁)

**English:**
- These problems require understanding of accumulator patterns
- Pay attention to when to use `for` vs `while` loops
- Practice tracing through each loop iteration step-by-step
- Try to solve variations: sum of even digits, count specific digits, etc.
- Master the digit extraction technique (`n % 10` and `n // 10`)

**Korean:**
- 이 문제들은 누산기 패턴의 이해가 필요합니다
- `for`와 `while` 반복문을 언제 사용할지 주의 깊게 관찰하세요
- 각 반복 단계를 단계별로 추적하는 연습을 하세요
- 변형 문제를 풀어보세요: 짝수 자릿수의 합, 특정 자릿수 세기 등
- 자릿수 추출 기술(`n % 10`과 `n // 10`)을 마스터하세요