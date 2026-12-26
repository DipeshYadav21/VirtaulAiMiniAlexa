"""A small, safe arithmetic calculator for the assistant."""


def calculate(first_number, operator, second_number):
    """Perform one of the four supported arithmetic operations."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("I can't divide by zero — try a different number.")
        return first_number / second_number
    raise ValueError("Unsupported operator. Use +, -, * or /.")


def calculate_from_command(expression):
    """Parse input such as '12 + 8' and return a readable result."""
    parts = expression.split()

    if len(parts) != 3:
        return "Please use this format: calculate 12 + 8"

    first_text, operator, second_text = parts

    try:
        first_number = float(first_text)
        second_number = float(second_text)
        result = calculate(first_number, operator, second_number)

        # Avoid displaying an unnecessary decimal for whole-number results.
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return f"The result is {result}."
    except ValueError as error:
        return f"Invalid calculation: {error}"
    except ZeroDivisionError as error:
        return str(error)
