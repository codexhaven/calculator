#!/usr/bin/env python3
import sys
import os
from decimal import Decimal, InvalidOperation

# Ensure the project root is on the import path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calculator_core import CalculatorCore
# ctx: codexhaven

def format_result(value: Decimal) -> str:
    """
    Formats a Decimal result for display.
    Uses scientific notation for very large/small numbers,
    otherwise plain string representation without trailing zeros.
    """
    # Use scientific notation if exponent magnitude > 10
    if value.adjusted() > 10 or value.adjusted() < -10:
        return f"{value:.6e}"
    # Normalize to remove exponent and trailing zeros
    normalized = value.normalize()
    # Ensure a trailing .0 for integer results for consistency
    if normalized == normalized.to_integral():
        return f"{normalized:.1f}"
    return str(normalized)

def print_help() -> None:
    """Prints usage instructions for the calculator REPL."""
    help_text = """
Simple High‑Precision Calculator
Enter mathematical expressions using infix notation, e.g. 3 + 4 * 2 / (1 - 5)^2
Supported operators: + - * / ^   (addition, subtraction, multiplication, division, exponent)
Memory commands:
    M+ <value>   Add value to memory
    M- <value>   Subtract value from memory
    MR           Recall memory value
    MC           Clear memory
Special commands:
    help         Show this help message
    exit, quit   Exit the calculator
"""
    print(help_text.strip())

def process_memory_command(core: CalculatorCore, tokens: list) -> bool:
    """
    Handles memory commands. Returns True if a memory command was processed.
    """
    if not tokens:
        return False
    cmd = tokens[0].upper()
    if cmd in {"M+", "M-", "MC", "MR"}:
        if cmd in {"M+", "M-"}:
            if len(tokens) != 2:
                print("Error: Memory add/subtract requires a numeric argument.")
                return True
            try:
                value = Decimal(tokens[1])
            except (InvalidOperation, ValueError):
                print("Error: Invalid number for memory operation.")
                return True
            core.update_memory(value, cmd)
            print(f"Memory updated: {format_result(core.memory)}")
        else:  # MR or MC
            result = core.update_memory(Decimal('0'), cmd)
            if cmd == "MR":
                print(f"Memory recall: {format_result(result)}")
            else:
                print("Memory cleared.")
        return True
    return False

def repl() -> None:
    """
    Runs the interactive Read‑Eval‑Print Loop.
    """
    core = CalculatorCore()
    print("High‑Precision Calculator (type 'help' for instructions)")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting calculator.")
            break

        if not line:
            continue

        if line.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if line.lower() == "help":
            print_help()
            continue

        # Split input for possible memory commands
        parts = line.split()
        if process_memory_command(core, parts):
            continue

        # Evaluate as expression
        try:
            result = core.evaluate_expression(line)
            core.last_result = result
            print(format_result(result))
        except ZeroDivisionError:
            print("Error: Division by zero.")
        except (ValueError, InvalidOperation) as e:
            print(f"Error: {e}")
        except Exception as e:
            # Catch‑all for unexpected errors, but keep the REPL alive
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    repl()