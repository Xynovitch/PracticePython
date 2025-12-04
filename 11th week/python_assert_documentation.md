# Python Assert Statement: Comprehensive Documentation

## Table of Contents
1. [Introduction to Assert](#introduction-to-assert)
2. [Syntax and Basic Usage](#syntax-and-basic-usage)
3. [How Assert Works Internally](#how-assert-works-internally)
4. [Assert vs Exceptions](#assert-vs-exceptions)
5. [When to Use Assert](#when-to-use-assert)
6. [When NOT to Use Assert](#when-not-to-use-assert)
7. [Assert with Complex Conditions](#assert-with-complex-conditions)
8. [Disabling Assertions](#disabling-assertions)
9. [Best Practices](#best-practices)
10. [Common Patterns and Examples](#common-patterns-and-examples)
11. [Common Pitfalls](#common-pitfalls)
12. [Debugging with Assert](#debugging-with-assert)

---

## Introduction to Assert

The `assert` statement is a Python keyword used to verify that a condition is `True`. It's primarily a debugging aid that helps catch bugs during development by testing assumptions about your code.

### What is Assert?

- **Purpose**: Sanity-checking during development and testing
- **Behavior**: Raises `AssertionError` if condition is `False`
- **Nature**: Can be globally disabled with optimization flags
- **Use Case**: Internal consistency checks, not user input validation

### Why Use Assert?

```python
# Without assert - silent failure
def calculate_average(numbers):
    # If empty list, divides by zero
    return sum(numbers) / len(numbers)

# With assert - explicit failure point
def calculate_average(numbers):
    # Catch the problem immediately with clear message
    assert len(numbers) > 0, "Cannot calculate average of empty list"
    return sum(numbers) / len(numbers)
```

---

## Syntax and Basic Usage

### Basic Syntax

```python
assert condition
assert condition, error_message
```

### Simple Examples

```python
# Example 1: Basic assertion
x = 5
assert x > 0  # Passes silently if True

# Example 2: Assertion with message
age = 25
assert age >= 18, "Must be an adult"  # Passes

# Example 3: Failing assertion
score = 150
assert score <= 100, f"Score {score} exceeds maximum of 100"
# Raises: AssertionError: Score 150 exceeds maximum of 100
```

### Equivalent Code

```python
# This assert statement:
assert condition, message

# Is roughly equivalent to:
if __debug__:
    if not condition:
        raise AssertionError(message)
```

---

## How Assert Works Internally

### The AssertionError Exception

```python
# When an assertion fails, it raises AssertionError
try:
    x = -5
    assert x >= 0, "x must be non-negative"
except AssertionError as e:
    print(f"Assertion failed: {e}")
    # Output: Assertion failed: x must be non-negative
```

### The __debug__ Constant

```python
# __debug__ is a built-in constant
# It's True by default, False when Python runs with -O flag
print(f"Debug mode: {__debug__}")  # Usually prints: Debug mode: True

# Assertions only execute when __debug__ is True
if __debug__:
    print("Assertions are active")
    assert True, "This will be checked"
else:
    print("Assertions are disabled")
    # assert statements are completely removed from bytecode
```

### Bytecode Optimization

```python
# When Python runs with -O (optimize) flag:
# python -O script.py

# These assertions are completely removed:
assert expensive_check(), "This check is skipped in optimized mode"
assert validate_data(data), "Validation skipped"

# The functions are never called when assertions are disabled
# This is why assert should NOT be used for critical validation
```

---

## Assert vs Exceptions

### Key Differences

| Feature | Assert | Exception (if/raise) |
|---------|--------|---------------------|
| Purpose | Development/debugging | Production error handling |
| Can be disabled | Yes (with -O flag) | No |
| Use case | Internal checks | User input validation |
| Performance | Removed in optimized mode | Always checked |
| When to use | "This should never happen" | "This might happen" |

### Comparison Examples

```python
# ASSERT: For internal consistency checks
def set_discount(discount):
    # This is a programming error if violated
    assert 0 <= discount <= 1, "Discount must be between 0 and 1"
    # Developers should never pass invalid discount
    self.discount = discount

# EXCEPTION: For user input validation
def apply_discount(price, discount_percent):
    # User might provide invalid input
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            f"Discount must be between 0 and 100, got {discount_percent}"
        )
    return price * (1 - discount_percent / 100)
```

### When Assert is Wrong

```python
# ❌ WRONG: Using assert for user input validation
def login(username, password):
    assert username, "Username is required"  # BAD!
    assert password, "Password is required"  # BAD!
    # These checks disappear with -O flag!

# ✓ CORRECT: Using exceptions for validation
def login(username, password):
    if not username:
        raise ValueError("Username is required")
    if not password:
        raise ValueError("Password is required")
    # These checks always run
```

---

## When to Use Assert

### 1. Checking Preconditions

```python
def calculate_bmi(weight_kg, height_m):
    """Calculate Body Mass Index
    
    Preconditions: weight and height must be positive
    """
    # Assert preconditions that should always be true
    assert weight_kg > 0, f"Weight must be positive, got {weight_kg}"
    assert height_m > 0, f"Height must be positive, got {height_m}"
    
    # These are programming errors, not user errors
    return weight_kg / (height_m ** 2)

# Usage in controlled environment
bmi = calculate_bmi(70, 1.75)  # OK
# bmi = calculate_bmi(-70, 1.75)  # AssertionError during development
```

### 2. Checking Postconditions

```python
def find_maximum(numbers):
    """Find maximum value in list
    
    Postcondition: result must be in the list
    """
    assert len(numbers) > 0, "List must not be empty"  # Precondition
    
    # Find maximum
    max_val = max(numbers)
    
    # Verify postcondition
    assert max_val in numbers, "Maximum must be in list"
    assert all(max_val >= num for num in numbers), "Maximum must be >= all values"
    
    return max_val

# Test
result = find_maximum([1, 5, 3, 9, 2])
print(result)  # 9
```

### 3. Checking Invariants

```python
class BankAccount:
    """Bank account with balance invariant"""
    
    def __init__(self, initial_balance=0):
        assert initial_balance >= 0, "Initial balance cannot be negative"
        self._balance = initial_balance
    
    def deposit(self, amount):
        assert amount > 0, "Deposit amount must be positive"
        self._balance += amount
        # Invariant: balance should never be negative
        assert self._balance >= 0, "Invariant violated: negative balance"
    
    def withdraw(self, amount):
        assert amount > 0, "Withdrawal amount must be positive"
        assert amount <= self._balance, "Insufficient funds"
        self._balance -= amount
        # Check invariant after operation
        assert self._balance >= 0, "Invariant violated: negative balance"
    
    def get_balance(self):
        # Verify invariant before returning
        assert self._balance >= 0, "Balance invariant violated"
        return self._balance

# Usage
account = BankAccount(1000)
account.deposit(500)   # OK
account.withdraw(300)  # OK
# account.withdraw(2000)  # AssertionError: Insufficient funds
```

### 4. Documenting Assumptions

```python
def process_sorted_data(data):
    """Process data that MUST be sorted
    
    Args:
        data: List that caller guarantees is sorted
    """
    # Document and verify the assumption
    assert data == sorted(data), "Data must be sorted (caller's responsibility)"
    
    # Process assuming sorted data
    # Binary search, etc.
    pass

def calculate_percentage(part, total):
    """Calculate what percentage 'part' is of 'total'"""
    # Document mathematical constraints
    assert total != 0, "Total cannot be zero (mathematical constraint)"
    assert part >= 0, "Part must be non-negative"
    assert total > 0, "Total must be positive"
    
    return (part / total) * 100

# Usage
calculate_percentage(25, 100)  # Returns 25.0
# calculate_percentage(25, 0)  # AssertionError during development
```

### 5. Testing Internal Consistency

```python
class Rectangle:
    """Rectangle with width and height"""
    
    def __init__(self, width, height):
        assert width > 0, "Width must be positive"
        assert height > 0, "Height must be positive"
        self._width = width
        self._height = height
    
    def area(self):
        """Calculate area with consistency check"""
        area = self._width * self._height
        # Internal consistency check
        assert area > 0, "Area must be positive for valid rectangle"
        return area
    
    def perimeter(self):
        """Calculate perimeter with consistency check"""
        perimeter = 2 * (self._width + self._height)
        # Perimeter should always be greater than any side
        assert perimeter > self._width, "Perimeter consistency check failed"
        assert perimeter > self._height, "Perimeter consistency check failed"
        return perimeter

# Usage
rect = Rectangle(5, 10)
print(f"Area: {rect.area()}")        # Area: 50
print(f"Perimeter: {rect.perimeter()}")  # Perimeter: 30
```

### 6. Verifying Type Assumptions

```python
def concatenate_strings(str_list):
    """Concatenate a list of strings"""
    # Verify type assumptions during development
    assert isinstance(str_list, list), "Input must be a list"
    assert all(isinstance(s, str) for s in str_list), "All items must be strings"
    
    return "".join(str_list)

# Usage
result = concatenate_strings(["Hello", " ", "World"])  # OK
# result = concatenate_strings(["Hello", 123])  # AssertionError
```

---

## When NOT to Use Assert

### 1. User Input Validation

```python
# ❌ WRONG: Don't use assert for user input
def register_user(username, email, age):
    assert username, "Username required"  # Wrong!
    assert email, "Email required"        # Wrong!
    assert age >= 18, "Must be 18+"       # Wrong!
    # User input validation must ALWAYS run

# ✓ CORRECT: Use explicit validation
def register_user(username, email, age):
    if not username:
        raise ValueError("Username is required")
    if not email:
        raise ValueError("Email is required")
    if age < 18:
        raise ValueError("Must be 18 or older")
    # These checks can't be disabled
```

### 2. External Data Validation

```python
# ❌ WRONG: Don't use assert for external data
import json

def load_config(filename):
    with open(filename) as f:
        config = json.load(f)
    
    # Wrong! Config file is external data
    assert "database" in config, "Config must have database"
    assert "api_key" in config, "Config must have api_key"
    return config

# ✓ CORRECT: Use explicit validation
def load_config(filename):
    with open(filename) as f:
        config = json.load(f)
    
    # Validate external data properly
    required_keys = ["database", "api_key"]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Config missing required key: {key}")
    return config
```

### 3. API Input Validation

```python
# ❌ WRONG: Don't use assert for API parameters
def create_user_api(request_data):
    assert "username" in request_data, "Missing username"  # Wrong!
    assert "email" in request_data, "Missing email"        # Wrong!
    # API validation must always run

# ✓ CORRECT: Use explicit validation
def create_user_api(request_data):
    if "username" not in request_data:
        raise ValueError("Missing required field: username")
    if "email" not in request_data:
        raise ValueError("Missing required field: email")
    # Proper error handling for API
```

### 4. Security Checks

```python
# ❌ WRONG: Never use assert for security
def authenticate(user, password):
    assert check_password(user, password), "Invalid credentials"  # DANGEROUS!
    # Security checks must NEVER be disabled

# ✓ CORRECT: Use explicit checks
def authenticate(user, password):
    if not check_password(user, password):
        raise AuthenticationError("Invalid credentials")
    # Security is not optional
```

### 5. Side Effects

```python
# ❌ WRONG: Don't put side effects in assertions
def process_data(data):
    # Wrong! save_to_database has side effect
    assert save_to_database(data), "Failed to save"
    # With -O flag, data is NEVER saved!

# ✓ CORRECT: Separate side effects from assertions
def process_data(data):
    # Perform side effect first
    success = save_to_database(data)
    # Then check result
    if not success:
        raise RuntimeError("Failed to save")
    # Or use assert only for verification:
    assert success, "Database save verification failed"
```

### 6. Production Error Handling

```python
# ❌ WRONG: Don't use assert for expected errors
def divide(a, b):
    assert b != 0, "Cannot divide by zero"  # Wrong!
    return a / b
# Division by zero is a possible runtime error

# ✓ CORRECT: Use exceptions for expected errors
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

---

## Assert with Complex Conditions

### Multiple Conditions

```python
def process_transaction(account, amount):
    """Process a transaction with multiple checks"""
    
    # Multiple assertions for clarity
    assert account is not None, "Account cannot be None"
    assert hasattr(account, 'balance'), "Account must have balance attribute"
    assert amount > 0, f"Amount must be positive, got {amount}"
    assert account.balance >= amount, (
        f"Insufficient funds: balance={account.balance}, amount={amount}"
    )
    
    # Process transaction
    account.balance -= amount
    
    # Verify postcondition
    assert account.balance >= 0, "Balance became negative (invariant violated)"
```

### Using 'and' and 'or'

```python
def validate_range(value, min_val, max_val):
    """Check if value is within range"""
    
    # Combined condition with 'and'
    assert min_val <= value <= max_val, (
        f"Value {value} not in range [{min_val}, {max_val}]"
    )
    
    # Equivalent to:
    assert value >= min_val and value <= max_val, "Out of range"

def validate_configuration(config):
    """Validate configuration has required fields"""
    
    # Using 'or' for multiple possibilities
    assert "api_key" in config or "token" in config, (
        "Config must have either 'api_key' or 'token'"
    )
```

### Assertions with Function Calls

```python
def is_valid_email(email):
    """Check if email is valid format"""
    return "@" in email and "." in email

def register(email):
    """Register user with email"""
    # Call function in assertion
    assert is_valid_email(email), f"Invalid email format: {email}"
    # Only use if function is pure (no side effects)
    
def process_batch(items):
    """Process batch of items"""
    # Assert with comprehension
    assert all(item.is_valid() for item in items), (
        "All items must be valid"
    )
    
    # Assert with length check
    assert len(items) > 0, "Batch cannot be empty"
    assert len(items) <= 1000, f"Batch too large: {len(items)} items"
```

### Multi-line Assertions

```python
def validate_data_structure(data):
    """Validate complex data structure"""
    
    # Multi-line assertion for readability
    assert (
        isinstance(data, dict) and
        "name" in data and
        "age" in data and
        isinstance(data["age"], int) and
        data["age"] >= 0
    ), (
        "Data must be a dict with 'name' (str) and 'age' (non-negative int). "
        f"Got: {data}"
    )

def validate_matrix(matrix):
    """Validate 2D matrix"""
    
    # Complex condition broken into parts
    assert isinstance(matrix, list), "Matrix must be a list"
    assert len(matrix) > 0, "Matrix cannot be empty"
    assert all(isinstance(row, list) for row in matrix), (
        "All rows must be lists"
    )
    
    # Check all rows have same length
    first_row_len = len(matrix[0])
    assert all(len(row) == first_row_len for row in matrix), (
        f"All rows must have same length. Expected {first_row_len}, "
        f"got {[len(row) for row in matrix]}"
    )
```

---

## Disabling Assertions

### The -O Flag

```python
# File: example.py
def calculate(x):
    assert x > 0, "x must be positive"
    return x ** 2

result = calculate(5)
print(result)
```

```bash
# Normal execution (assertions enabled)
$ python example.py
# Output: 25

# Optimized execution (assertions disabled)
$ python -O example.py
# Output: 25
# The assert statement is completely removed

# Double optimization (-OO removes docstrings too)
$ python -OO example.py
```

### Checking if Assertions are Active

```python
# Check if running in debug mode
if __debug__:
    print("Assertions are ACTIVE")
else:
    print("Assertions are DISABLED")

# Conditional code based on debug mode
def expensive_validation(data):
    if __debug__:
        # Only run expensive checks during development
        assert all(validate_item(item) for item in data), (
            "Expensive validation failed"
        )
```

### Production Considerations

```python
# ❌ WRONG: Critical checks that might be disabled
def delete_user(user_id):
    assert user_id > 0, "User ID must be positive"
    # In production with -O, this check doesn't run!
    database.delete(user_id)

# ✓ CORRECT: Use explicit checks for production
def delete_user(user_id):
    if user_id <= 0:
        raise ValueError("User ID must be positive")
    # This check always runs
    database.delete(user_id)

# ✓ ACCEPTABLE: Use assert for additional debugging
def delete_user(user_id):
    # Production check
    if user_id <= 0:
        raise ValueError("User ID must be positive")
    
    # Additional debug check
    assert database.user_exists(user_id), "User should exist before deletion"
    
    database.delete(user_id)
```

---

## Best Practices

### 1. Always Provide Error Messages

```python
# ❌ BAD: No error message
assert len(data) > 0

# ✓ GOOD: Clear error message
assert len(data) > 0, "Data list cannot be empty"

# ✓ BETTER: Descriptive message with context
assert len(data) > 0, (
    f"Expected non-empty data list for processing, got length {len(data)}"
)
```

### 2. Use f-strings for Dynamic Messages

```python
def withdraw(account, amount):
    # Include relevant values in message
    assert amount > 0, f"Withdrawal amount must be positive, got {amount}"
    assert amount <= account.balance, (
        f"Insufficient funds: "
        f"balance={account.balance}, "
        f"requested={amount}, "
        f"shortfall={amount - account.balance}"
    )
```

### 3. Keep Assertions Simple

```python
# ❌ BAD: Complex logic in assertion
assert calculate_complex_value(x, y, z) > threshold and \
       validate_data(data) and \
       check_state() == expected_state, "Complex check failed"

# ✓ GOOD: Break into multiple assertions
calculated = calculate_complex_value(x, y, z)
assert calculated > threshold, f"Calculated value {calculated} below threshold {threshold}"
assert validate_data(data), "Data validation failed"
assert check_state() == expected_state, f"State mismatch: expected {expected_state}"
```

### 4. Don't Catch AssertionError in Production

```python
# ❌ WRONG: Catching AssertionError defeats the purpose
try:
    assert x > 0, "x must be positive"
    process(x)
except AssertionError:
    # This hides programming errors
    x = 1
    process(x)

# ✓ CORRECT: Fix the bug, don't hide it
# If x might be <= 0, use proper validation
if x <= 0:
    x = 1  # Or raise ValueError
process(x)
```

### 5. Use Assert for "This Should Never Happen"

```python
def get_day_name(day_number):
    """Get day name from number (1-7)"""
    days = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    
    # This should never happen if caller follows contract
    assert 1 <= day_number <= 7, (
        f"Day number must be 1-7, got {day_number}. "
        f"This indicates a programming error in the caller."
    )
    
    return days[day_number]
```

### 6. Assert at Function Boundaries

```python
def process_data(data, config):
    """Process data with configuration
    
    Args:
        data: List of items to process
        config: Dict with processing parameters
    """
    # Assert preconditions at function entry
    assert isinstance(data, list), "data must be a list"
    assert len(data) > 0, "data cannot be empty"
    assert isinstance(config, dict), "config must be a dict"
    assert "mode" in config, "config must have 'mode' key"
    
    # Function logic
    result = perform_processing(data, config)
    
    # Assert postconditions before return
    assert isinstance(result, list), "result must be a list"
    assert len(result) == len(data), "result must have same length as input"
    
    return result
```

### 7. Document When Assertions Are Used

```python
class Stack:
    """Stack implementation with assertion-based invariant checking
    
    Note: This class uses assertions to verify internal invariants.
    These checks are disabled when Python runs with -O flag.
    """
    
    def __init__(self):
        self._items = []
        self._check_invariants()
    
    def _check_invariants(self):
        """Verify stack invariants (only in debug mode)"""
        assert isinstance(self._items, list), "Items must be stored in list"
        assert all(item is not None for item in self._items), (
            "Stack cannot contain None values"
        )
    
    def push(self, item):
        """Push item onto stack"""
        assert item is not None, "Cannot push None onto stack"
        self._items.append(item)
        self._check_invariants()
    
    def pop(self):
        """Pop item from stack"""
        assert len(self._items) > 0, "Cannot pop from empty stack"
        item = self._items.pop()
        self._check_invariants()
        return item
```

---

## Common Patterns and Examples

### Pattern 1: Range Checking

```python
def set_brightness(level):
    """Set screen brightness (0-100)"""
    # Range check is a precondition
    assert 0 <= level <= 100, (
        f"Brightness level must be 0-100, got {level}"
    )
    # Set brightness
    hardware.set_brightness(level)

def normalize_value(value, min_val, max_val):
    """Normalize value to 0-1 range"""
    # Verify valid range
    assert min_val < max_val, (
        f"min_val ({min_val}) must be less than max_val ({max_val})"
    )
    # Normalize
    normalized = (value - min_val) / (max_val - min_val)
    # Verify postcondition
    assert 0 <= normalized <= 1, "Normalized value must be in [0, 1]"
    return normalized
```

### Pattern 2: Type Checking

```python
def calculate_total(prices):
    """Calculate total of prices"""
    # Type assertions
    assert isinstance(prices, (list, tuple)), (
        f"prices must be list or tuple, got {type(prices)}"
    )
    assert all(isinstance(p, (int, float)) for p in prices), (
        "All prices must be numbers"
    )
    assert all(p >= 0 for p in prices), (
        "All prices must be non-negative"
    )
    
    return sum(prices)
```

### Pattern 3: State Verification

```python
class Connection:
    """Network connection with state tracking"""
    
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    
    def __init__(self):
        self.state = self.DISCONNECTED
    
    def connect(self):
        """Connect to server"""
        # Verify precondition: must be disconnected
        assert self.state == self.DISCONNECTED, (
            f"Cannot connect from state {self.state}"
        )
        
        # Connect
        self.state = self.CONNECTING
        perform_connection()
        self.state = self.CONNECTED
        
        # Verify postcondition
        assert self.state == self.CONNECTED, "Connection failed"
    
    def send(self, data):
        """Send data"""
        # Must be connected to send
        assert self.state == self.CONNECTED, (
            f"Cannot send data in state {self.state}"
        )
        transmit(data)
    
    def disconnect(self):
        """Disconnect from server"""
        # Can only disconnect if connected
        assert self.state == self.CONNECTED, (
            f"Cannot disconnect from state {self.state}"
        )
        
        perform_disconnection()
        self.state = self.DISCONNECTED
        
        # Verify postcondition
        assert self.state == self.DISCONNECTED, "Disconnection failed"
```

### Pattern 4: Collection Invariants

```python
def find_median(numbers):
    """Find median of a list of numbers"""
    # Preconditions
    assert isinstance(numbers, list), "Input must be a list"
    assert len(numbers) > 0, "Cannot find median of empty list"
    assert all(isinstance(n, (int, float)) for n in numbers), (
        "All elements must be numbers"
    )
    
    # Sort and find median
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    
    if n % 2 == 0:
        # Even length - average of middle two
        median = (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    else:
        # Odd length - middle element
        median = sorted_nums[n//2]
    
    # Postcondition: median should be in valid range
    assert min(numbers) <= median <= max(numbers), (
        "Median must be within min/max range"
    )
    
    return median
```

### Pattern 5: Algorithm Invariants

```python
def binary_search(arr, target):
    """Binary search with invariant checking"""
    # Precondition: array must be sorted
    assert arr == sorted(arr), "Array must be sorted for binary search"
    
    left, right = 0, len(arr) - 1
    
    while left <= right:
        # Loop invariant: if target exists, it's in [left, right]
        assert 0 <= left < len(arr), "Left index out of bounds"
        assert 0 <= right < len(arr), "Right index out of bounds"
        assert left <= right + 1, "Invalid range"
        
        mid = (left + right) // 2
        
        if arr[mid] == target:
            # Postcondition: found element equals target
            assert arr[mid] == target, "Found wrong element"
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1  # Not found
```

### Pattern 6: Resource Management

```python
class FileProcessor:
    """File processor with resource tracking"""
    
    def __init__(self, filename):
        self.filename = filename
        self.file = None
        self.is_open = False
        self._check_invariants()
    
    def _check_invariants(self):
        """Verify object invariants"""
        # file and is_open must be consistent
        assert (self.file is None) == (not self.is_open), (
            "File handle and is_open flag inconsistent"
        )
    
    def open(self):
        """Open file"""
        assert not self.is_open, "File already open"
        self.file = open(self.filename, 'r')
        self.is_open = True
        self._check_invariants()
    
    def read(self):
        """Read file"""
        assert self.is_open, "Cannot read from closed file"
        assert self.file is not None, "File handle is None"
        data = self.file.read()
        self._check_invariants()
        return data
    
    def close(self):
        """Close file"""
        assert self.is_open, "File not open"
        self.file.close()
        self.file = None
        self.is_open = False
        self._check_invariants()
```

---

## Common Pitfalls

### Pitfall 1: Side Effects in Assertions

```python
# ❌ WRONG: Side effect in assertion
items = []
assert items.append(5) is None, "List append failed"  # Side effect!
# With -O flag, append never happens!

# ✓ CORRECT: Separate side effect from assertion
items = []
items.append(5)  # Side effect
assert len(items) == 1, "Append failed"  # Verification
```

### Pitfall 2: Performance Impact

```python
# ❌ WRONG: Expensive computation in assertion
assert expensive_validation(large_data), "Validation failed"
# This slows down development significantly

# ✓ BETTER: Make validation efficient or conditional
if __debug__:
    # Only validate when assertions are on
    result = expensive_validation(large_data)
    assert result, "Validation failed"
```

### Pitfall 3: Comparing Floats

```python
# ❌ WRONG: Direct float comparison
result = 0.1 + 0.2
assert result == 0.3, "Math is broken!"  # Fails due to floating point!

# ✓ CORRECT: Use epsilon for float comparison
import math
result = 0.1 + 0.2
epsilon = 1e-10
assert math.isclose(result, 0.3, rel_tol=epsilon), (
    f"Result {result} not close to 0.3"
)
```

### Pitfall 4: Mutable Default Arguments

```python
# ❌ WRONG: Assert doesn't prevent mutable default problems
def add_item(item, items=[]):
    assert isinstance(items, list), "items must be a list"
    items.append(item)  # Still mutates shared default!
    return items

# ✓ CORRECT: Fix the actual problem
def add_item(item, items=None):
    if items is None:
        items = []
    assert isinstance(items, list), "items must be a list"
    items.append(item)
    return items
```

### Pitfall 5: Assertions in Loops

```python
# ❌ INEFFICIENT: Redundant assertions in loop
for item in items:
    assert isinstance(items, list), "items must be list"  # Checked every iteration!
    process(item)

# ✓ BETTER: Check once before loop
assert isinstance(items, list), "items must be list"
for item in items:
    assert isinstance(item, str), "Each item must be string"  # Check items
    process(item)
```

### Pitfall 6: Assert with Complex Expressions

```python
# ❌ CONFUSING: Complex expression hard to debug
assert len([x for x in data if validate(x)]) == len(data), "Invalid data"
# When it fails, you don't know which item is invalid

# ✓ BETTER: Break down for better error messages
invalid_items = [x for x in data if not validate(x)]
assert len(invalid_items) == 0, (
    f"Found {len(invalid_items)} invalid items: {invalid_items[:5]}"
)
```

### Pitfall 7: Using Assert for User Feedback

```python
# ❌ WRONG: Assert for user-facing errors
def divide(a, b):
    assert b != 0, "Cannot divide by zero!"  # User sees AssertionError
    return a / b

# ✓ CORRECT: Use appropriate exception types
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")  # Clear, user-facing error
    return a / b
```

---

## Debugging with Assert

### Assert as Debugging Tool

```python
def complex_calculation(x, y, z):
    """Complex calculation with intermediate checks"""
    
    # Check inputs
    assert x > 0, f"x must be positive: {x}"
    assert y != 0, f"y cannot be zero: {y}"
    
    # Intermediate calculation
    step1 = x * y
    assert step1 != 0, f"step1 should not be zero: x={x}, y={y}, step1={step1}"
    
    step2 = step1 / y
    assert abs(step2 - x) < 1e-10, (
        f"step2 should equal x: x={x}, step2={step2}, diff={abs(step2-x)}"
    )
    
    # Final calculation
    result = step2 + z
    
    # Verify result makes sense
    assert result > z, f"result should be > z: result={result}, z={z}"
    
    return result
```

### Temporary Debug Assertions

```python
def optimize_algorithm(data):
    """Optimize with temporary debugging assertions"""
    
    # Temporary: verify input during development
    if __debug__:
        original_data = data.copy()
    
    # Algorithm
    result = process(data)
    
    # Temporary: verify algorithm didn't corrupt data
    if __debug__:
        assert data == original_data, "Algorithm modified input data!"
    
    return result
```

### Assertion for Testing Hypotheses

```python
def debug_function():
    """Use assertions to test hypotheses during debugging"""
    
    data = load_data()
    
    # Hypothesis: data is always sorted
    if __debug__:
        print(f"Testing hypothesis: data is sorted")
        try:
            assert data == sorted(data), "Hypothesis false: data not sorted"
            print("✓ Hypothesis confirmed")
        except AssertionError as e:
            print(f"✗ Hypothesis rejected: {e}")
    
    # Continue with algorithm
    process(data)
```

---

## Summary

### Quick Reference

| Do ✓ | Don't ✗ |
|------|---------|
| Use for internal checks | Use for user input validation |
| Use for debugging | Use for security checks |
| Check preconditions | Put side effects in assertions |
| Check postconditions | Use instead of proper validation |
| Check invariants | Catch AssertionError |
| Provide clear messages | Use bare assertions |
| Use during development | Rely on in production |

### Key Takeaways

1. **Assert is for developers**, not users
2. **Assertions can be disabled** with `-O` flag
3. **Use for "impossible" conditions** during development
4. **Always provide error messages** with context
5. **Never use for validation** of external data
6. **Don't put side effects** in assertion conditions
7. **Think of assert as documentation** that's automatically checked

### When to Use

- ✓ Checking function preconditions
- ✓ Checking function postconditions
- ✓ Verifying class invariants
- ✓ Documenting assumptions
- ✓ Debugging during development
- ✓ Testing internal consistency

### When NOT to Use

- ✗ Validating user input
- ✗ Validating external data
- ✗ Security checks
- ✗ Production error handling
- ✗ API parameter validation
- ✗ Operations with side effects

---

## Additional Resources

- [Python Official Documentation: Assert](https://docs.python.org/3/reference/simple_stmts.html#assert)
- [PEP 8: Programming Recommendations](https://www.python.org/dev/peps/pep-0008/)
- [Python __debug__ Built-in Constant](https://docs.python.org/3/library/constants.html#debug__)
- [Assertions in Python: Best Practices](https://realpython.com/python-assert-statement/)

---

**Remember**: Assert statements are a powerful debugging tool when used correctly. They help catch bugs early during development, but should never be relied upon for production error handling or validation.
