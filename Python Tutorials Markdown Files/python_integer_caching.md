# Python Integer Caching - 파이썬 정수 캐싱

## 한국어

### 개요

Python에서 `is` 연산자를 사용하여 정수를 비교할 때 놀라운 동작을 볼 수 있습니다. 256과 같은 정수에 대해서는 `x is y`가 `True`를 반환하지만, 257과 같은 정수에 대해서는 `False`를 반환합니다. 이는 Python의 정수 캐싱 최적화 때문입니다.

### 동작 방식

```python
# 캐시된 정수 (-5부터 256까지)
x = 256
y = 256
print(x is y)        # True
print(id(x) == id(y))  # True - 같은 메모리 주소

# 캐시되지 않은 정수 (257 이상, -6 이하)
x = 257
y = 257
print(x is y)        # False (대부분의 경우)
print(id(x) == id(y))  # False - 다른 메모리 주소
```

### 정수 캐싱이란?

Python은 인터프리터가 시작될 때 **-5부터 256까지**의 범위에 있는 정수 객체를 미리 생성하고 캐시합니다. 이는 CPython(표준 Python 구현)의 구현 세부 사항입니다.

이 범위에 있는 정수를 생성할 때 Python은 새로운 객체를 만들지 않습니다. 대신 이미 존재하는 캐시된 객체에 대한 참조를 반환합니다. 즉:

- 값이 256인 모든 변수는 메모리에서 **같은 객체**를 가리킵니다
- 값이 257인 모든 변수는 일반적으로 메모리에서 **다른 객체**를 가리킵니다

### Python이 이렇게 하는 이유

**성능 최적화**: 작은 정수는 프로그래밍에서 매우 자주 사용됩니다:
- 루프 카운터: `for i in range(100)`
- 배열 인덱스: `array[0]`, `array[1]`
- 일반적인 상수: `0`, `1`, `-1`
- 불리언 값: `True` (1)와 `False` (0)

이러한 일반적으로 사용되는 정수를 캐싱함으로써 Python은:
1. **메모리 절약** - 각 캐시된 정수에 대해 하나의 객체만 존재
2. **성능 향상** - 작은 정수 객체를 반복적으로 생성하고 제거할 필요 없음
3. **비교 속도 향상** - 식별 검사가 값 비교보다 빠름

### 컨텍스트 의존적 동작

캐시 범위 밖의 정수에 대한 동작은 실행 컨텍스트에 따라 **일관성이 없을 수 있습니다**:

#### 대화형 모드 (REPL)
```python
>>> x = 257
>>> y = 257
>>> x is y
False
```

#### 스크립트의 한 줄
```python
x = 257; y = 257; print(x is y)  # True!
```

#### 스크립트의 여러 줄
```python
x = 257
y = 257
print(x is y)  # False
```

**왜 일관성이 없을까?**

Python의 컴파일러는 코드 블록 수준에서 최적화를 수행합니다. 동일한 정수가 같은 코드 블록(한 줄이나 함수 내)에 나타날 때, 컴파일러는 -5부터 256 범위 밖의 숫자에 대해서도 같은 객체를 재사용하여 최적화할 수 있습니다. 이를 **"피프홀 최적화(peephole optimization)"**라고 합니다.

### 식별성 vs 동등성 시연

```python
# 캐시 범위 내
a = 100
b = 100
print(a == b)  # True (같은 값)
print(a is b)  # True (같은 객체)
print(id(a))   # 같은 메모리 주소
print(id(b))   # 같은 메모리 주소

# 캐시 범위 밖
c = 1000
d = 1000
print(c == d)  # True (같은 값)
print(c is d)  # False (다른 객체)
print(id(c))   # 다른 메모리 주소
print(id(d))   # 다른 메모리 주소
```

### 모범 사례

**1. 값 비교에는 `==`를 사용하고, `is`는 사용하지 마세요**

```python
# 잘못됨 - 정수에 대해 신뢰할 수 없음
if x is 257:
    print("찾았습니다!")

# 올바름 - 신뢰할 수 있음
if x == 257:
    print("찾았습니다!")
```

**2. `is`는 싱글톤 객체에만 사용하세요**

```python
# None 확인 (올바른 사용법)
if x is None:
    print("x는 None입니다")

# True/False 확인 (허용되지만 if x:가 더 파이썬스러움)
if x is True:
    print("x는 정확히 True입니다")

# 빈 리스트/딕셔너리 센티널
_sentinel = object()
if result is _sentinel:
    print("결과 없음")
```

**3. `is`는 식별성을 확인하고, 값을 확인하지 않는다는 것을 이해하세요**

- `is`는 두 변수가 **메모리에서 같은 객체**를 참조하는지 확인합니다
- `==`는 두 변수가 **같은 값**을 가지는지 확인합니다

### 기술적 세부 사항

**CPython 구현**: 정수 캐싱은 CPython 소스 코드의 `Objects/longobject.c`에 구현되어 있습니다. 작은 정수 캐시는 인터프리터 시작 시 초기화됩니다.

**범위**: CPython 3.x에서 캐시된 범위는 -5부터 256까지입니다. 이는 Python 언어 명세의 일부가 아니며 다른 구현(PyPy, Jython, IronPython)에서는 다를 수 있습니다.

**불변성**: Python의 정수는 불변입니다. 한번 생성되면 정수 객체는 변경될 수 없습니다. 이는 캐싱을 안전하고 효율적으로 만듭니다.

### 추가 예제

```python
# 캐시 범위 내 같은 정수의 리스트
numbers = [1, 1, 1, 1]
print(numbers[0] is numbers[1])  # True - 모두 같은 캐시된 객체를 가리킴

# 캐시 범위 밖 같은 정수의 리스트
big_numbers = [1000, 1000, 1000]
print(big_numbers[0] is big_numbers[1])  # True! 같은 코드 블록에서 생성됨

# 하지만 따로 생성되면
x = 1000
y = 1000
print(x is y)  # False - 다른 코드 블록
```

### 일반적인 함정

```python
# 함정 1: is가 ==처럼 작동한다고 가정
user_input = int(input("256을 입력하세요: "))  # 사용자가 256 입력
if user_input is 256:  # 값이 256이어도 실패할 수 있음!
    print("성공")

# 함정 2: 조건문에서 is 사용
for i in range(300):
    if i is 257:  # 신뢰할 수 없음!
        print("257을 찾았습니다")
```

### 요약

- Python은 성능을 위해 **-5부터 256까지**의 정수를 캐시합니다
- 값 비교에는 **`==`**를, 식별성 비교에는 **`is`**를 사용하세요
- `is` 연산자는 두 변수가 같은 객체를 참조하는지 확인합니다
- -5부터 256 범위 밖의 정수 캐싱 동작은 **컨텍스트 의존적**이며 의존해서는 안 됩니다
- 이는 CPython 구현 세부 사항이며 Python 언어 명세의 일부가 아닙니다

---

## English

### Overview

Python exhibits surprising behavior when comparing integers using the `is` operator. While `x is y` returns `True` for integers like 256, it returns `False` for integers like 257. This is due to Python's integer caching optimization.

### The Behavior

```python
# Cached integers (-5 to 256)
x = 256
y = 256
print(x is y)        # True
print(id(x) == id(y))  # True - same memory address

# Non-cached integers (257 and above, -6 and below)
x = 257
y = 257
print(x is y)        # False (in most contexts)
print(id(x) == id(y))  # False - different memory addresses
```

### What is Integer Caching?

Python pre-creates and caches integer objects in the range **-5 to 256** when the interpreter starts. This is an implementation detail of CPython (the standard Python implementation).

When you create an integer in this range, Python doesn't create a new object. Instead, it returns a reference to the already existing cached object. This means:

- All variables with value 256 point to the **same object** in memory
- All variables with value 257 typically point to **different objects** in memory

### Why Does Python Do This?

**Performance Optimization**: Small integers are used extremely frequently in programming:
- Loop counters: `for i in range(100)`
- Array indices: `array[0]`, `array[1]`
- Common constants: `0`, `1`, `-1`
- Boolean values: `True` (1) and `False` (0)

By caching these commonly used integers, Python:
1. **Saves memory** - only one object exists for each cached integer
2. **Improves performance** - no need to repeatedly create and destroy small integer objects
3. **Speeds up comparisons** - identity checks are faster than value comparisons

### Context-Dependent Behavior

The behavior for integers outside the cached range can be **inconsistent** depending on the execution context:

#### Interactive Mode (REPL)
```python
>>> x = 257
>>> y = 257
>>> x is y
False
```

#### Single Line in Script
```python
x = 257; y = 257; print(x is y)  # True!
```

#### Multi-line in Script
```python
x = 257
y = 257
print(x is y)  # False
```

**Why the inconsistency?**

Python's compiler performs optimizations at the code block level. When two identical integers appear in the same code block (like a single line or function), the compiler may optimize by reusing the same object, even for numbers outside the -5 to 256 range. This is called **"peephole optimization"**.

### Demonstration of Identity vs Equality

```python
# Cached range
a = 100
b = 100
print(a == b)  # True (equal values)
print(a is b)  # True (same object)
print(id(a))   # Same memory address
print(id(b))   # Same memory address

# Outside cached range
c = 1000
d = 1000
print(c == d)  # True (equal values)
print(c is d)  # False (different objects)
print(id(c))   # Different memory address
print(id(d))   # Different memory address
```

### Best Practices

**1. Use `==` for value comparison, not `is`**

```python
# WRONG - unreliable for integers
if x is 257:
    print("Found!")

# CORRECT - reliable
if x == 257:
    print("Found!")
```

**2. Use `is` only for singleton objects**

```python
# Checking for None (CORRECT usage)
if x is None:
    print("x is None")

# Checking for True/False (acceptable, but if x: is more pythonic)
if x is True:
    print("x is exactly True")

# Checking for empty list/dict sentinels
_sentinel = object()
if result is _sentinel:
    print("No result")
```

**3. Understand `is` checks identity, not value**

- `is` checks if two variables refer to the **same object in memory**
- `==` checks if two variables have the **same value**

### Technical Details

**CPython Implementation**: The integer caching is implemented in `Objects/longobject.c` in CPython source code. The small integer cache is initialized at interpreter startup.

**Range**: The cached range is -5 to 256 in CPython 3.x. This is not part of the Python language specification and may differ in other implementations (PyPy, Jython, IronPython).

**Immutability**: Integers in Python are immutable. Once created, an integer object cannot be changed. This makes caching safe and efficient.

### Additional Examples

```python
# List of same integers in cached range
numbers = [1, 1, 1, 1]
print(numbers[0] is numbers[1])  # True - all point to same cached object

# List of same integers outside cached range
big_numbers = [1000, 1000, 1000]
print(big_numbers[0] is big_numbers[1])  # True! Created in same code block

# But if created separately
x = 1000
y = 1000
print(x is y)  # False - different code blocks
```

### Common Pitfalls

```python
# Pitfall 1: Assuming is works like ==
user_input = int(input("Enter 256: "))  # User types 256
if user_input is 256:  # May fail even though value is 256!
    print("Success")

# Pitfall 2: Using is in conditions
for i in range(300):
    if i is 257:  # Unreliable!
        print("Found 257")
```

### Summary

- Python caches integers from **-5 to 256** for performance
- Use **`==`** for value comparison, **`is`** for identity comparison
- The `is` operator checks if two variables reference the same object
- Integer caching behavior outside -5 to 256 is **context-dependent** and should not be relied upon
- This is a CPython implementation detail, not part of Python language specification