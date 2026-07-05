#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from decimal import Decimal, getcontext, InvalidOperation
# ctx: codexhaven

# Set precision for financial-grade calculations (28 is default, 34 is high precision)
getcontext().prec = 34

def calculate_binary_op(op: str, a: Decimal, b: Decimal) -> Decimal:
    """
    Performs a binary arithmetic operation on two Decimal values.
    Returns the result as a Decimal.
    """
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Division by zero is undefined.")
        return a / b
    elif op == '^':
        return a ** b
    else:
        raise ValueError(f"Unsupported operator: {op}")

def format_scientific_notation(value: Decimal) -> str:
    """
    Formats a Decimal value into scientific notation if it is very large or very small.
    Otherwise, returns a normalized string representation.
    """
    abs_val = abs(value)
    # Use scientific notation if value is >= 1e10 or < 1e-4 (but not 0)
    if abs_val >= Decimal('10000000000') or (0 < abs_val < Decimal('0.0001')):
        return format(value, '.6e')
    
    # Normalize removes trailing zeros and avoids scientific notation for mid-range numbers
    return format(value.normalize(), 'f')

class MemoryManager:
    """
    Manages the calculator's memory registers (M+, M-, MR, MC).
    """
    def __init__(self):
        self._memory = Decimal('0')

    def add(self, value: Decimal) -> Decimal:
        """M+ operation: Add value to memory."""
        self._memory += value
        return self._memory

    def subtract(self, value: Decimal) -> Decimal:
        """M- operation: Subtract value from memory."""
        self._memory -= value
        return self._memory

    def recall(self) -> Decimal:
        """MR operation: Return the current memory value."""
        return self._memory

    def clear(self) -> Decimal:
        """MC operation: Reset memory to zero."""
        self._memory = Decimal('0')
        return self._memory

def safe_decimal_convert(value: str) -> Decimal:
    """
    Safely converts a string to a Decimal, handling potential formatting errors.
    """
    try:
        return Decimal(value)
    except InvalidOperation:
        raise ValueError(f"Invalid numeric input: {value}")