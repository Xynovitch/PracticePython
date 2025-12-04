# Basic Level - Python Loop Statement Quizzes
# 기초 단계 - Python 반복문 퀴즈

---

## Quiz 1: Print Numbers 1 to 10 (1부터 10까지 출력)

**English:**
Write a program that prints numbers from 1 to 10, each on a new line.

**Expected Output:**
```
1
2
3
...
10
```

**Korean:**
1부터 10까지의 숫자를 각각 새 줄에 출력하는 프로그램을 작성하세요.

**Solution (해답):**
```python
for i in range(1, 11):
    print(i)
```

**Explanation (설명):**
- **English:** The `range(1, 11)` generates numbers from 1 to 10 (11 is excluded). The `for` loop iterates through each number and prints it.
- **Korean:** `range(1, 11)`은 1부터 10까지의 숫자를 생성합니다 (11은 포함되지 않음). `for` 반복문이 각 숫자를 순회하며 출력합니다.

---

## Quiz 2: Sum of Numbers (숫자의 합)

**English:**
Write a program that calculates the sum of numbers from 1 to 100.

**Korean:**
1부터 100까지의 숫자의 합을 계산하는 프로그램을 작성하세요.

**Solution (해답):**
```python
total = 0
for i in range(1, 101):
    total = total + i
print(total)
```

**Explanation (설명):**
- **English:** We initialize `total` to 0, then add each number from 1 to 100 to it. The variable `total` accumulates the sum.
- **Korean:** `total`을 0으로 초기화한 후, 1부터 100까지의 각 숫자를 더합니다. 변수 `total`이 합계를 누적합니다.

---

## Quiz 3: Print Even Numbers (짝수 출력)

**English:**
Write a program that prints all even numbers from 1 to 20.

**Expected Output:**
```
2
4
6
...
20
```

**Korean:**
1부터 20까지의 모든 짝수를 출력하는 프로그램을 작성하세요.

**Solution (해답):**
```python
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
```

**Alternative Solution (대안 해답):**
```python
for i in range(2, 21, 2):
    print(i)
```

**Explanation (설명):**
- **English:** Method 1 uses the modulo operator `%` to check if a number is divisible by 2. Method 2 uses `range(2, 21, 2)` with a step of 2 to generate only even numbers.
- **Korean:** 방법 1은 나머지 연산자 `%`를 사용하여 숫자가 2로 나누어떨어지는지 확인합니다. 방법 2는 `range(2, 21, 2)`를 사용하여 2씩 증가시켜 짝수만 생성합니다.

---

## Quiz 4: Multiplication Table (구구단)

**English:**
Write a program that prints the multiplication table for 5 (from 5×1 to 5×9).

**Expected Output:**
```
5 x 1 = 5
5 x 2 = 10
...
5 x 9 = 45
```

**Korean:**
5단 구구단을 출력하는 프로그램을 작성하세요 (5×1부터 5×9까지).

**Solution (해답):**
```python
for i in range(1, 10):
    print(f"5 x {i} = {5 * i}")
```

**Explanation (설명):**
- **English:** The loop iterates from 1 to 9, multiplying 5 by each number and displaying the result using f-string formatting.
- **Korean:** 반복문이 1부터 9까지 순회하며, 5에 각 숫자를 곱하고 f-문자열 형식을 사용하여 결과를 표시합니다.

---

## Quiz 5: Countdown (카운트다운)

**English:**
Write a program that counts down from 10 to 1, then prints "Blast off!".

**Expected Output:**
```
10
9
8
...
1
Blast off!
```

**Korean:**
10부터 1까지 카운트다운한 후 "발사!"를 출력하는 프로그램을 작성하세요.

**Solution (해답):**
```python
for i in range(10, 0, -1):
    print(i)
print("Blast off!")
```

**Explanation (설명):**
- **English:** `range(10, 0, -1)` generates numbers from 10 down to 1 (using -1 as the step). After the loop, we print the final message.
- **Korean:** `range(10, 0, -1)`은 10부터 1까지의 숫자를 생성합니다 (-1을 단계로 사용). 반복문 후에 마지막 메시지를 출력합니다.

---

## Practice Tips (연습 팁)

**English:**
- Master these basic loops before moving to intermediate level
- Try changing the range values to see how the output changes
- Practice writing loops without looking at the solutions
- Make sure you understand the difference between `for` and `while` loops

**Korean:**
- 중급 단계로 넘어가기 전에 이러한 기본 반복문을 마스터하세요
- range 값을 변경하여 출력이 어떻게 변하는지 확인해보세요
- 해답을 보지 않고 반복문을 작성하는 연습을 하세요
- `for`와 `while` 반복문의 차이를 이해했는지 확인하세요