# E# Programming Language Documentation

**Author:** Manus AI
**Date:** December 30, 2025

## 1. Introduction
E# (pronounced "E-Sharp") is a new, high-performance, interpreted programming language designed for simplicity and power. Implemented in Python, E# offers a clean, C-like syntax combined with the ease of use of a scripting language. It is engineered to be **simple** for rapid development while supporting **complex** logic through features like functions, recursion, and block scoping.

## 2. Core Concepts

### 2.1. Data Types
E# supports a minimal set of fundamental data types:
| Type | Description | Example |
| :--- | :--- | :--- |
| **Number** | Integers and floating-point numbers. | `10`, `3.14` |
| **String** | Text enclosed in double quotes. | `"Hello World"` |
| **Boolean** | Logical values. | `true`, `false` |
| **Null** | Represents the absence of a value. | `null` |

### 2.2. Variables
Variables are declared using the `let` keyword. Variables are block-scoped.
```esharp
let x = 10;
let greeting = "Hello";
```
Assignment to an existing variable does not require the `let` keyword.
```esharp
let count = 5;
count = count + 1; // Re-assignment
```

### 2.3. Operators
E# supports standard arithmetic, comparison, and logical operators.

| Category | Operator | Description |
| :--- | :--- | :--- |
| **Arithmetic** | `+`, `-`, `*`, `/`, `%` | Addition, Subtraction, Multiplication, Division, Modulo |
| **Comparison** | `==`, `!=`, `<`, `>`, `<=`, `>=` | Equality, Inequality, Less Than, Greater Than, etc. |
| **Logical** | `and`, `or`, `not` | Logical AND, OR, and NOT |

## 3. Control Flow

### 3.1. If/Else Statements
Conditional execution is handled by `if` and optional `else` blocks.
```esharp
if score >= 90 {
    print("Excellent");
} else if score >= 70 {
    print("Good");
} else {
    print("Needs Improvement");
}
```

### 3.2. While Loops
Repetitive execution is managed by the `while` loop.
```esharp
let i = 0;
while i < 5 {
    print(i);
    let i = i + 1;
}
```

## 4. Functions
Functions are the primary mechanism for complex logic and abstraction. They are defined using the `fn` keyword.

```esharp
fn multiply(a, b) {
    return a * b;
}

let result = multiply(6, 7);
print("Result:", result);
```

### 4.1. Return Statement
The `return` keyword exits a function and optionally returns a value.

### 4.2. Recursion
E# fully supports recursive function calls, enabling the implementation of complex algorithms like the factorial example.

## 5. Built-in Functions
The only built-in function is `print`, which outputs its arguments to the console.

```esharp
print("The answer is", 42, ".");
```

## 6. Examples

### Example 1: Simple Variable Manipulation
See file `esharp_example_1.es`

### Example 2: Complex Recursive Logic
See file `esharp_example_2.es`
