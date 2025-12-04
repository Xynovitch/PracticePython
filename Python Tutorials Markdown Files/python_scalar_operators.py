# Python 스칼라 데이터 타입과 연산자 예제

# ===== 정수형 (Integer) =====
print("=== 정수형 (int) ===")
a = 10
b = 3

# 산술 연산자
print(f"덧셈: {a} + {b} = {a + b}")          # 덧셈
print(f"뺄셈: {a} - {b} = {a - b}")          # 뺄셈
print(f"곱셈: {a} * {b} = {a * b}")          # 곱셈
print(f"나눗셈: {a} / {b} = {a / b}")        # 나눗셈 (실수 결과)
print(f"정수 나눗셈: {a} // {b} = {a // b}")  # 정수 나눗셈
print(f"나머지: {a} % {b} = {a % b}")         # 나머지
print(f"거듭제곱: {a} ** {b} = {a ** b}")     # 거듭제곱

# 비교 연산자
print(f"같음: {a} == {b} = {a == b}")         # 같음
print(f"다름: {a} != {b} = {a != b}")         # 다름
print(f"큼: {a} > {b} = {a > b}")             # 큼
print(f"작음: {a} < {b} = {a < b}")           # 작음
print(f"크거나 같음: {a} >= {b} = {a >= b}")   # 크거나 같음
print(f"작거나 같음: {a} <= {b} = {a <= b}")   # 작거나 같음

print()

# ===== 실수형 (Float) =====
print("=== 실수형 (float) ===")
x = 3.14
y = 2.5

print(f"덧셈: {x} + {y} = {x + y}")
print(f"곱셈: {x} * {y} = {x * y}")
print(f"나눗셈: {x} / {y} = {x / y}")
print(f"반올림: round({x}, 1) = {round(x, 1)}")  # 반올림

# 정수와 실수의 연산
mixed_result = a + x  # 정수 + 실수
print(f"정수 + 실수: {a} + {x} = {mixed_result} (타입: {type(mixed_result)})")

print()

# ===== 문자열 (String) =====
print("=== 문자열 (str) ===")
str1 = "안녕"
str2 = "하세요"
name = "Python"

# 문자열 연결
greeting = str1 + str2
print(f"문자열 연결: '{str1}' + '{str2}' = '{greeting}'")

# 문자열 반복
repeated = str1 * 3
print(f"문자열 반복: '{str1}' * 3 = '{repeated}'")

# 문자열 길이
print(f"문자열 길이: len('{name}') = {len(name)}")

# 문자열 포맷팅
formatted = f"안녕하세요, {name}입니다!"
print(f"포맷팅: {formatted}")

# 문자열 비교
print(f"문자열 비교: '{str1}' == '{str2}' = {str1 == str2}")

print()

# ===== 불린형 (Boolean) =====
print("=== 불린형 (bool) ===")
is_true = True
is_false = False

# 논리 연산자
print(f"논리 AND: {is_true} and {is_false} = {is_true and is_false}")
print(f"논리 OR: {is_true} or {is_false} = {is_true or is_false}")
print(f"논리 NOT: not {is_true} = {not is_true}")

# 불린값과 산술 연산 (True=1, False=0)
print(f"불린 + 정수: {is_true} + {a} = {is_true + a}")
print(f"불린 곱셈: {is_false} * {a} = {is_false * a}")

print()

# ===== 타입 변환 =====
print("=== 타입 변환 ===")
num_str = "123"
float_str = "3.14"

# 문자열을 숫자로 변환
converted_int = int(num_str)
converted_float = float(float_str)
print(f"문자열 '{num_str}'를 정수로: {converted_int} (타입: {type(converted_int)})")
print(f"문자열 '{float_str}'를 실수로: {converted_float} (타입: {type(converted_float)})")

# 숫자를 문자열로 변환
num_to_str = str(a)
print(f"정수 {a}를 문자열로: '{num_to_str}' (타입: {type(num_to_str)})")

# 실수를 정수로 변환
float_to_int = int(x)
print(f"실수 {x}를 정수로: {float_to_int}")

print()

# ===== 복합 연산자 =====
print("=== 복합 연산자 ===")
counter = 5
print(f"초기값: counter = {counter}")

counter += 3  # counter = counter + 3
print(f"+=3 후: counter = {counter}")

counter -= 2  # counter = counter - 2
print(f"-=2 후: counter = {counter}")

counter *= 2  # counter = counter * 2
print(f"*=2 후: counter = {counter}")

counter //= 3  # counter = counter // 3
print(f"//=3 후: counter = {counter}")

print()

# ===== 비트 연산자 (정수에만 적용) =====
print("=== 비트 연산자 ===")
bit_a = 12  # 이진수: 1100
bit_b = 10  # 이진수: 1010

print(f"비트 AND: {bit_a} & {bit_b} = {bit_a & bit_b}")    # 비트 AND
print(f"비트 OR: {bit_a} | {bit_b} = {bit_a | bit_b}")     # 비트 OR
print(f"비트 XOR: {bit_a} ^ {bit_b} = {bit_a ^ bit_b}")    # 비트 XOR
print(f"비트 NOT: ~{bit_a} = {~bit_a}")                    # 비트 NOT
print(f"왼쪽 시프트: {bit_a} << 2 = {bit_a << 2}")         # 왼쪽 시프트
print(f"오른쪽 시프트: {bit_a} >> 2 = {bit_a >> 2}")       # 오른쪽 시프트

print()

# ===== 연산자 우선순위 예제 =====
print("=== 연산자 우선순위 ===")
result1 = 2 + 3 * 4  # 곱셈이 덧셈보다 우선
result2 = (2 + 3) * 4  # 괄호가 최우선
result3 = 2 ** 3 ** 2  # 거듭제곱은 오른쪽부터 계산

print(f"2 + 3 * 4 = {result1} (곱셈 먼저)")
print(f"(2 + 3) * 4 = {result2} (괄호 먼저)")
print(f"2 ** 3 ** 2 = {result3} (2^(3^2) = 2^9)")

# 다양한 타입의 변수 확인
print(f"\n=== 변수 타입 확인 ===")
variables = [a, x, str1, is_true, converted_int]
for var in variables:
    print(f"값: {var}, 타입: {type(var)}")