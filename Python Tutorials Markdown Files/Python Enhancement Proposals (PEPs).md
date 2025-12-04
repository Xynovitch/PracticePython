# Python Enhancement Proposals (PEPs) and Naming Conventions

This document summarizes the purpose of a **Python Enhancement Proposal (PEP)** and outlines the official naming conventions for Python code as defined primarily in **PEP 8**.

---

## 🐍 What is a PEP?

**PEP** stands for **Python Enhancement Proposal**. It is a formal design document that provides information to the Python community or describes a new feature, process, or environment change for Python.

### Core Purpose

* **Proposing Features:** PEPs are the primary mechanism for proposing major new features, large-scale changes, or significant improvements to the Python language and its standard library.
* **Technical Specification:** Each PEP provides a concise technical specification of the proposed feature and a detailed **rationale** for its adoption.
* **Community Vetting:** The PEP process ensures that changes are thoroughly discussed and vetted by the Python community and the **Python Steering Council**.
* **Historical Record:** Accepted PEPs serve as the official, authoritative documentation for key design decisions in Python's evolution.

### Types of PEPs

| Type | Focus | Example |
| :--- | :--- | :--- |
| **Standards Track** | Proposes a new feature or implementation for the language or standard library. | **PEP 484** (Type Hints) |
| **Informational** | Provides general guidelines or information without proposing a new feature. | **PEP 20** (The Zen of Python) |
| **Process** | Describes a process surrounding Python or proposes changes to it. | Changes to the project's governance structure. |

---

## 📋 Python Naming Conventions (PEP 8)

**PEP 8** is the **Style Guide for Python Code** and provides the official naming conventions intended to improve code readability and consistency.

| Element | Naming Convention | Example | Notes |
| :--- | :--- | :--- | :--- |
| **Modules/Packages** | **Lowercase with optional underscores** | `my_module.py`, `utilities` | Use short, all-lowercase names. |
| **Classes** | **CapWords** (PascalCase) | `HttpRequest`, `DatabaseManager` | Each word starts with a capital letter, with no separators. |
| **Functions/Methods** | **Lowercase with underscores** | `calculate_total`, `send_message` | Use all lowercase letters, separate words with underscores. |
| **Variables** | **Lowercase with underscores** | `user_name`, `age` | Same style as functions. |
| **Constants** | **ALL_CAPS with underscores** | `MAX_OVERFLOW`, `DEFAULT_TIMEOUT` | Typically defined at the module level. |
| **Internal Use/Private** | **Single leading underscore** | `_internal_method` | A convention to indicate a name is non-public or intended for internal use. |
| **Special Identifiers** | **Double leading/trailing underscores** | `__init__`, `__str__` | Reserved for built-in methods (often called "dunder" methods). |