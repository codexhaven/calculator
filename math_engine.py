#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from decimal import Decimal, getcontext, InvalidOperation

# Set precision for financial-grade calculations (28 is default, 34 is high precision)
getcontext().prec = 34

def calculate_binary_op(op: str, a: Decimal, b: Decimal) -> Decimal:
    """
    Performs a binary arithmetic operation on two Decimal values.
    Returns the result as a Decimal.
    
    Args:
        op (str): The operator symbol.
        a (Decimal): The first operand.
        b (Decimal): The second operand.
        
    Returns:
        Decimal: The result of the operation.
        
    Raises:
        ZeroDivisionError: If division by zero is attempted.
        ValueError: If the operator is not supported.
    """
    if not isinstance(a, Decimal) or not isinstance(b, Decimal):
        raise TypeError("Operands must be Decimal instances")

    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == Decimal('0'):
            raise ZeroDivisionError("Division by zero is undefined.")
        return a / b
    elif op == '^':
        # Handle potential OverflowError for extremely large exponents
        try:
            return a ** b
        except OverflowError:
            raise OverflowError("Result too large to represent")
    else:
        raise ValueError(f"Unsupported operator: {op}")

def format_scientific_notation(value: Decimal) -> str:
    """
    Formats a Decimal value into scientific notation if it is very large or very small.
    Otherwise, returns a normalized string representation.
    
    Args:
        value (Decimal): The value to format.
        
    Returns:
        str: The formatted string representation.
    """
    if not isinstance(value, Decimal):
        raise TypeError("Input must be a Decimal instance")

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
        """Initializes the memory register to zero."""
        self._memory = Decimal('0')

    def add(self, value: Decimal) -> Decimal:
        """
        M+ operation: Add value to memory.
        
        Args:
            value (Decimal): The value to add.
            
        Returns:
            Decimal: The updated memory value.
        """
        if not isinstance(value, Decimal):
            raise TypeError("Value must be a Decimal instance")
        self._memory += value
        return self._memory

    def subtract(self, value: Decimal) -> Decimal:
        """
        M- operation: Subtract value from memory.
        
        Args:
            value (Decimal): The value to subtract.
            
        Returns:
            Decimal: The updated memory value.
        """
        if not isinstance(value, Decimal):
            raise TypeError("Value must be a Decimal instance")
        self._memory -= value
        return self._memory

    def recall(self) -> Decimal:
        """
        MR operation: Return the current memory value.
        
        Returns:
            Decimal: The current memory value.
        """
        return self._memory

    def clear(self) -> Decimal:
        """
        MC operation: Reset memory to zero.
        
        Returns:
            Decimal: The reset memory value (0).
        """
        self._memory = Decimal('0')
        return self._memory

def safe_decimal_convert(value: str) -> Decimal:
    """
    Safely converts a string to a Decimal, handling potential formatting errors.
    
    Args:
        value (str): The string to convert.
        
    Returns:
        Decimal: The converted Decimal value.
        
    Raises:
        ValueError: If the input is None, empty, or an invalid numeric string.
    """
    if value is None:
        raise ValueError("Input value cannot be None")
    
    cleaned_value = value.strip()
    if not cleaned_value:
        raise ValueError("Input value cannot be empty")
        
    try:
        return Decimal(cleaned_value)
    except InvalidOperation:
        raise ValueError(f"Invalid numeric input: {value}")