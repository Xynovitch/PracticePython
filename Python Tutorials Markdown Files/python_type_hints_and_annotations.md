# Python Type Hints and Function Annotations

# 파이썬 타입 힌트와 함수 애너테이션

------------------------------------------------------------------------

## 🇺🇸 English Version

### 1. What Are Type Hints?

**Type hints** are a feature in Python that allow developers to indicate
the expected data types of variables, function parameters, and return
values.\
They were officially introduced in **PEP 484** (Python Enhancement
Proposal) and added in **Python 3.5**.

Example:

``` python
def greet(name: str) -> str:
    return "Hello, " + name
```

This example means: - The parameter `name` should be a `str` (string). -
The function returns a `str`.

Type hints are **not enforced at runtime**, but they help developers and
tools (like IDEs and type checkers such as `mypy`, `pyright`) detect
type-related errors early.

------------------------------------------------------------------------

### 2. What Are Function Annotations?

**Function annotations** are the underlying syntax mechanism that allows
adding metadata to function parameters and return values.\
They were first introduced in **PEP 3107** (Python 3.0).\
Type hints are built **on top of** function annotations.

Example:

``` python
def add(x: int, y: int) -> int:
    return x + y
```

Here, `x: int`, `y: int`, and `-> int` are all **annotations**
describing the function's intended input and output types.

------------------------------------------------------------------------

### 3. Why Were Type Hints Introduced?

Python is a **dynamically typed** language, meaning variable types are
determined at runtime.\
While flexible, this can lead to bugs that are hard to detect.\
Type hints were introduced to: - Improve **code readability** and
**maintainability**\
- Enable **static type checking**\
- Help **IDEs** provide better autocomplete and linting\
- Facilitate **large-scale software development**

------------------------------------------------------------------------

### 4. Why Are Type Hints Meaningful and Useful?

Type hints bring several benefits: 1. **Early error detection:** Tools
like `mypy` can catch mismatched types before running the program.\
2. **Better documentation:** Function signatures become
self-explanatory.\
3. **Improved collaboration:** Teams can understand code intent faster.\
4. **Easier refactoring:** Type information reduces the risk of
introducing bugs.\
5. **IDE support:** Autocompletion and suggestions become more accurate.

Example:

``` python
def calculate_area(radius: float) -> float:
    return 3.14 * radius ** 2
```

Without type hints, others may not know whether `radius` is an `int`,
`float`, or something else.\
With hints, the intention is clear.

------------------------------------------------------------------------

## 🇰🇷 한국어 버전

### 1. 타입 힌트란 무엇인가?

**타입 힌트(Type Hint)**는 변수, 함수 매개변수, 반환값의 **예상 데이터
타입**을 명시하는 기능입니다.\
이는 **PEP 484**에 의해 제안되어 **Python 3.5**부터 공식 도입되었습니다.

예시:

``` python
def greet(name: str) -> str:
    return "Hello, " + name
```

이 예제의 의미: - `name`은 문자열(`str`)이어야 함을 나타냅니다.\
- 함수의 반환값 또한 문자열(`str`)입니다.

타입 힌트는 **실행 시점에 강제되지 않지만**, IDE나 정적 분석
도구(`mypy`, `pyright`)가 **오류를 미리 감지**하도록 도와줍니다.

------------------------------------------------------------------------

### 2. 함수 애너테이션이란?

**함수 애너테이션(Function Annotation)**은 함수의 매개변수와 반환값에
**메타데이터**를 추가할 수 있는 문법적 장치입니다.\
이는 **PEP 3107**을 통해 **Python 3.0**에서 처음 도입되었습니다.\
타입 힌트는 바로 이 함수 애너테이션 문법 위에서 구현된 개념입니다.

예시:

``` python
def add(x: int, y: int) -> int:
    return x + y
```

여기서 `x: int`, `y: int`, `-> int`는 모두 함수의 입력과 출력 타입을
설명하는 **애너테이션**입니다.

------------------------------------------------------------------------

### 3. 타입 힌트가 도입된 이유

파이썬은 **동적 타이핑(dynamic typing)** 언어로, 변수의 타입이 실행
시점에 결정됩니다.\
이 특성은 유연성을 주지만, **타입 관련 버그를 사전에 탐지하기 어렵게**
만듭니다.\
따라서 타입 힌트는 다음과 같은 목적을 위해 도입되었습니다: - 코드의
**가독성과 유지보수성** 향상\
- **정적 타입 검사** 가능\
- IDE의 **자동 완성 및 오류 감지 기능** 강화\
- **대규모 소프트웨어 개발**에 적합한 구조 제공

------------------------------------------------------------------------

### 4. 타입 힌트의 의미와 유용성

타입 힌트는 다음과 같은 장점을 제공합니다: 1. **오류 사전 감지:** 실행
전 타입 불일치를 도구가 탐지\
2. **문서화 역할:** 함수의 의도가 명확히 드러남\
3. **협업 효율 향상:** 팀원 간 코드 이해 속도 증가\
4. **리팩토링 안정성 향상:** 타입 정보 덕분에 수정 시 버그 위험 감소\
5. **IDE 지원 강화:** 자동완성과 경고 기능이 더 정확해짐

예시:

``` python
def calculate_area(radius: float) -> float:
    return 3.14 * radius ** 2
```

타입 힌트가 없으면 `radius`가 정수인지, 실수인지 불분명하지만, 힌트
덕분에 의도가 분명해집니다.

------------------------------------------------------------------------

**정리:**\
타입 힌트는 파이썬의 동적 특성을 유지하면서도, **정적 언어의 안정성과
가독성**을 부분적으로 제공하는 강력한 기능입니다.
