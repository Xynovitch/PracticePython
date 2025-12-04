# Python Error Handling: Comprehensive Documentation

## Table of Contents
1. [Introduction to Error Handling](#introduction-to-error-handling)
2. [Exception Hierarchy](#exception-hierarchy)
3. [Basic Exception Handling](#basic-exception-handling)
4. [Advanced Exception Handling](#advanced-exception-handling)
5. [Raising Exceptions](#raising-exceptions)
6. [Custom Exceptions](#custom-exceptions)
7. [Exception Chaining](#exception-chaining)
8. [Context Managers and Exception Safety](#context-managers-and-exception-safety)
9. [Best Practices](#best-practices)
10. [Common Pitfalls](#common-pitfalls)

---

## Introduction to Error Handling

Error handling is a critical aspect of writing robust Python applications. Python uses exceptions as its primary mechanism for handling runtime errors. An exception is an event that disrupts the normal flow of program execution when an error condition occurs.

### Why Error Handling Matters

- **Robustness**: Prevents programs from crashing unexpectedly
- **User Experience**: Provides meaningful error messages instead of cryptic stack traces
- **Debugging**: Makes it easier to identify and fix issues
- **Resource Management**: Ensures proper cleanup of resources (files, network connections, etc.)
- **Control Flow**: Allows separation of error-handling code from normal logic

### The Philosophy of EAFP

Python follows the "Easier to Ask for Forgiveness than Permission" (EAFP) principle, which encourages using try-except blocks rather than checking preconditions. This is in contrast to the "Look Before You Leap" (LBYL) approach common in other languages.

---

## Exception Hierarchy

Python's exception hierarchy is rooted in the `BaseException` class. Understanding this hierarchy is crucial for effective exception handling.

### Base Exception Classes

```
BaseException
├── BaseExceptionGroup
├── GeneratorExit
├── KeyboardInterrupt
├── SystemExit
└── Exception
    ├── ArithmeticError
    │   ├── FloatingPointError
    │   ├── OverflowError
    │   └── ZeroDivisionError
    ├── AssertionError
    ├── AttributeError
    ├── BufferError
    ├── EOFError
    ├── ImportError
    │   └── ModuleNotFoundError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── MemoryError
    ├── NameError
    │   └── UnboundLocalError
    ├── OSError
    │   ├── FileNotFoundError
    │   ├── FileExistsError
    │   ├── PermissionError
    │   └── TimeoutError
    ├── RuntimeError
    │   ├── NotImplementedError
    │   └── RecursionError
    ├── StopIteration
    ├── StopAsyncIteration
    ├── SyntaxError
    │   └── IndentationError
    ├── SystemError
    ├── TypeError
    ├── ValueError
    │   └── UnicodeError
    └── Warning
```

### Key Exception Types

**BaseException**: The root of all exceptions. Should rarely be caught directly as it includes system-exiting exceptions.

**Exception**: Base class for all non-system-exiting exceptions. This is typically what you should catch in generic exception handlers.

**SystemExit**: Raised by `sys.exit()`. Catching this prevents program termination.

**KeyboardInterrupt**: Raised when the user interrupts execution (Ctrl+C).

**ArithmeticError**: Base class for arithmetic-related errors (division by zero, overflow, etc.).

**LookupError**: Base class for errors related to invalid lookups (indexing, key access).

**OSError**: Base class for operating system errors (file operations, network issues).

---

## Basic Exception Handling

### The try-except Block

The fundamental structure for exception handling in Python is the try-except block:

```python
try:
    # Code that might raise an exception
    risky_operation()
except ExceptionType:
    # Code to handle the exception
    handle_error()
```

### Catching Specific Exceptions

Always catch specific exceptions rather than using bare `except:` clauses:

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

### Catching Multiple Exception Types

You can handle multiple exception types in several ways:

**Multiple except blocks**:
```python
try:
    operation()
except ValueError:
    print("Invalid value")
except TypeError:
    print("Invalid type")
except KeyError:
    print("Key not found")
```

**Tuple of exception types**:
```python
try:
    operation()
except (ValueError, TypeError, KeyError) as e:
    print(f"Error occurred: {e}")
```

### Accessing Exception Information

Use the `as` keyword to bind the exception instance to a variable:

```python
try:
    int("not a number")
except ValueError as e:
    print(f"Error message: {e}")
    print(f"Exception type: {type(e).__name__}")
```

### The else Clause

The `else` block executes only if no exception was raised in the try block:

```python
try:
    result = perform_operation()
except ValueError:
    print("Operation failed")
else:
    print(f"Operation succeeded: {result}")
```

This is useful for code that should only run when the try block succeeds, but shouldn't be protected by the exception handler.

### The finally Clause

The `finally` block always executes, regardless of whether an exception occurred:

```python
try:
    file = open("data.txt", "r")
    data = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    if 'file' in locals():
        file.close()
    print("Cleanup completed")
```

The `finally` clause is crucial for resource cleanup, ensuring that resources are released even if an error occurs.

### Complete Structure

You can combine all clauses:

```python
try:
    # Risky operation
    result = process_data()
except SpecificError as e:
    # Handle specific error
    log_error(e)
except Exception as e:
    # Handle any other error
    log_generic_error(e)
else:
    # Executes if no exception
    save_result(result)
finally:
    # Always executes
    cleanup_resources()
```

---

## Advanced Exception Handling

### Exception Groups (Python 3.11+)

Exception groups allow handling multiple exceptions that occur simultaneously:

```python
try:
    raise ExceptionGroup("multiple errors", [
        ValueError("bad value"),
        TypeError("bad type")
    ])
except* ValueError as eg:
    print(f"Handling ValueError group: {eg}")
except* TypeError as eg:
    print(f"Handling TypeError group: {eg}")
```

### Re-raising Exceptions

Sometimes you want to catch an exception, perform some action, and then re-raise it:

```python
try:
    critical_operation()
except Exception as e:
    log_error(e)
    raise  # Re-raises the original exception
```

You can also raise a different exception:

```python
try:
    operation()
except ValueError as e:
    raise RuntimeError("Operation failed") from e
```

### Suppressing Exceptions

The `contextlib.suppress()` context manager silently ignores specified exceptions:

```python
from contextlib import suppress

with suppress(FileNotFoundError):
    os.remove("file_that_might_not_exist.txt")
```

### Exception Context and Traceback

Python maintains exception context through the `__context__`, `__cause__`, and `__traceback__` attributes:

- `__context__`: Implicitly set when an exception occurs during exception handling
- `__cause__`: Explicitly set using `raise ... from ...`
- `__traceback__`: Contains the traceback object

```python
import traceback

try:
    risky_operation()
except Exception as e:
    tb_str = ''.join(traceback.format_tb(e.__traceback__))
    print(f"Traceback:\n{tb_str}")
```

---

## Raising Exceptions

### Basic Raising

Raise an exception using the `raise` keyword:

```python
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return age
```

### Raising with Context

Provide detailed error messages:

```python
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError(
            f"Cannot divide {a} by zero. "
            f"Denominator must be non-zero."
        )
    return a / b
```

### Conditional Raising

Use assertions for debugging and invariant checking:

```python
def process_data(data):
    assert isinstance(data, list), "Data must be a list"
    assert len(data) > 0, "Data cannot be empty"
    # Process data
```

Note: Assertions can be disabled with the `-O` flag, so don't use them for critical validation.

---

## Custom Exceptions

### Creating Custom Exception Classes

Define custom exceptions to represent domain-specific errors:

```python
class CustomError(Exception):
    """Base class for custom exceptions"""
    pass

class ValidationError(CustomError):
    """Raised when data validation fails"""
    pass

class DatabaseError(CustomError):
    """Raised when database operations fail"""
    pass

class ConnectionError(CustomError):
    """Raised when connection cannot be established"""
    pass
```

### Enhanced Custom Exceptions

Add attributes and methods for richer error information:

```python
class ApplicationError(Exception):
    """Enhanced exception with error codes and details"""
    
    def __init__(self, message, error_code=None, details=None):
        super().__init__(message)
        self.error_code = error_code
        self.details = details or {}
    
    def __str__(self):
        base = super().__str__()
        if self.error_code:
            base = f"[{self.error_code}] {base}"
        if self.details:
            details_str = ", ".join(f"{k}={v}" for k, v in self.details.items())
            base = f"{base} ({details_str})"
        return base

# Usage
raise ApplicationError(
    "Failed to process transaction",
    error_code="TXN_001",
    details={"user_id": 12345, "amount": 100.50}
)
```

### Exception Hierarchies

Organize related exceptions in hierarchies:

```python
class NetworkError(Exception):
    """Base for network-related errors"""
    pass

class TimeoutError(NetworkError):
    """Request timed out"""
    pass

class ConnectionRefusedError(NetworkError):
    """Connection was refused"""
    pass

class DNSError(NetworkError):
    """DNS resolution failed"""
    pass

# Can catch all network errors or specific ones
try:
    make_request()
except TimeoutError:
    retry_with_longer_timeout()
except NetworkError:
    log_network_issue()
```

---

## Exception Chaining

### Implicit Chaining

When an exception occurs during exception handling, Python automatically chains them:

```python
try:
    try:
        1 / 0
    except ZeroDivisionError:
        raise ValueError("An error occurred")
except ValueError as e:
    print(f"Exception: {e}")
    print(f"Context: {e.__context__}")
```

### Explicit Chaining with `from`

Use `raise ... from ...` to explicitly show causation:

```python
def load_config(filename):
    try:
        with open(filename) as f:
            return json.load(f)
    except FileNotFoundError as e:
        raise ConfigurationError(
            f"Configuration file '{filename}' not found"
        ) from e
    except json.JSONDecodeError as e:
        raise ConfigurationError(
            f"Invalid JSON in configuration file"
        ) from e
```

### Suppressing Context with `from None`

Sometimes you want to replace an exception without showing the original:

```python
try:
    internal_operation()
except InternalError:
    raise UserFacingError("Operation failed") from None
```

This prevents the traceback from showing the internal exception details.

---

## Context Managers and Exception Safety

### The with Statement

Context managers ensure proper resource cleanup even when exceptions occur:

```python
with open("file.txt", "r") as f:
    data = f.read()
    # File automatically closed, even if exception occurs
```

### Creating Custom Context Managers

Using the `contextlib` module:

```python
from contextlib import contextmanager

@contextmanager
def managed_resource():
    resource = acquire_resource()
    try:
        yield resource
    finally:
        release_resource(resource)

# Usage
with managed_resource() as r:
    use_resource(r)
```

Using a class:

```python
class DatabaseConnection:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    def __enter__(self):
        self.connection = connect(self.connection_string)
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            self.connection.close()
        # Return False to propagate exceptions, True to suppress
        return False

# Usage
with DatabaseConnection("postgresql://...") as conn:
    conn.execute("SELECT * FROM users")
```

### Nested Context Managers

Multiple context managers can be combined:

```python
with open("input.txt") as infile, open("output.txt", "w") as outfile:
    for line in infile:
        outfile.write(process(line))
```

Or using `contextlib.ExitStack` for dynamic resource management:

```python
from contextlib import ExitStack

with ExitStack() as stack:
    files = [stack.enter_context(open(f)) for f in filenames]
    # All files will be properly closed
```

---

## Best Practices

### 1. Catch Specific Exceptions

**Bad:**
```python
try:
    operation()
except:  # Catches everything, even KeyboardInterrupt
    handle_error()
```

**Good:**
```python
try:
    operation()
except ValueError:
    handle_value_error()
except TypeError:
    handle_type_error()
```

### 2. Don't Silence Exceptions

**Bad:**
```python
try:
    important_operation()
except Exception:
    pass  # Error is silently ignored
```

**Good:**
```python
try:
    important_operation()
except Exception as e:
    logger.error(f"Operation failed: {e}")
    # Take appropriate action
```

### 3. Use finally for Cleanup

**Bad:**
```python
file = open("data.txt")
try:
    data = file.read()
except IOError:
    print("Error reading file")
file.close()  # Doesn't execute if exception occurs
```

**Good:**
```python
file = open("data.txt")
try:
    data = file.read()
except IOError:
    print("Error reading file")
finally:
    file.close()  # Always executes
```

**Better:**
```python
with open("data.txt") as file:
    data = file.read()
```

### 4. Provide Meaningful Error Messages

**Bad:**
```python
raise ValueError("Invalid input")
```

**Good:**
```python
raise ValueError(
    f"Expected age between 0 and 150, got {age}. "
    f"Please provide a valid age value."
)
```

### 5. Don't Use Exceptions for Control Flow

**Bad:**
```python
try:
    while True:
        item = next(iterator)
        process(item)
except StopIteration:
    pass  # End of iteration
```

**Good:**
```python
for item in iterator:
    process(item)
```

### 6. Log Exceptions Appropriately

```python
import logging

logger = logging.getLogger(__name__)

try:
    critical_operation()
except Exception as e:
    logger.exception("Critical operation failed")
    # This logs the full traceback
```

### 7. Clean Up Resources

Always ensure resources are released:

```python
import contextlib

@contextlib.contextmanager
def transaction(connection):
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
```

### 8. Document Raised Exceptions

```python
def process_file(filename):
    """
    Process the specified file.
    
    Args:
        filename: Path to the file to process
    
    Returns:
        Processed data as a dictionary
    
    Raises:
        FileNotFoundError: If the file doesn't exist
        PermissionError: If the file cannot be read
        ValueError: If the file content is invalid
    """
    with open(filename) as f:
        return parse_data(f.read())
```

---

## Common Pitfalls

### 1. Catching Too Broadly

```python
# Problematic
try:
    result = compute()
except Exception:
    return None  # Hides bugs and unexpected errors
```

### 2. Bare except Clauses

```python
# Very problematic
try:
    operation()
except:  # Catches KeyboardInterrupt, SystemExit, etc.
    pass
```

### 3. Modifying Exception in except Block

```python
# Dangerous
try:
    operation()
except Exception as e:
    e.args = ("Modified message",)  # Loses original info
    raise
```

### 4. Not Re-raising After Logging

```python
# Problematic
try:
    critical_operation()
except Exception as e:
    logger.error(f"Error: {e}")
    # Doesn't re-raise, silently continues
```

### 5. Resource Leaks

```python
# Leaks if exception occurs after open
file = open("data.txt")
risky_operation()  # If this fails, file stays open
file.close()
```

### 6. Catching Exceptions in Loops

```python
# Inefficient and error-prone
for item in items:
    try:
        process(item)
    except ValueError:
        pass  # Individual failures are silent
```

Better approach:

```python
errors = []
for item in items:
    try:
        process(item)
    except ValueError as e:
        errors.append((item, e))

if errors:
    logger.warning(f"Failed to process {len(errors)} items")
```

### 7. Using assert for Validation

```python
# Problematic - can be disabled with -O flag
def withdraw(amount):
    assert amount > 0, "Amount must be positive"
    # Process withdrawal
```

Better:

```python
def withdraw(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    # Process withdrawal
```

### 8. Not Using Context Managers

```python
# Problematic
lock.acquire()
try:
    critical_section()
finally:
    lock.release()
```

Better:

```python
with lock:
    critical_section()
```

---

## Summary

Effective error handling in Python requires:

1. **Understanding the exception hierarchy** to catch appropriate exceptions
2. **Using try-except-finally** blocks for robust error handling
3. **Creating custom exceptions** for domain-specific errors
4. **Using context managers** for resource management
5. **Following best practices** to write maintainable code
6. **Avoiding common pitfalls** that lead to bugs and poor error handling

Remember: the goal of exception handling is not to hide errors, but to handle them gracefully and provide meaningful feedback to users and developers.

---

## Additional Resources

- [Python Official Documentation: Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [PEP 3134: Exception Chaining and Embedded Tracebacks](https://www.python.org/dev/peps/pep-3134/)
- [PEP 654: Exception Groups and except*](https://www.python.org/dev/peps/pep-0654/)
- [Python Exception Handling Best Practices](https://realpython.com/python-exceptions/)
