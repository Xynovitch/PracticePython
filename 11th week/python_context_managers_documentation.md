# Python Context Managers: Comprehensive Documentation

## Table of Contents
1. [Introduction to Context Managers](#introduction-to-context-managers)
2. [The with Statement](#the-with-statement)
3. [How Context Managers Work](#how-context-managers-work)
4. [Creating Context Managers with Classes](#creating-context-managers-with-classes)
5. [Creating Context Managers with @contextmanager](#creating-context-managers-with-contextmanager)
6. [Built-in Context Managers](#built-in-context-managers)
7. [Exception Handling in Context Managers](#exception-handling-in-context-managers)
8. [Multiple Context Managers](#multiple-context-managers)
9. [Advanced Patterns](#advanced-patterns)
10. [Best Practices](#best-practices)
11. [Common Use Cases](#common-use-cases)
12. [Common Pitfalls](#common-pitfalls)
13. [Performance Considerations](#performance-considerations)

---

## Introduction to Context Managers

Context managers are Python objects that enable automatic resource management through the `with` statement. They ensure that resources are properly acquired and released, even when exceptions occur.

### What Problem Do Context Managers Solve?

**The Problem: Manual Resource Management**

```python
# Traditional approach - error-prone
file = open("data.txt", "r")
try:
    data = file.read()
    process(data)
finally:
    file.close()  # Easy to forget
    
# What if you forget the finally block?
file = open("data.txt", "r")
data = file.read()
process(data)  # If this raises exception, file stays open!
file.close()  # Never executes
```

**The Solution: Context Managers**

```python
# Context manager approach - automatic cleanup
with open("data.txt", "r") as file:
    data = file.read()
    process(data)
# File automatically closed, even if exception occurs
```

### Key Benefits

1. **Automatic Resource Management**: Resources are always released
2. **Exception Safety**: Cleanup happens even when exceptions occur
3. **Cleaner Code**: No explicit try-finally blocks needed
4. **Prevents Resource Leaks**: Impossible to forget cleanup
5. **Clear Intent**: Code structure shows resource scope
6. **RAII Pattern**: Resource Acquisition Is Initialization

### The Context Manager Protocol

A context manager is any object that implements two methods:
- `__enter__()`: Setup code, returns resource
- `__exit__()`: Cleanup code, handles exceptions

---

## The with Statement

### Basic Syntax

```python
with expression as variable:
    # Code block that uses the resource
    pass
# Resource automatically cleaned up here
```

### How 'with' Works

```python
# This code:
with open("file.txt") as f:
    content = f.read()

# Is equivalent to:
f = open("file.txt")
f = f.__enter__()  # Setup - returns file object
try:
    content = f.read()  # Your code
finally:
    f.__exit__(None, None, None)  # Cleanup - always runs
```

### Simple Examples

```python
# Example 1: File handling
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())
# File automatically closed

# Example 2: Thread locking
import threading
lock = threading.Lock()

with lock:
    # Critical section - lock is held
    shared_data.append(item)
# Lock automatically released

# Example 3: Database transactions
with database.transaction():
    database.insert(record1)
    database.insert(record2)
# Automatically committed (or rolled back on error)
```

### with Statement Variations

```python
# Without 'as' clause (don't need the resource object)
with lock:
    critical_operation()

# Multiple resources
with open("in.txt") as infile, open("out.txt", "w") as outfile:
    outfile.write(infile.read())

# Nested context managers
with outer_manager() as outer:
    with inner_manager() as inner:
        use_both(outer, inner)

# One-liner (less readable, not recommended)
with open("file.txt") as f: content = f.read()
```

---

## How Context Managers Work

### The Context Manager Protocol

Context managers implement the context manager protocol through two special methods:

#### `__enter__(self)`

```python
def __enter__(self):
    """
    Called when entering the with block.
    
    Returns:
        The resource object (assigned to 'as' variable)
    """
    # Setup code here
    # Acquire resources
    # Initialize state
    return self  # or return some resource object
```

#### `__exit__(self, exc_type, exc_val, exc_tb)`

```python
def __exit__(self, exc_type, exc_val, exc_tb):
    """
    Called when exiting the with block.
    
    Args:
        exc_type: Exception class (None if no exception)
        exc_val: Exception instance (None if no exception)
        exc_tb: Exception traceback (None if no exception)
    
    Returns:
        True to suppress exception, False to propagate it
    """
    # Cleanup code here
    # Release resources
    # Reset state
    return False  # Propagate any exception
```

### Full Example with Protocol

```python
class ManagedResource:
    """Example context manager showing the protocol"""
    
    def __init__(self, name):
        self.name = name
        print(f"1. __init__: Created {self.name}")
    
    def __enter__(self):
        """Setup: Acquire the resource"""
        print(f"2. __enter__: Acquiring {self.name}")
        # Simulate resource acquisition
        self.resource = {"status": "active", "data": []}
        # Return the resource (or self)
        return self.resource
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Cleanup: Release the resource"""
        print(f"4. __exit__: Releasing {self.name}")
        
        # Check if exception occurred
        if exc_type is not None:
            print(f"   Exception occurred: {exc_type.__name__}: {exc_val}")
        
        # Cleanup the resource
        if hasattr(self, 'resource'):
            self.resource["status"] = "closed"
        
        # Return False to propagate exception, True to suppress
        return False

# Usage
print("Starting...")
with ManagedResource("MyResource") as res:
    print(f"3. Inside with block: {res}")
    res["data"].append("item")
print("5. After with block")

# Output:
# Starting...
# 1. __init__: Created MyResource
# 2. __enter__: Acquiring MyResource
# 3. Inside with block: {'status': 'active', 'data': []}
# 4. __exit__: Releasing MyResource
# 5. After with block
```

### Execution Flow

```python
# Detailed execution flow
class DetailedFlow:
    def __init__(self):
        print("A. Object created")
    
    def __enter__(self):
        print("B. Entering context")
        return self
    
    def do_work(self):
        print("D. Doing work")
    
    def __exit__(self, *args):
        print("E. Exiting context")
        return False

# Execution
print("1. Before with")
with DetailedFlow() as obj:  # A, B execute here
    print("C. Inside with")
    obj.do_work()  # D executes
# E executes here, even if exception occurs
print("F. After with")

# Output:
# 1. Before with
# A. Object created
# B. Entering context
# C. Inside with
# D. Doing work
# E. Exiting context
# F. After with
```

---

## Creating Context Managers with Classes

### Basic Class-Based Context Manager

```python
class FileManager:
    """Simple file manager context manager"""
    
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """Open the file and return file object"""
        print(f"Opening {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Close the file"""
        print(f"Closing {self.filename}")
        if self.file:
            self.file.close()
        return False  # Don't suppress exceptions

# Usage
with FileManager("test.txt", "w") as f:
    f.write("Hello, World!")
# File automatically closed
```

### Context Manager with State

```python
class DatabaseConnection:
    """Database connection with transaction support"""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
        self.transaction = None
    
    def __enter__(self):
        """Establish connection and start transaction"""
        print(f"Connecting to {self.connection_string}")
        
        # Simulate connection
        self.connection = {
            "host": self.connection_string,
            "status": "connected"
        }
        
        # Start transaction
        print("Starting transaction")
        self.transaction = {"status": "active", "queries": []}
        
        return self
    
    def execute(self, query):
        """Execute a query"""
        if not self.transaction:
            raise RuntimeError("No active transaction")
        
        print(f"Executing: {query}")
        self.transaction["queries"].append(query)
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Commit or rollback, then close connection"""
        
        if exc_type is None:
            # No exception - commit
            print("Committing transaction")
            if self.transaction:
                self.transaction["status"] = "committed"
        else:
            # Exception occurred - rollback
            print(f"Rolling back transaction due to {exc_type.__name__}")
            if self.transaction:
                self.transaction["status"] = "rolled back"
        
        # Close connection
        print("Closing connection")
        if self.connection:
            self.connection["status"] = "closed"
        
        return False  # Propagate exception

# Usage - successful transaction
print("Test 1: Successful transaction")
with DatabaseConnection("localhost:5432") as db:
    db.execute("INSERT INTO users VALUES (1, 'Alice')")
    db.execute("INSERT INTO users VALUES (2, 'Bob')")
print()

# Usage - failed transaction
print("Test 2: Failed transaction")
try:
    with DatabaseConnection("localhost:5432") as db:
        db.execute("INSERT INTO users VALUES (3, 'Charlie')")
        raise ValueError("Something went wrong")
        db.execute("This won't execute")
except ValueError:
    print("Exception caught")
```

### Reusable Context Manager

```python
class Timer:
    """Reusable timer context manager"""
    
    def __init__(self, name="Operation"):
        self.name = name
        self.start_time = None
        self.end_time = None
        self.elapsed = None
    
    def __enter__(self):
        """Start timing"""
        import time
        print(f"Starting: {self.name}")
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop timing and print result"""
        import time
        self.end_time = time.time()
        self.elapsed = self.end_time - self.start_time
        
        if exc_type is None:
            print(f"Completed: {self.name} in {self.elapsed:.4f} seconds")
        else:
            print(f"Failed: {self.name} after {self.elapsed:.4f} seconds")
        
        return False

# Reuse the same timer class multiple times
with Timer("Database query"):
    # Simulate work
    sum(range(1000000))

with Timer("File processing"):
    # Simulate more work
    [x**2 for x in range(100000)]
```

### Context Manager with Cleanup on Exception

```python
class TemporaryFile:
    """Context manager that cleans up even on exception"""
    
    def __init__(self, filename):
        self.filename = filename
        self.file = None
        self.created = False
    
    def __enter__(self):
        """Create and open temporary file"""
        import os
        print(f"Creating temporary file: {self.filename}")
        
        # Create the file
        self.file = open(self.filename, "w+")
        self.created = True
        
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Close and delete temporary file"""
        import os
        
        # Close file if open
        if self.file:
            print(f"Closing file: {self.filename}")
            self.file.close()
        
        # Delete file if it was created
        if self.created and os.path.exists(self.filename):
            print(f"Deleting temporary file: {self.filename}")
            os.remove(self.filename)
        
        return False

# Usage - file deleted even on exception
try:
    with TemporaryFile("temp.txt") as f:
        f.write("Temporary data")
        f.flush()
        raise RuntimeError("Simulated error")
except RuntimeError:
    print("Error handled, but file still cleaned up")
```

---

## Creating Context Managers with @contextmanager

The `contextlib.contextmanager` decorator provides a simpler way to create context managers using generator functions.

### Basic Generator-Based Context Manager

```python
from contextlib import contextmanager

@contextmanager
def simple_context():
    """Simple context manager using decorator"""
    # Setup code (before yield)
    print("Entering context")
    
    try:
        yield  # Control passes to with block here
    finally:
        # Cleanup code (after yield)
        # This always runs, even on exception
        print("Exiting context")

# Usage
with simple_context():
    print("Inside context")
# Output:
# Entering context
# Inside context
# Exiting context
```

### Context Manager with Return Value

```python
from contextlib import contextmanager

@contextmanager
def managed_resource(name):
    """Context manager that yields a resource"""
    # Setup
    print(f"Acquiring {name}")
    resource = {"name": name, "status": "active"}
    
    try:
        # Yield the resource to the with block
        yield resource
    finally:
        # Cleanup (always runs)
        print(f"Releasing {name}")
        resource["status"] = "released"

# Usage
with managed_resource("Database") as db:
    print(f"Using: {db['name']}")
    print(f"Status: {db['status']}")
# Output:
# Acquiring Database
# Using: Database
# Status: active
# Releasing Database
```

### Context Manager with Exception Handling

```python
from contextlib import contextmanager

@contextmanager
def error_handling_context():
    """Context manager with explicit error handling"""
    print("Setup")
    
    try:
        yield
        # If we get here, no exception occurred
        print("Success - no exceptions")
    except ValueError as e:
        # Handle specific exception
        print(f"Caught ValueError: {e}")
        # Don't re-raise - exception is suppressed
    except Exception as e:
        # Handle other exceptions
        print(f"Caught exception: {type(e).__name__}: {e}")
        raise  # Re-raise to propagate
    finally:
        # Always runs
        print("Cleanup")

# Test 1: No exception
print("Test 1: No exception")
with error_handling_context():
    print("Normal operation")
print()

# Test 2: ValueError (suppressed)
print("Test 2: ValueError")
with error_handling_context():
    raise ValueError("This is caught and suppressed")
print()

# Test 3: RuntimeError (propagated)
print("Test 3: RuntimeError")
try:
    with error_handling_context():
        raise RuntimeError("This is caught and re-raised")
except RuntimeError as e:
    print(f"Exception propagated: {e}")
```

### Comparison: Class vs Generator

```python
from contextlib import contextmanager

# Approach 1: Class-based
class ClassContext:
    def __enter__(self):
        print("Class: Entering")
        return "class resource"
    
    def __exit__(self, *args):
        print("Class: Exiting")
        return False

# Approach 2: Generator-based
@contextmanager
def generator_context():
    print("Generator: Entering")
    try:
        yield "generator resource"
    finally:
        print("Generator: Exiting")

# Both work the same way
print("Using class-based:")
with ClassContext() as resource:
    print(f"Got: {resource}")
print()

print("Using generator-based:")
with generator_context() as resource:
    print(f"Got: {resource}")
```

### Advanced Generator Context Manager

```python
from contextlib import contextmanager
import time

@contextmanager
def timed_operation(name, log_func=print):
    """Advanced context manager with timing and logging"""
    # Setup
    start_time = time.time()
    log_func(f"[{name}] Starting...")
    
    # Track if operation succeeded
    success = False
    
    try:
        # Yield control to with block
        yield
        # If we get here, no exception occurred
        success = True
    except Exception as e:
        # Log the error
        log_func(f"[{name}] Error: {type(e).__name__}: {e}")
        raise  # Re-raise the exception
    finally:
        # Always runs - compute elapsed time
        elapsed = time.time() - start_time
        
        if success:
            log_func(f"[{name}] Completed successfully in {elapsed:.2f}s")
        else:
            log_func(f"[{name}] Failed after {elapsed:.2f}s")

# Usage
with timed_operation("Data Processing"):
    time.sleep(0.1)  # Simulate work
    result = sum(range(1000000))

print()

# With exception
try:
    with timed_operation("Risky Operation"):
        time.sleep(0.05)
        raise ValueError("Something went wrong")
except ValueError:
    pass
```

---

## Built-in Context Managers

Python provides many built-in context managers for common operations.

### File Operations

```python
# Reading files
with open("input.txt", "r") as file:
    content = file.read()
# File automatically closed

# Writing files
with open("output.txt", "w") as file:
    file.write("Hello, World!")
# File automatically flushed and closed

# Binary files
with open("image.png", "rb") as file:
    data = file.read()

# Appending
with open("log.txt", "a") as file:
    file.write("Log entry\n")
```

### Thread Synchronization

```python
import threading

# Lock
lock = threading.Lock()
with lock:
    # Critical section - only one thread at a time
    shared_resource += 1

# RLock (reentrant lock)
rlock = threading.RLock()
with rlock:
    with rlock:  # Can acquire same lock multiple times
        nested_operation()

# Semaphore
semaphore = threading.Semaphore(3)  # Allow 3 concurrent accesses
with semaphore:
    limited_resource_operation()

# Condition
condition = threading.Condition()
with condition:
    while not ready:
        condition.wait()
    process_data()
```

### Decimal Context

```python
from decimal import Decimal, localcontext

# Temporarily change decimal precision
with localcontext() as ctx:
    ctx.prec = 50  # 50 digits of precision
    result = Decimal(1) / Decimal(7)
    print(result)
# Precision restored to default
```

### Redirecting Output

```python
import sys
from contextlib import redirect_stdout, redirect_stderr
import io

# Capture stdout
output = io.StringIO()
with redirect_stdout(output):
    print("This goes to StringIO")
    print("Not to console")

captured = output.getvalue()
print(f"Captured: {captured}")

# Redirect to file
with open("output.log", "w") as f:
    with redirect_stdout(f):
        print("This goes to file")
```

### Suppressing Exceptions

```python
from contextlib import suppress

# Suppress FileNotFoundError
with suppress(FileNotFoundError):
    os.remove("file_that_might_not_exist.txt")
# No exception raised if file doesn't exist

# Suppress multiple exception types
with suppress(KeyError, AttributeError):
    result = data[key].attribute
# Exceptions are silently ignored
```

### Closing Resources

```python
from contextlib import closing

# Ensure close() is called
class MyResource:
    def close(self):
        print("Resource closed")

with closing(MyResource()) as resource:
    # Use resource
    pass
# close() automatically called
```

### Null Context Manager

```python
from contextlib import nullcontext

# Conditionally use context manager
def process_file(filename, use_lock=True):
    # Use lock if requested, otherwise nullcontext (does nothing)
    lock_context = threading.Lock() if use_lock else nullcontext()
    
    with lock_context:
        # Process file
        pass
```

---

## Exception Handling in Context Managers

### Propagating Exceptions

```python
class PropagatingContext:
    """Context manager that propagates exceptions"""
    
    def __enter__(self):
        print("Entering")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Exiting with exception: {exc_type}")
        # Return False (or None) to propagate exception
        return False

try:
    with PropagatingContext():
        print("Inside")
        raise ValueError("Error!")
except ValueError as e:
    print(f"Caught: {e}")

# Output:
# Entering
# Inside
# Exiting with exception: <class 'ValueError'>
# Caught: Error!
```

### Suppressing Exceptions

```python
class SuppressingContext:
    """Context manager that suppresses exceptions"""
    
    def __enter__(self):
        print("Entering")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            print(f"Suppressing {exc_type.__name__}: {exc_val}")
        # Return True to suppress exception
        return True

# No exception is raised outside the with block
with SuppressingContext():
    print("Inside")
    raise ValueError("This error is suppressed")

print("Execution continues")

# Output:
# Entering
# Inside
# Suppressing ValueError: This error is suppressed
# Execution continues
```

### Selective Exception Handling

```python
class SelectiveContext:
    """Context manager that handles some exceptions"""
    
    def __enter__(self):
        print("Entering")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            # No exception
            print("Clean exit")
            return False
        
        if exc_type is ValueError:
            # Handle ValueError
            print(f"Handling ValueError: {exc_val}")
            return True  # Suppress
        
        # Let other exceptions propagate
        print(f"Propagating {exc_type.__name__}")
        return False

# ValueError is suppressed
with SelectiveContext():
    raise ValueError("This is handled")
print("Continued after ValueError\n")

# RuntimeError is propagated
try:
    with SelectiveContext():
        raise RuntimeError("This is propagated")
except RuntimeError as e:
    print(f"Caught: {e}")
```

### Exception Transformation

```python
from contextlib import contextmanager

@contextmanager
def transform_exceptions():
    """Transform one exception type to another"""
    try:
        yield
    except KeyError as e:
        # Transform KeyError to ValueError
        raise ValueError(f"Key not found: {e}") from e
    except FileNotFoundError as e:
        # Transform to RuntimeError
        raise RuntimeError(f"File error: {e}") from e

# KeyError becomes ValueError
try:
    with transform_exceptions():
        data = {}
        value = data["missing_key"]
except ValueError as e:
    print(f"Caught transformed exception: {e}")
```

### Logging Exceptions

```python
from contextlib import contextmanager
import traceback

@contextmanager
def logged_operation(operation_name):
    """Log all exceptions before propagating"""
    try:
        yield
    except Exception as e:
        # Log the exception with full traceback
        print(f"[ERROR] {operation_name} failed:")
        print(f"  Exception: {type(e).__name__}: {e}")
        print(f"  Traceback:")
        traceback.print_exc()
        # Re-raise to propagate
        raise

try:
    with logged_operation("Database query"):
        result = 10 / 0
except ZeroDivisionError:
    print("\nException was logged and propagated")
```

---

## Multiple Context Managers

### Sequential Context Managers

```python
# Nested with statements
with open("input.txt") as infile:
    with open("output.txt", "w") as outfile:
        content = infile.read()
        outfile.write(content.upper())

# Multiple context managers in one statement
with open("input.txt") as infile, open("output.txt", "w") as outfile:
    content = infile.read()
    outfile.write(content.upper())
```

### Using ExitStack

```python
from contextlib import ExitStack

# Dynamic number of context managers
def process_files(filenames):
    """Process multiple files with ExitStack"""
    with ExitStack() as stack:
        # Open all files and register them with stack
        files = [stack.enter_context(open(fname)) for fname in filenames]
        
        # Process all files
        for file in files:
            print(f"Processing {file.name}")
            content = file.read()
            # Process content
        
        # All files automatically closed when exiting

# Usage
process_files(["file1.txt", "file2.txt", "file3.txt"])
```

### ExitStack with Cleanup Callbacks

```python
from contextlib import ExitStack

def complex_operation():
    """ExitStack with various cleanup operations"""
    with ExitStack() as stack:
        # Add a file context manager
        file = stack.enter_context(open("data.txt", "w"))
        
        # Add a cleanup callback
        stack.callback(print, "Cleanup callback executed")
        
        # Add another callback with arguments
        def cleanup_temp(filename):
            print(f"Cleaning up {filename}")
            # os.remove(filename)
        
        stack.callback(cleanup_temp, "temp.txt")
        
        # Do work
        file.write("Data")
        
        # All cleanup happens in reverse order

complex_operation()
# Output:
# Cleaning up temp.txt
# Cleanup callback executed
# (file is closed)
```

### Conditional Context Managers

```python
from contextlib import ExitStack, nullcontext

def conditional_locking(use_lock=True):
    """Conditionally use a lock"""
    import threading
    
    with ExitStack() as stack:
        if use_lock:
            stack.enter_context(threading.Lock())
        
        # Critical section (locked only if use_lock=True)
        print("In critical section")

# Alternative using nullcontext
def conditional_locking_v2(use_lock=True):
    import threading
    lock = threading.Lock() if use_lock else nullcontext()
    
    with lock:
        print("In critical section")
```

### Nested Resource Management

```python
from contextlib import contextmanager

@contextmanager
def database_connection(db_name):
    """Simulated database connection"""
    print(f"Connecting to {db_name}")
    conn = {"db": db_name, "status": "connected"}
    try:
        yield conn
    finally:
        print(f"Disconnecting from {db_name}")
        conn["status"] = "disconnected"

@contextmanager
def database_transaction(conn):
    """Simulated database transaction"""
    print("Starting transaction")
    transaction = {"status": "active"}
    try:
        yield transaction
        print("Committing transaction")
        transaction["status"] = "committed"
    except Exception:
        print("Rolling back transaction")
        transaction["status"] = "rolled back"
        raise

# Nested context managers
with database_connection("users_db") as conn:
    with database_transaction(conn) as txn:
        # Do database operations
        print("Executing queries")

# Output:
# Connecting to users_db
# Starting transaction
# Executing queries
# Committing transaction
# Disconnecting from users_db
```

---

## Advanced Patterns

### Reentrant Context Manager

```python
import threading

class ReentrantContext:
    """Context manager that can be entered multiple times"""
    
    def __init__(self):
        self.lock = threading.RLock()  # Reentrant lock
        self.level = 0
    
    def __enter__(self):
        self.lock.acquire()
        self.level += 1
        print(f"Entered (level {self.level})")
        return self
    
    def __exit__(self, *args):
        self.level -= 1
        print(f"Exited (level {self.level})")
        self.lock.release()
        return False

# Can be entered multiple times by same thread
context = ReentrantContext()

with context:
    print("First level")
    with context:
        print("Second level (nested)")
        with context:
            print("Third level")

# Output:
# Entered (level 1)
# First level
# Entered (level 2)
# Second level (nested)
# Entered (level 3)
# Third level
# Exited (level 2)
# Exited (level 1)
# Exited (level 0)
```

### Context Manager Factory

```python
from contextlib import contextmanager

class ResourcePool:
    """Pool of resources with context manager factory"""
    
    def __init__(self, size):
        self.pool = [f"Resource-{i}" for i in range(size)]
        self.in_use = set()
    
    @contextmanager
    def acquire(self):
        """Context manager to acquire a resource from pool"""
        # Acquire resource
        if not self.pool:
            raise RuntimeError("No resources available")
        
        resource = self.pool.pop()
        self.in_use.add(resource)
        print(f"Acquired: {resource}")
        
        try:
            yield resource
        finally:
            # Release resource
            print(f"Released: {resource}")
            self.in_use.remove(resource)
            self.pool.append(resource)

# Usage
pool = ResourcePool(3)

with pool.acquire() as res1:
    print(f"Using {res1}")
    
    with pool.acquire() as res2:
        print(f"Using {res2}")
        
        with pool.acquire() as res3:
            print(f"Using {res3}")
            # All resources in use

# All resources released and back in pool
```

### Async Context Manager

```python
# Async context managers use __aenter__ and __aexit__
class AsyncResource:
    """Async context manager example"""
    
    async def __aenter__(self):
        """Async setup"""
        print("Async: Acquiring resource")
        # Simulate async operation
        await asyncio.sleep(0.1)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async cleanup"""
        print("Async: Releasing resource")
        # Simulate async operation
        await asyncio.sleep(0.1)
        return False

# Usage with async/await
async def async_example():
    async with AsyncResource() as resource:
        print("Using async resource")
        await asyncio.sleep(0.1)

# Run with asyncio
# asyncio.run(async_example())
```

### Parameterized Context Manager

```python
from contextlib import contextmanager

@contextmanager
def temporary_setting(obj, attr, value):
    """Temporarily change an object attribute"""
    # Save original value
    original = getattr(obj, attr)
    print(f"Changing {attr} from {original} to {value}")
    
    # Set new value
    setattr(obj, attr, value)
    
    try:
        yield obj
    finally:
        # Restore original value
        setattr(obj, attr, original)
        print(f"Restored {attr} to {original}")

# Usage
class Config:
    debug = False
    timeout = 30

config = Config()

print(f"Initial debug: {config.debug}")

with temporary_setting(config, "debug", True):
    print(f"Temporary debug: {config.debug}")
    # Do debugging operations

print(f"Final debug: {config.debug}")
```

### Context Manager Decorator

```python
from contextlib import contextmanager
from functools import wraps

def with_context(context_manager_func):
    """Decorator that wraps function in a context manager"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            with context_manager_func():
                return func(*args, **kwargs)
        return wrapper
    return decorator

@contextmanager
def timing_context():
    """Context manager for timing"""
    import time
    start = time.time()
    yield
    elapsed = time.time() - start
    print(f"Elapsed: {elapsed:.4f}s")

@with_context(timing_context)
def slow_function():
    """Function automatically timed"""
    import time
    time.sleep(0.1)
    return "Done"

# Call function - automatically wrapped in timing context
result = slow_function()
```

---

## Best Practices

### 1. Always Use Context Managers for Resources

```python
# ❌ BAD: Manual resource management
file = open("data.txt")
data = file.read()
file.close()  # Easy to forget

# ✓ GOOD: Context manager ensures cleanup
with open("data.txt") as file:
    data = file.read()
# File automatically closed
```

### 2. Keep Context Managers Focused

```python
# ❌ BAD: Doing too much in context manager
class OvercomplicatedContext:
    def __enter__(self):
        self.setup_database()
        self.start_server()
        self.initialize_cache()
        self.connect_to_api()
        # Too many responsibilities
        return self

# ✓ GOOD: Separate context managers
with database_connection() as db:
    with cache_manager() as cache:
        with api_client() as api:
            # Clear responsibilities
            pass
```

### 3. Use @contextmanager for Simple Cases

```python
# ❌ VERBOSE: Full class for simple context
class SimpleContext:
    def __enter__(self):
        print("Start")
        return self
    
    def __exit__(self, *args):
        print("End")
        return False

# ✓ CONCISE: Generator-based
from contextlib import contextmanager

@contextmanager
def simple_context():
    print("Start")
    try:
        yield
    finally:
        print("End")
```

### 4. Always Handle Cleanup in finally

```python
# ❌ BAD: Cleanup not guaranteed
@contextmanager
def bad_context():
    resource = acquire_resource()
    yield resource
    release_resource(resource)  # Won't run if exception occurs!

# ✓ GOOD: Cleanup in finally block
@contextmanager
def good_context():
    resource = acquire_resource()
    try:
        yield resource
    finally:
        release_resource(resource)  # Always runs
```

### 5. Return Useful Objects from __enter__

```python
# ❌ BAD: Not returning anything useful
class BadContext:
    def __enter__(self):
        self.setup()
        return None  # Not helpful

# ✓ GOOD: Return the resource
class GoodContext:
    def __enter__(self):
        self.resource = self.setup()
        return self.resource  # User can use 'with ... as res:'
```

### 6. Document Context Manager Behavior

```python
from contextlib import contextmanager

@contextmanager
def well_documented_context(param):
    """Context manager for X operation.
    
    Args:
        param: Description of parameter
    
    Yields:
        resource: The managed resource object
    
    Raises:
        ValueError: If param is invalid
    
    Example:
        with well_documented_context("config") as resource:
            resource.do_something()
    """
    # Implementation
    pass
```

### 7. Use ExitStack for Dynamic Resources

```python
from contextlib import ExitStack

# ✓ GOOD: Handle dynamic number of resources
def process_dynamic_files(filenames):
    with ExitStack() as stack:
        files = [stack.enter_context(open(f)) for f in filenames]
        # Process files
        for file in files:
            content = file.read()
    # All files automatically closed
```

### 8. Avoid Side Effects in __init__

```python
# ❌ BAD: Side effects in __init__
class BadContext:
    def __init__(self):
        self.resource = acquire_resource()  # Side effect!
        # Resource acquired even if never used in 'with'

# ✓ GOOD: Side effects in __enter__
class GoodContext:
    def __init__(self):
        self.resource = None  # No side effects
    
    def __enter__(self):
        self.resource = acquire_resource()  # Acquired only when used
        return self.resource
```

---

## Common Use Cases

### Use Case 1: File Operations

```python
# Reading files
with open("input.txt", "r") as file:
    content = file.read()
    lines = content.splitlines()

# Writing files
with open("output.txt", "w") as file:
    file.write("Line 1\n")
    file.write("Line 2\n")

# Copying files
with open("source.txt", "r") as src, open("dest.txt", "w") as dst:
    dst.write(src.read())

# Processing large files line by line
with open("large_file.txt", "r") as file:
    for line in file:  # Memory efficient
        process(line.strip())
```

### Use Case 2: Database Transactions

```python
from contextlib import contextmanager

@contextmanager
def transaction(connection):
    """Database transaction context manager"""
    cursor = connection.cursor()
    try:
        yield cursor
        connection.commit()  # Commit on success
        print("Transaction committed")
    except Exception as e:
        connection.rollback()  # Rollback on error
        print(f"Transaction rolled back: {e}")
        raise
    finally:
        cursor.close()

# Usage
with transaction(db_connection) as cursor:
    cursor.execute("INSERT INTO users VALUES (?, ?)", (1, "Alice"))
    cursor.execute("INSERT INTO users VALUES (?, ?)", (2, "Bob"))
# Automatically committed or rolled back
```

### Use Case 3: Thread Locking

```python
import threading

# Protecting shared resource
lock = threading.Lock()
shared_counter = 0

def increment():
    global shared_counter
    with lock:
        # Only one thread at a time
        temp = shared_counter
        shared_counter = temp + 1

# Multiple threads safely incrementing
threads = [threading.Thread(target=increment) for _ in range(10)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Final counter: {shared_counter}")
```

### Use Case 4: Temporary Directory

```python
import os
import tempfile
from contextlib import contextmanager

@contextmanager
def temporary_directory():
    """Create and cleanup temporary directory"""
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    print(f"Created temp dir: {temp_dir}")
    
    try:
        yield temp_dir
    finally:
        # Cleanup
        import shutil
        shutil.rmtree(temp_dir, ignore_errors=True)
        print(f"Removed temp dir: {temp_dir}")

# Usage
with temporary_directory() as temp_dir:
    # Create files in temp directory
    file_path = os.path.join(temp_dir, "data.txt")
    with open(file_path, "w") as f:
        f.write("Temporary data")
    
    # Use the files
    print(f"Working in: {temp_dir}")

# Directory and all contents deleted
```

### Use Case 5: Changing Directory

```python
import os
from contextlib import contextmanager

@contextmanager
def change_dir(path):
    """Temporarily change working directory"""
    original_dir = os.getcwd()
    os.chdir(path)
    print(f"Changed to: {path}")
    
    try:
        yield
    finally:
        os.chdir(original_dir)
        print(f"Restored to: {original_dir}")

# Usage
print(f"Current: {os.getcwd()}")

with change_dir("/tmp"):
    print(f"Inside: {os.getcwd()}")
    # Do work in /tmp

print(f"After: {os.getcwd()}")
```

### Use Case 6: Timing Operations

```python
import time
from contextlib import contextmanager

@contextmanager
def timer(description="Operation"):
    """Time a block of code"""
    start = time.time()
    print(f"[{description}] Starting...")
    
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"[{description}] Completed in {elapsed:.3f} seconds")

# Usage
with timer("Database query"):
    # Simulate work
    time.sleep(0.5)

with timer("File processing"):
    # Simulate work
    time.sleep(0.3)
```

### Use Case 7: Environment Variables

```python
import os
from contextlib import contextmanager

@contextmanager
def env_variable(key, value):
    """Temporarily set environment variable"""
    # Save original value
    original = os.environ.get(key)
    
    # Set new value
    os.environ[key] = value
    print(f"Set {key}={value}")
    
    try:
        yield
    finally:
        # Restore original value
        if original is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = original
        print(f"Restored {key}")

# Usage
with env_variable("DEBUG", "true"):
    print(f"DEBUG={os.environ.get('DEBUG')}")
    # Run code with DEBUG=true

print(f"DEBUG={os.environ.get('DEBUG')}")  # Original value
```

### Use Case 8: Suppressing Output

```python
import sys
from contextlib import contextmanager
import io

@contextmanager
def suppress_output():
    """Suppress stdout and stderr"""
    # Save original streams
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    
    # Redirect to null
    sys.stdout = io.StringIO()
    sys.stderr = io.StringIO()
    
    try:
        yield
    finally:
        # Restore original streams
        sys.stdout = old_stdout
        sys.stderr = old_stderr

# Usage
print("This is visible")

with suppress_output():
    print("This is hidden")
    print("This is also hidden", file=sys.stderr)

print("This is visible again")
```

---

## Common Pitfalls

### Pitfall 1: Forgetting to Return from __enter__

```python
# ❌ WRONG: Not returning anything
class BadContext:
    def __enter__(self):
        self.resource = "resource"
        # Forgot to return!
    
    def __exit__(self, *args):
        return False

# This gives you None
with BadContext() as res:
    print(res)  # None

# ✓ CORRECT: Return the resource
class GoodContext:
    def __enter__(self):
        self.resource = "resource"
        return self.resource  # Return it!
    
    def __exit__(self, *args):
        return False

with GoodContext() as res:
    print(res)  # "resource"
```

### Pitfall 2: Not Using try-finally in Generator

```python
# ❌ WRONG: Cleanup might not run
from contextlib import contextmanager

@contextmanager
def bad_context():
    resource = acquire()
    yield resource
    release(resource)  # Won't run if exception occurs!

# ✓ CORRECT: Use try-finally
@contextmanager
def good_context():
    resource = acquire()
    try:
        yield resource
    finally:
        release(resource)  # Always runs
```

### Pitfall 3: Swallowing All Exceptions

```python
# ❌ WRONG: Swallowing all exceptions
class BadContext:
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Always return True - suppresses ALL exceptions
        return True  # Dangerous!

# This exception is silently swallowed
with BadContext():
    raise ValueError("This is hidden!")
# No exception raised

# ✓ CORRECT: Only suppress specific exceptions
class GoodContext:
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is ValueError:
            print(f"Handled: {exc_val}")
            return True  # Suppress only ValueError
        return False  # Propagate other exceptions
```

### Pitfall 4: Modifying Exception in __exit__

```python
# ❌ WRONG: Modifying exception state
class BadContext:
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_val:
            exc_val.args = ("Modified",)  # Don't do this!
        return False

# ✓ CORRECT: Create new exception if needed
class GoodContext:
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            # Don't modify original, raise new if needed
            raise RuntimeError("Context error") from exc_val
```

### Pitfall 5: Side Effects in __init__

```python
# ❌ WRONG: Acquiring resources in __init__
class BadContext:
    def __init__(self, filename):
        self.file = open(filename)  # Opens immediately!
        # File opened even if never used with 'with'

# ✓ CORRECT: Acquire in __enter__
class GoodContext:
    def __init__(self, filename):
        self.filename = filename
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename)  # Opens when needed
        return self.file
```

### Pitfall 6: Not Being Reentrant When Expected

```python
# ❌ PROBLEM: Not reentrant when it should be
class NonReentrantContext:
    def __init__(self):
        self.entered = False
    
    def __enter__(self):
        if self.entered:
            raise RuntimeError("Already entered!")
        self.entered = True
    
    def __exit__(self, *args):
        self.entered = False

# This fails
ctx = NonReentrantContext()
with ctx:
    with ctx:  # RuntimeError!
        pass

# ✓ CORRECT: Make it reentrant if needed
import threading

class ReentrantContext:
    def __init__(self):
        self.lock = threading.RLock()  # Reentrant lock
        self.count = 0
    
    def __enter__(self):
        self.lock.acquire()
        self.count += 1
    
    def __exit__(self, *args):
        self.count -= 1
        self.lock.release()
```

### Pitfall 7: Leaking Resources on Exception in __enter__

```python
# ❌ WRONG: Resource leak if __enter__ fails partway
class BadContext:
    def __enter__(self):
        self.file1 = open("file1.txt")
        self.file2 = open("file2.txt")  # If this fails, file1 leaks!
        return self

# ✓ CORRECT: Handle cleanup in __enter__ too
class GoodContext:
    def __enter__(self):
        self.file1 = None
        self.file2 = None
        
        try:
            self.file1 = open("file1.txt")
            self.file2 = open("file2.txt")
            return self
        except:
            # Cleanup on error
            if self.file1:
                self.file1.close()
            raise
    
    def __exit__(self, *args):
        if self.file1:
            self.file1.close()
        if self.file2:
            self.file2.close()
```

### Pitfall 8: Using 'with' for Control Flow

```python
# ❌ WRONG: Using 'with' just for control flow
class ControlFlowContext:
    def __init__(self, condition):
        self.condition = condition
    
    def __enter__(self):
        return self.condition
    
    def __exit__(self, *args):
        return False

# This is confusing
with ControlFlowContext(x > 10) as should_process:
    if should_process:
        process()

# ✓ CORRECT: Use normal if statement
if x > 10:
    process()
```

---

## Performance Considerations

### Context Manager Overhead

```python
import time

# Measure context manager overhead
def measure_overhead():
    iterations = 1000000
    
    # Without context manager
    start = time.time()
    for _ in range(iterations):
        pass
    baseline = time.time() - start
    
    # With context manager
    @contextmanager
    def simple():
        yield
    
    start = time.time()
    for _ in range(iterations):
        with simple():
            pass
    with_cm = time.time() - start
    
    overhead = (with_cm - baseline) / iterations * 1000000
    print(f"Context manager overhead: ~{overhead:.2f} microseconds per call")

# Context manager overhead is minimal for resource management
```

### When to Avoid Context Managers

```python
# ❌ UNNECESSARY: Context manager for trivial operations
@contextmanager
def unnecessary():
    x = 1
    yield x

with unnecessary() as x:
    print(x)

# ✓ BETTER: Just use the value directly
x = 1
print(x)

# ✓ USE context managers when:
# - Managing resources (files, locks, connections)
# - Setup/teardown is required
# - Exception safety is important
# - Temporarily changing state
```

### Efficient Resource Pooling

```python
from contextlib import contextmanager
from queue import Queue

class ResourcePool:
    """Efficient resource pool with context manager"""
    
    def __init__(self, factory, size):
        self.pool = Queue(maxsize=size)
        for _ in range(size):
            self.pool.put(factory())
    
    @contextmanager
    def acquire(self, timeout=None):
        """Get resource from pool"""
        resource = self.pool.get(timeout=timeout)
        try:
            yield resource
        finally:
            self.pool.put(resource)  # Return to pool

# Reuse expensive resources
pool = ResourcePool(lambda: create_expensive_resource(), size=10)

def process_item(item):
    with pool.acquire() as resource:
        resource.process(item)
```

---

## Summary

### Key Concepts

1. **Context managers** automate resource management
2. **`with` statement** ensures cleanup happens
3. **`__enter__` and `__exit__`** define the protocol
4. **@contextmanager** simplifies creation
5. **Exception safety** is guaranteed
6. **Multiple resources** can be managed together

### When to Use Context Managers

✓ File operations
✓ Network connections
✓ Database transactions
✓ Locks and synchronization
✓ Temporary state changes
✓ Resource pooling
✓ Timing and profiling
✓ Exception suppression

### Quick Reference

```python
# Class-based
class MyContext:
    def __enter__(self):
        # Setup
        return resource
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Cleanup
        return False  # Propagate exceptions

# Generator-based
@contextmanager
def my_context():
    # Setup
    try:
        yield resource
    finally:
        # Cleanup
        pass

# Usage
with my_context() as resource:
    # Use resource
    pass
```

### Best Practices

1. Always use context managers for resources
2. Put cleanup in `finally` blocks
3. Return useful objects from `__enter__`
4. Document exception handling behavior
5. Use `@contextmanager` for simple cases
6. Use `ExitStack` for dynamic resources
7. Avoid side effects in `__init__`
8. Make reentrant when appropriate

---

## Additional Resources

- [Python Official Documentation: Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers)
- [PEP 343: The "with" Statement](https://www.python.org/dev/peps/pep-0343/)
- [contextlib Module Documentation](https://docs.python.org/3/library/contextlib.html)
- [Real Python: Context Managers](https://realpython.com/python-with-statement/)

---

**Remember**: Context managers are Python's elegant solution for resource management. They make your code cleaner, safer, and more maintainable by ensuring resources are always properly acquired and released, even when exceptions occur.
