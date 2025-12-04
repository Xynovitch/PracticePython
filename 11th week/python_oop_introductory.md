# Python OOP - Introductory Level

## Table of Contents
1. [Introduction to Object-Oriented Programming](#introduction-to-object-oriented-programming)
2. [Classes and Objects](#classes-and-objects)
3. [Attributes](#attributes)
4. [Methods](#methods)
5. [The Constructor (__init__)](#the-constructor-__init__)
6. [The self Parameter](#the-self-parameter)
7. [Instance vs Class Attributes](#instance-vs-class-attributes)
8. [Basic Encapsulation](#basic-encapsulation)
9. [String Representation](#string-representation)
10. [Practical Examples](#practical-examples)

---

## Introduction to Object-Oriented Programming

**Object-Oriented Programming (OOP)** is a programming paradigm that organizes code around "objects" rather than functions and logic. An object is a self-contained unit that combines data (attributes) and behavior (methods).

### Why Use OOP?

- **Organization**: Groups related data and functions together
- **Reusability**: Write code once and reuse it multiple times
- **Modularity**: Break complex problems into smaller, manageable pieces
- **Maintainability**: Easier to update and modify code
- **Real-world modeling**: Maps naturally to real-world entities

### Core OOP Concepts (Brief Overview)

1. **Encapsulation**: Bundling data and methods that work on that data
2. **Abstraction**: Hiding complex implementation details
3. **Inheritance**: Creating new classes based on existing ones
4. **Polymorphism**: Using a single interface for different data types

At the introductory level, we'll focus primarily on **classes**, **objects**, and **encapsulation**.

---

## Classes and Objects

### What is a Class?

A **class** is a blueprint or template for creating objects. It defines:
- **Attributes**: Variables that hold data
- **Methods**: Functions that define behaviors

Think of a class as a cookie cutter and objects as the cookies made from it.

### What is an Object?

An **object** (also called an **instance**) is a concrete realization of a class. When you create an object, you're creating a specific instance with its own unique data.

### Creating a Simple Class

```python
class Dog:
    pass  # Empty class for now
```

### Creating Objects (Instantiation)

```python
# Creating instances of the Dog class
dog1 = Dog()
dog2 = Dog()
```

Each object (`dog1` and `dog2`) is independent and can have its own attributes.

---

## Attributes

**Attributes** are variables that belong to a class or object. They store data about the object.

### Instance Attributes

Instance attributes are unique to each object. They are typically defined in the `__init__` method.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute

# Creating objects with different attributes
dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

print(dog1.name)  # Output: Buddy
print(dog2.age)   # Output: 5
```

### Class Attributes

Class attributes are shared by all instances of a class. They are defined directly in the class body.

```python
class Dog:
    species = "Canis familiaris"  # Class attribute
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

print(dog1.species)  # Output: Canis familiaris
print(dog2.species)  # Output: Canis familiaris
```

All `Dog` objects share the same `species` attribute.

---

## Methods

**Methods** are functions defined inside a class. They define the behaviors of objects.

### Instance Methods

Instance methods operate on individual objects and can access instance attributes through `self`.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says Woof!"
    
    def get_age_in_human_years(self):
        return self.age * 7

dog1 = Dog("Buddy", 3)
print(dog1.bark())                    # Output: Buddy says Woof!
print(dog1.get_age_in_human_years())  # Output: 21
```

### Methods with Parameters

Methods can accept parameters just like regular functions.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def celebrate_birthday(self):
        self.age += 1
        return f"Happy birthday {self.name}! You are now {self.age}!"
    
    def play_with(self, other_dog):
        return f"{self.name} is playing with {other_dog.name}!"

dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

print(dog1.celebrate_birthday())  # Output: Happy birthday Buddy! You are now 4!
print(dog1.play_with(dog2))       # Output: Buddy is playing with Lucy!
```

---

## The Constructor (__init__)

The `__init__` method is a special method called a **constructor**. It's automatically called when you create a new object.

### Purpose of __init__

- Initialize instance attributes
- Set up the object's initial state
- Perform any setup required when creating an object

### Syntax

```python
class ClassName:
    def __init__(self, parameter1, parameter2):
        self.attribute1 = parameter1
        self.attribute2 = parameter2
```

### Example with Default Values

```python
class Dog:
    def __init__(self, name, age=0, breed="Mixed"):
        self.name = name
        self.age = age
        self.breed = breed

dog1 = Dog("Buddy", 3, "Golden Retriever")
dog2 = Dog("Lucy")  # Uses default values for age and breed

print(f"{dog1.name}: {dog1.age} years old, {dog1.breed}")
# Output: Buddy: 3 years old, Golden Retriever

print(f"{dog2.name}: {dog2.age} years old, {dog2.breed}")
# Output: Lucy: 0 years old, Mixed
```

---

## The self Parameter

`self` is a reference to the current instance of the class. It's used to access attributes and methods within the class.

### Key Points about self

- **Must be the first parameter** in instance methods
- **Not a keyword** - you can name it anything, but `self` is the convention
- **Automatically passed** - you don't include it when calling methods
- **Refers to the specific object** the method is called on

### Example Demonstrating self

```python
class Counter:
    def __init__(self, initial_value=0):
        self.value = initial_value  # self.value is the instance attribute
    
    def increment(self):
        self.value += 1  # Accessing instance attribute through self
    
    def get_value(self):
        return self.value

counter1 = Counter()
counter2 = Counter(10)

counter1.increment()
counter1.increment()

print(counter1.get_value())  # Output: 2
print(counter2.get_value())  # Output: 10
```

When `counter1.increment()` is called, `self` refers to `counter1`. When `counter2.get_value()` is called, `self` refers to `counter2`.

---

## Instance vs Class Attributes

Understanding the difference between instance and class attributes is crucial.

### Instance Attributes

- **Unique to each object**
- Defined in `__init__` or other instance methods
- Accessed via `self.attribute_name`
- Different objects can have different values

### Class Attributes

- **Shared by all objects** of the class
- Defined directly in the class body (not in `__init__`)
- Accessed via `ClassName.attribute_name` or `self.attribute_name`
- All objects see the same value

### Detailed Example

```python
class Employee:
    company_name = "TechCorp"  # Class attribute
    employee_count = 0         # Class attribute
    
    def __init__(self, name, salary):
        self.name = name           # Instance attribute
        self.salary = salary       # Instance attribute
        Employee.employee_count += 1
    
    def display_info(self):
        return f"{self.name} works at {Employee.company_name}"

emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

print(emp1.display_info())     # Output: Alice works at TechCorp
print(emp2.display_info())     # Output: Bob works at TechCorp
print(Employee.employee_count) # Output: 2

# Modifying class attribute
Employee.company_name = "NewTechCorp"
print(emp1.display_info())     # Output: Alice works at NewTechCorp
```

### Important Note

If you assign to a class attribute through `self`, it creates a new instance attribute that shadows the class attribute for that specific object:

```python
class Test:
    value = 10  # Class attribute

obj1 = Test()
obj2 = Test()

print(obj1.value)  # Output: 10 (from class attribute)
print(obj2.value)  # Output: 10 (from class attribute)

obj1.value = 20    # Creates instance attribute for obj1
print(obj1.value)  # Output: 20 (from instance attribute)
print(obj2.value)  # Output: 10 (still from class attribute)
print(Test.value)  # Output: 10 (class attribute unchanged)
```

---

## Basic Encapsulation

**Encapsulation** is the bundling of data (attributes) and methods that operate on that data within a single unit (class).

### Benefits of Encapsulation

- Protects data from unauthorized access
- Allows controlled access through methods
- Makes code easier to maintain and modify

### Private Attributes (Convention)

In Python, attributes starting with an underscore `_` are considered "private" (by convention, not enforced).

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # "Private" attribute
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return f"Withdrew ${amount}. New balance: ${self._balance}"
        return "Insufficient funds or invalid amount"
    
    def get_balance(self):
        return self._balance

account = BankAccount("John", 1000)
print(account.deposit(500))    # Output: Deposited $500. New balance: $1500
print(account.withdraw(300))   # Output: Withdrew $300. New balance: $1200
print(account.get_balance())   # Output: 1200
```

### Why Use Methods for Access?

Instead of directly accessing `_balance`, we use methods:
- **Validation**: `deposit()` checks if amount is positive
- **Logic**: `withdraw()` checks for sufficient funds
- **Control**: We control how the balance is modified

---

## String Representation

The `__str__` and `__repr__` methods define how objects are converted to strings.

### __str__ Method

Used by `print()` and `str()`. Should return a user-friendly string representation.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"Dog named {self.name}, {self.age} years old"

dog = Dog("Buddy", 3)
print(dog)  # Output: Dog named Buddy, 3 years old
```

### __repr__ Method

Used for debugging. Should return an unambiguous string that could recreate the object.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        return f"Dog('{self.name}', {self.age})"
    
    def __str__(self):
        return f"Dog named {self.name}, {self.age} years old"

dog = Dog("Buddy", 3)
print(dog)        # Uses __str__: Dog named Buddy, 3 years old
print(repr(dog))  # Uses __repr__: Dog('Buddy', 3)
```

---

## Practical Examples

### Example 1: Book Class

```python
class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price
        self.is_read = False
    
    def mark_as_read(self):
        self.is_read = True
        return f"You've finished reading '{self.title}'"
    
    def apply_discount(self, percentage):
        discount = self.price * (percentage / 100)
        self.price -= discount
        return f"New price: ${self.price:.2f}"
    
    def __str__(self):
        status = "Read" if self.is_read else "Unread"
        return f"'{self.title}' by {self.author} - {self.pages} pages - ${self.price:.2f} [{status}]"

# Usage
book1 = Book("1984", "George Orwell", 328, 15.99)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 281, 12.99)

print(book1)
print(book1.apply_discount(20))
print(book1.mark_as_read())
print(book1)
```

### Example 2: Rectangle Class

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def is_square(self):
        return self.width == self.height
    
    def scale(self, factor):
        self.width *= factor
        self.height *= factor
    
    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"

# Usage
rect = Rectangle(5, 10)
print(rect)                    # Output: Rectangle(5x10)
print(f"Area: {rect.area()}")  # Output: Area: 50
print(f"Perimeter: {rect.perimeter()}")  # Output: Perimeter: 30
print(f"Is square? {rect.is_square()}")  # Output: Is square? False

rect.scale(2)
print(rect)  # Output: Rectangle(10x20)
```

### Example 3: Student Class

```python
class Student:
    school_name = "Python Learning Academy"  # Class attribute
    
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            return f"Grade {grade} added for {self.name}"
        return "Invalid grade (must be 0-100)"
    
    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def get_letter_grade(self):
        avg = self.get_average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'
    
    def __str__(self):
        avg = self.get_average()
        letter = self.get_letter_grade()
        return f"{self.name} (ID: {self.student_id}) - Average: {avg:.2f} ({letter})"

# Usage
student1 = Student("Alice", "S001")
student1.add_grade(95)
student1.add_grade(87)
student1.add_grade(92)

print(student1)
print(f"School: {Student.school_name}")
```

---

## Summary

In this introductory guide, you've learned:

1. **Classes** are blueprints for creating objects
2. **Objects** are instances of classes with their own data
3. **Attributes** store data (instance and class attributes)
4. **Methods** define behaviors and can modify attributes
5. **`__init__`** initializes objects when they're created
6. **`self`** refers to the current instance
7. **Encapsulation** bundles data and methods together
8. **String methods** (`__str__`, `__repr__`) control object representation

### Key Takeaways

- Classes organize related data and functionality
- Use instance attributes for data unique to each object
- Use class attributes for data shared by all objects
- Methods should use `self` to access instance attributes
- The `__init__` method sets up initial object state

### Next Steps

Once you're comfortable with these basics, you can move on to:
- Intermediate OOP (inheritance, method overriding, super())
- Advanced OOP (polymorphism, abstract classes, decorators)
- Design patterns and best practices

Practice creating your own classes to model real-world entities!
