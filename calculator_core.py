#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from decimal import Decimal, InvalidOperation
from math_engine import calculate_binary_op
from parser import tokenize_expression, infix_to_postfix
# ctx: codexhaven

class CalculatorCore:
    """
    The main controller that manages the state machine, memory registers, 
    and coordinates between the parser and the math engine.
    """
    def __init__(self):
        self.memory = Decimal('0')
        self.last_result = None

    def update_memory(self, value: Decimal, action: str) -> Decimal:
        """
        Handles memory operations: M+, M-, MR, MC.
        
        Args:
            value (Decimal): The value to operate with.
            action (str): The memory action code.
            
        Returns:
            Decimal: The current state of the memory register.
        """
        if action == "M+":
            self.memory += value
        elif action == "M-":
            self.memory -= value
        elif action == "MC":
            self.memory = Decimal('0')
        elif action == "MR":
            # MR usually returns the value, doesn't change it
            return self.memory
        else:
            raise ValueError(f"Unknown memory action: {action}")
        
        return self.memory

    def _evaluate_postfix(self, tokens: list) -> Decimal:
        """
        Evaluates a list of tokens in Reverse Polish Notation (RPN).
        
        Args:
            tokens (list): A list of tokens in postfix order.
            
        Returns:
            Decimal: The final result of the calculation.
        """
        stack = []
        
        for token in tokens:
            if token in ('+', '-', '*', '/', '^'):
                if len(stack) < 2:
                    raise ValueError("Invalid expression: insufficient operands for operator")
                
                b = stack.pop()
                a = stack.pop()
                result = calculate_binary_op(token, a, b)
                stack.append(result)
            else:
                try:
                    stack.append(Decimal(token))
                except InvalidOperation:
                    raise ValueError(f"Invalid numeric token: {token}")
        
        if len(stack) != 1:
            raise ValueError("Invalid expression: too many operands")
            
        return stack[0]

    def process_input(self, input_string: str, mode: str) -> str:
        """
        Routes input to either RPN or Algebraic evaluator and returns the result.
        
        Args:
            input_string (str): The raw user input.
            mode (str): 'algebraic' or 'rpn'.
            
        Returns:
            str: The formatted result or an error message.
        """
        try:
            if mode.lower() == 'algebraic':
                tokens = tokenize_expression(input_string)
                postfix = infix_to_postfix(tokens)
                result = self._evaluate_postfix(postfix)
            elif mode.lower() == 'rpn':
                # For RPN, we tokenize but skip the Shunting-Yard conversion
                tokens = tokenize_expression(input_string)
                result = self._evaluate_postfix(tokens)
            else:
                return "Error: Unsupported mode. Use 'algebraic' or 'rpn'."

            self.last_result = result
            # Normalize result to remove trailing zeros for cleaner output
            return str(result.normalize())

        except ZeroDivisionError as e:
            return f"Error: {str(e)}"
        except (ValueError, InvalidOperation, OverflowError) as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Unexpected Error: {str(e)}"

    def handle_memory_command(self, command: str) -> str:
        """
        Processes memory-specific commands like 'M+', 'M-', 'MR', 'MC'.
        
        Args:
            command (str): The memory command.
            
        Returns:
            str: The result of the memory operation.
        """
        try:
            # If the command is MR, we just return the memory
            if command == "MR":
                return str(self.memory.normalize())
            
            # For M+ and M-, we use the last result if available
            if self.last_result is None:
                return "Error: No result available to store in memory"
            
            new_mem = self.update_memory(self.last_result, command)
            return f"Memory updated: {str(new_mem.normalize())}"
        except Exception as e:
            return f"Memory Error: {str(e)}"

if __name__ == "__main__":
    # Simple internal test to verify core logic
    core = CalculatorCore()
    print(f"Test Algebraic (2+3*4): {core.process_input('2+3*4', 'algebraic')}") # Expected 14
    print(f"Test RPN (2 3 4 * +): {core.process_input('2 3 4 * +', 'rpn')}")     # Expected 14
    print(f"Test Memory M+: {core.handle_memory_command('M+')}")                # Store 14
    print(f"Test Memory MR: {core.handle_memory_command('MR')}")               # Retrieve 14