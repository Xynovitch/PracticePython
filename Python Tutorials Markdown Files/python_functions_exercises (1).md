# Python Functions - Practice Exercises

**Instructor:** 안병준  
**Email:** coolbrise@knu.ac.kr

---

## Instructions

Complete the following 12 exercises to test your understanding of Python functions. Each exercise builds on concepts covered in the lecture. Write your solutions in a Python file and test them thoroughly.

---

## Exercise 1: Basic Function Creation

**Difficulty:** ⭐ Easy

Write a function called `calculate_rectangle_area()` that:
- Takes two parameters: `length` and `width`
- Returns the area of a rectangle
- Includes a docstring explaining what the function does

**Example:**
```python
result = calculate_rectangle_area(5, 3)
print(result)  # Should print: 15
```

**Learning Goal:** Understanding basic function syntax, parameters, return values, and docstrings.

---

## Exercise 2: Default Parameters

**Difficulty:** ⭐ Easy

Write a function called `greet_person()` that:
- Takes two parameters: `name` (required) and `language` (optional, default is `"English"`)
- If `language` is `"English"`, return `"Hello, {name}!"`
- If `language` is `"Korean"`, return `"안녕하세요, {name}!"`
- If `language` is `"Spanish"`, return `"Hola, {name}!"`

**Example:**
```python
print(greet_person("Alice"))                    # Hello, Alice!
print(greet_person("철수", language="Korean"))   # 안녕하세요, 철수!
print(greet_person("Maria", language="Spanish")) # Hola, Maria!
```

**Learning Goal:** Understanding default parameters and conditional logic in functions.

---

## Exercise 3: Multiple Return Values

**Difficulty:** ⭐⭐ Medium

Write a function called `analyze_numbers()` that:
- Takes a list of numbers as input
- Returns four values: minimum, maximum, average, and count
- Handle the case when the list is empty (return `None` for all values)

**Example:**
```python
numbers = [23, 45, 12, 67, 34, 89, 15]
min_val, max_val, avg_val, count = analyze_numbers(numbers)
print(f"Min: {min_val}, Max: {max_val}, Avg: {avg_val}, Count: {count}")
# Should print: Min: 12, Max: 89, Avg: 40.71..., Count: 7
```

**Learning Goal:** Understanding multiple return values and tuple unpacking.

---

## Exercise 4: Variable-length Arguments (*args)

**Difficulty:** ⭐⭐ Medium

Write a function called `find_longest_string()` that:
- Accepts any number of string arguments using `*args`
- Returns the longest string
- If multiple strings have the same length, return the first one
- If no arguments are provided, return an empty string

**Example:**
```python
result = find_longest_string("apple", "banana", "cherry", "date")
print(result)  # Should print: banana

result = find_longest_string("hi", "hello")
print(result)  # Should print: hello
```

**Learning Goal:** Understanding `*args` for variable-length positional arguments.

---

## Exercise 5: Keyword Arguments (**kwargs)

**Difficulty:** ⭐⭐ Medium

Write a function called `create_profile()` that:
- Takes a required parameter `name`
- Accepts any number of additional keyword arguments using `**kwargs`
- Returns a formatted string containing all the profile information
- Each piece of information should be on a new line

**Example:**
```python
profile = create_profile("Alice", age=25, city="Seoul", occupation="Engineer")
print(profile)
# Should print:
# Name: Alice
# Age: 25
# City: Seoul
# Occupation: Engineer
```

**Learning Goal:** Understanding `**kwargs` for variable-length keyword arguments.

---

## Exercise 6: Positional-Only and Keyword-Only Parameters

**Difficulty:** ⭐⭐⭐ Hard

Write a function called `register_user()` that:
- Takes `username` as a positional-only parameter (before `/`)
- Takes `email` as a keyword-only parameter (after `*`)
- Takes `age` as a standard parameter (can be either positional or keyword)
- Returns a dictionary with all the user information

**Example:**
```python
# These should work:
user1 = register_user("alice123", 25, email="alice@example.com")
user2 = register_user("bob456", age=30, email="bob@example.com")

# This should raise an error:
# user3 = register_user(username="charlie", age=28, email="charlie@example.com")
```

**Learning Goal:** Understanding positional-only (`/`) and keyword-only (`*`) parameter constraints.

---

## Exercise 7: Lambda Functions

**Difficulty:** ⭐⭐ Medium

Given the following list of dictionaries representing students:
```python
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78},
    {"name": "Diana", "grade": 95},
    {"name": "Eve", "grade": 88}
]
```

Complete the following tasks using lambda functions:
1. Sort the students by grade in descending order
2. Use `filter()` to get students with grades above 85
3. Use `map()` to create a list of just the student names

**Example Output:**
```python
# After sorting: Diana (95), Bob (92), Eve (88), Alice (85), Charlie (78)
# Students above 85: Bob, Diana, Eve
# Names: Alice, Bob, Charlie, Diana, Eve
```

**Learning Goal:** Understanding lambda functions with `sorted()`, `filter()`, and `map()`.

---

## Exercise 8: Recursive Function - Fibonacci

**Difficulty:** ⭐⭐⭐ Hard

Write a recursive function called `fibonacci()` that:
- Takes an integer `n` as input
- Returns the nth Fibonacci number
- The Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21...
- Base cases: `fibonacci(0)` returns 0, `fibonacci(1)` returns 1

**Bonus Challenge:** Write an iterative version of the same function and compare their performance for larger values of n.

**Example:**
```python
print(fibonacci(0))   # 0
print(fibonacci(1))   # 1
print(fibonacci(6))   # 8
print(fibonacci(10))  # 55
```

**Learning Goal:** Understanding recursion, base cases, and recursive cases.

---

## Exercise 9: Simple Decorator

**Difficulty:** ⭐⭐⭐ Hard

Write a decorator called `count_calls` that:
- Counts how many times a function is called
- Prints the count each time the function is called
- Returns the original function's result

Apply this decorator to a function called `say_hello()` that takes a name and prints a greeting.

**Example:**
```python
@count_calls
def say_hello(name):
    return f"Hello, {name}!"

print(say_hello("Alice"))
print(say_hello("Bob"))
print(say_hello("Charlie"))

# Should print:
# Call 1 of say_hello
# Hello, Alice!
# Call 2 of say_hello
# Hello, Bob!
# Call 3 of say_hello
# Hello, Charlie!
```

**Learning Goal:** Understanding decorators and how they modify function behavior.

---

## Exercise 10: Scope and Global Variables

**Difficulty:** ⭐⭐ Medium

Given the following code with an error:
```python
score = 0

def add_points(points):
    score = score + points
    return score

result = add_points(10)
print(result)
```

1. Explain why this code produces an error
2. Fix the code in TWO different ways:
   - Solution A: Using the `global` keyword
   - Solution B: Without using global (better practice)

**Learning Goal:** Understanding variable scope, the LEGB rule, and when/when not to use global variables.

---

## Exercise 11: Built-in Functions Challenge

**Difficulty:** ⭐⭐ Medium

Write a function called `text_analyzer()` that:
- Takes a string as input
- Returns a dictionary with the following information:
  - `length`: total length of the string (use `len()`)
  - `words`: number of words (hint: use `split()` and `len()`)
  - `uppercase`: number of uppercase letters (use `sum()` and a generator expression with `isupper()`)
  - `lowercase`: number of lowercase letters (use `sum()` and a generator expression with `islower()`)
  - `digits`: number of digits (use `sum()` and a generator expression with `isdigit()`)

**Example:**
```python
result = text_analyzer("Hello World 123!")
print(result)
# Should print:
# {'length': 16, 'words': 3, 'uppercase': 2, 'lowercase': 8, 'digits': 3}
```

**Learning Goal:** Applying multiple built-in functions to solve a practical problem.

---

## Exercise 12: Comprehensive Function Application

**Difficulty:** ⭐⭐⭐ Hard

Write a program that simulates a simple grade management system with the following functions:

1. `add_student(students, name, *grades)`:
   - Adds a student with their grades to the dictionary
   - `students` is a dictionary where keys are names and values are lists of grades

2. `calculate_average(grades)`:
   - Returns the average of a list of grades
   - Returns 0 if the list is empty

3. `get_letter_grade(average)`:
   - Returns letter grade based on average:
     - A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: below 60

4. `print_report(students)`:
   - Prints a formatted report showing each student's grades, average, and letter grade
   - Use string formatting for a clean output

**Example:**
```python
students = {}
add_student(students, "Alice", 85, 90, 88)
add_student(students, "Bob", 78, 82, 80, 85)
add_student(students, "Charlie", 92, 95, 98)

print_report(students)

# Should print something like:
# ===== Grade Report =====
# Alice: Grades [85, 90, 88], Average: 87.67, Grade: B
# Bob: Grades [78, 82, 80, 85], Average: 81.25, Grade: B
# Charlie: Grades [92, 95, 98], Average: 95.00, Grade: A
```

**Learning Goal:** Combining multiple function concepts (parameters, return values, *args, built-in functions) to create a practical application.

---

## Bonus Challenge: Tower of Hanoi

**Difficulty:** ⭐⭐⭐⭐ Expert

Implement the Tower of Hanoi puzzle recursively:

Write a function `hanoi(n, source, target, auxiliary)` that:
- Solves the Tower of Hanoi puzzle for `n` disks
- Prints each move required to solve the puzzle
- Uses recursion to break down the problem

**Example:**
```python
hanoi(3, 'A', 'C', 'B')

# Should print:
# Move disk 1 from A to C
# Move disk 2 from A to B
# Move disk 1 from C to B
# Move disk 3 from A to C
# Move disk 1 from B to A
# Move disk 2 from B to C
# Move disk 1 from A to C
```

**Learning Goal:** Understanding complex recursive problem-solving.

---

## Submission Guidelines

1. Create a Python file named `functions_exercises.py`
2. Include all your solutions with clear comments
3. Test each function with the provided examples
4. Add your own test cases to verify your solutions work correctly
5. Include a header comment with your name and the exercise number

## Grading Criteria

- **Correctness:** Does the function work as specified? (50%)
- **Code Quality:** Is the code clean, readable, and well-documented? (20%)
- **Efficiency:** Is the solution reasonably efficient? (15%)
- **Testing:** Did you test edge cases? (15%)

---

**Good luck and happy coding! 🐍**