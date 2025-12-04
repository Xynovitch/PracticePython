# 프로그래밍 언어의 IEEE 754 표준과 반올림 이해하기

## 한국어 버전

**거의 모든 주요 컴퓨터 언어와 하드웨어 플랫폼은 부동소수점 연산을 위해 IEEE 754 표준을 따릅니다.** 이는 컴퓨터가 정수가 아닌 숫자를 다루는 보편적인 규칙과도 같습니다.

---

### IEEE 754란 무엇인가? 📖

**IEEE 부동소수점 산술 표준(IEEE 754)** 은 소수점을 가진 숫자(예: 3.14 또는 -0.002)를 표현하고 연산하기 위한 보편적인 형식을 정의하는 기술 표준입니다.

이 표준은 다음을 정의합니다:
* **형식:** 숫자가 바이너리(2진법)로 저장되는 방식. 가장 일반적인 것은 32비트를 사용하는 **단정밀도(`float`)**와 64비트를 사용하는 **배정밀도(`double`)**입니다.
* **특수 값:** **무한(`Inf`)**(예: $1 / 0$)이나 **숫자가 아님(`NaN`, Not a Number)**(예: $0 / 0$)과 같은 개념을 표현하는 방법.
* **연산 및 예외 처리:** 기본적인 산술 연산과 오류 처리 방법에 대한 규칙.



이 표준 덕분에 `9.8 / 3.2`와 같은 계산은 어떤 호환 시스템에서든 정확히 동일한 바이너리 결과를 생성하며, 이는 소프트웨어의 **이식성과 신뢰성**을 보장합니다.

---

### 반올림 논란: 왜 언어마다 다른가? 🤔

여기서부터 흥미로워집니다. IEEE 754의 핵심 규격 중 하나가 바로 반올림을 처리하는 방법이며, 이것이 바로 당신이 발견한 차이의 원인입니다.

차이가 발생하는 핵심적인 이유는 **IEEE 754 표준 자체가 여러 반올림 모드를 정의하기 때문**입니다. 언어 설계자들은 통계적 정확성과 인간의 직관 사이에서 절충하여 특정 모드를 선택합니다.

#### 기본값: 은행원 반올림 (Round half to even) 🏦

IEEE 754는 저수준 하드웨어 연산의 기본값으로 **은행원 반올림(Banker's Rounding)**을 지정합니다. 이 방식이 채택된 이유는 **통계적으로 편향이 가장 적기 때문**입니다.

우리가 학교에서 배운 ".5를 항상 올리는" 방식은 시간이 지남에 따라 값을 상승시키는 편향을 만듭니다. 은행원 반올림은 숫자가 정확히 절반일 때 가장 가까운 **짝수** 정수로 반올림하여 이 문제를 해결합니다.

* `2.5`는 `2`로 반올림됩니다 (가장 가까운 짝수).
* `3.5`는 `4`로 반올림됩니다 (가장 가까운 짝수).

수많은 계산을 거치면서 올림과 내림이 서로 상쇄되어 전체 오차를 최소화합니다. 이는 과학 및 금융 분야에서 매우 중요합니다.



#### 직관적인 선택: 사사오입 (Round half up)

은행원 반올림의 통계적 이점에도 불구하고, 자바스크립트의 `Math.round()`와 같은 많은 고수준 언어 함수들은 "0.5를 올리는" 방식을 사용합니다. 이는 **최소 놀람의 원칙(Principle of Least Astonishment)** 이라는 간단한 이유 때문입니다. 대부분의 프로그래머가 학교에서 배운 방식이며, 직관적으로 기대하는 결과이기 때문에 간단한 버그를 예방할 수 있습니다.

---

### 주요 언어별 반올림 방식 비교

주요 프로그래밍 언어들이 내장된 기본 반올림 함수에서 `2.5`와 같은 값을 어떻게 처리하는지 비교해 보겠습니다.

| 언어 | 함수 | `2.5`의 결과 | 반올림 방식 |
| :--- | :--- | :--- | :--- |
| **Python 3** | `round(2.5)` | `2` | **은행원 반올림** (짝수) |
| **C#** | `Math.Round(2.5)` | `2` | **은행원 반올림** (기본값) |
| **Java** | `Math.round(2.5)` | `3` | **사사오입** (일반 반올림) |
| **JavaScript** | `Math.round(2.5)` | `3` | **사사오입** (일반 반올림) |

요약하자면, 이러한 차이는 표준을 따르지 않는 것이 아닙니다. 오히려 언어 설계자들이 고수준 함수에서 **통계적 정확성**(은행원 반올림)과 **인간의 직관**(사사오입) 중 어느 것을 우선시할지 선택한 결과입니다.

<br>
<hr>
<br>

# Understanding IEEE 754 and Rounding in Programming Languages

## English Version

**Virtually all major computer languages and hardware platforms adhere to the IEEE 754 standard** for floating-point arithmetic. It’s the universal rulebook for how computers handle non-integer numbers.

---

### What is IEEE 754? 📖

The **IEEE Standard for Floating-Point Arithmetic (IEEE 754)** is a technical standard that establishes a universal format for representing and operating on numbers with decimal points (like 3.14 or -0.002).

This standard defines:
* **Formats:** How numbers are stored in binary. The most common are **single-precision (`float`)** which uses 32 bits, and **double-precision (`double`)** which uses 64 bits.
* **Special Values:** Representations for concepts like **Infinity (`Inf`)** (e.g., $1 / 0$) and **Not a Number (`NaN`)** (e.g., $0 / 0$).
* **Operations & Exception Handling:** Rules for basic arithmetic and how to handle errors.



The standard ensures that a calculation like `9.8 / 3.2` will produce the exact same binary result on any compliant system, making software **portable and reliable**.

---

### The Rounding Controversy: Why Do Languages Differ? 🤔

This is where it gets interesting. One of the key specifications in IEEE 754 is how to handle rounding, and this is the source of the differences you've noticed.

The core reason for the difference is that **the IEEE 754 standard itself defines multiple rounding modes**. Language designers choose a mode based on a trade-off between statistical accuracy and human intuition.

#### The Default: Banker's Rounding (Round half to even) 🏦

IEEE 754 mandates **Banker's Rounding** as the default for low-level hardware operations. It's chosen because it's **statistically unbiased**.

The "round .5 up" method we learn in school introduces an upward bias over time. Banker's Rounding corrects this by rounding a number that is exactly halfway to the nearest **even** integer.

* `2.5` rounds to `2` (the nearest even number)
* `3.5` rounds to `4` (the nearest even number)

Over many calculations, the rounding up and down events cancel each other out, minimizing net error. This is crucial for scientific and financial applications.



#### The Intuitive Choice: Round Half Up

Despite the statistical benefits of Banker's Rounding, many high-level language functions (like JavaScript's `Math.round()`) use the "round half up" method. This is for a simple reason: the **Principle of Least Astonishment**. It’s what most programmers learned in school and what they intuitively expect, which can prevent simple bugs.

---

### Quick Comparison of Common Languages

Here’s how some popular languages handle rounding a value like `2.5` in their primary, built-in rounding functions:

| Language | Function | Result for `2.5` | Rounding Method |
| :--- | :--- | :--- | :--- |
| **Python 3** | `round(2.5)` | `2` | **Banker's Rounding** (to even) |
| **C#** | `Math.Round(2.5)` | `2` | **Banker's Rounding** (default) |
| **Java** | `Math.round(2.5)` | `3` | **Round half up** (arithmetic) |
| **JavaScript** | `Math.round(2.5)` | `3` | **Round half up** (arithmetic) |

In summary, the difference isn't a failure to follow the standard. It's a choice made by language designers to prioritize either **statistical accuracy** (Banker's Rounding) or **human intuition** (Round half up) for their high-level functions.
