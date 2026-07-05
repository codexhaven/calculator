# High-Precision Python Calculator

A professional-grade mathematical calculator implemented in Python 3, designed for financial-grade precision and flexibility. The system separates mathematical logic from input parsing, allowing it to support both standard Algebraic (Infix) and Reverse Polish Notation (RPN) modes.

## 🚀 Features

- **High Precision**: Utilizes the `decimal` library for IEEE 754 compliance, avoiding the floating-point inaccuracies common in standard binary floats.
- **Dual Mode Support**:
  - **Algebraic Mode**: Supports standard infix notation with explicit operator precedence (PEMDAS) via the Shunting-Yard algorithm.
  - **RPN Mode**: Supports postfix notation for efficient, stack-based calculations.
- **Memory Management**: Full implementation of calculator memory registers:
  - `M+`: Add current value to memory.
  - `M-`: Subtract current value from memory.
  - `MR`: Recall value from memory.
  - `MC`: Clear memory.
- **Advanced Operations**: Supports addition, subtraction, multiplication, division, and exponentiation (`^`).
- **Scientific Formatting**: Automatic handling of large numbers via scientific notation.

## 🛠 Architecture

The project is structured into four distinct layers to ensure maintainability and separation of concerns:

1.  **`math_engine.py`**: The core arithmetic layer. Handles `Decimal` operations and precision settings.
2.  **`parser.py`**: The translation layer. Tokenizes raw strings and converts infix expressions to postfix using the Shunting-Yard algorithm.
3.  **`calculator_core.py`**: The orchestration layer. Manages the state machine, memory registers, and routes inputs to the appropriate evaluator.
4.  **`cli_interface.py`**: The presentation layer. Provides a REPL (Read-Eval-Print Loop) for user interaction.

## 📦 Installation & Usage

### Prerequisites
- Python 3.6+

### Running the Calculator
Since this is a lightweight CLI tool, no external dependencies are required. Run the interface directly:

python3 cli_interface.py

### Example Usage
**Algebraic Mode:**
Input: 6 + 2 * 3
Output: 12

**RPN Mode:**
Input: 6 2 3 * +
Output: 12

**Memory Operations:**
Input: 100 M+  (Adds 100 to memory)
Input: 50 M-   (Subtracts 50 from memory)
Input: MR      (Returns 50)

## 📐 Technical Specifications

- **Precision**: Set to 34 significant digits by default.
- **Time Complexity**: 
  - Tokenization: $O(n)$
  - Shunting-Yard: $O(n)$
  - Evaluation: $O(n)$
- **Space Complexity**: $O(n)$ for token storage and operator stacks.