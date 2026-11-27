# Infix to Postfix Converter

A Python implementation of an **Infix to Postfix expression converter and evaluator** using the Stack data structure.

This project was developed as part of the Data Structures and Algorithms course.

## Features

- Convert infix expressions to postfix notation.
- Evaluate postfix expressions using a stack.
- Support for arithmetic operators:
  - Addition (`+`)
  - Subtraction (`-`)
  - Multiplication (`*`)
  - Division (`/`)
  - Exponentiation (`^`)
- Handle parentheses.
- Support multi-digit numbers.
- Operator precedence and associativity handling.
- Basic error handling for invalid expressions and evaluation errors.

## Technologies

- Python
- Stack Data Structure
- Regular Expressions (`re`)

## How It Works

The project uses two stacks:

- **Operator Stack:** Stores operators and parentheses during infix-to-postfix conversion.
- **Operand Stack:** Stores operands and intermediate postfix expressions.

After conversion, the postfix expression is evaluated using another stack.

## Example

**Input (Infix):**

```text
27*3+4/2
```

**Output (Postfix):**

```text
27 3 * 4 2 / +
```

**Result:**

```text
83.0
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Infix-to-Postfix-Converter.git
```

2. Navigate to the project directory:

```bash
cd Infix-to-Postfix-Converter
```

3. Run the Python program:

```bash
python main.py
```

## Project Purpose

The main goal of this project is to understand and implement the Stack data structure in a practical application, including expression conversion, operator precedence, associativity, and postfix evaluation.

---

**Course:** Data Structures and Algorithms  
**Language:** Python
