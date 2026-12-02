import sympy as sp


def calculate_expression(expression):
    """
    Evaluate mathematical expressions safely using SymPy.
    """

    try:
        result = sp.sympify(expression)

        if result.is_number:
            return str(sp.N(result))

        return str(result)

    except Exception as error:
        return f"Calculation error: {error}"


def calculate_ohms_law(voltage=None, current=None, resistance=None):
    """
    Calculate voltage, current, or resistance using Ohm's Law.
    V = I * R
    """

    try:

        if voltage is None and current is not None and resistance is not None:

            voltage = current * resistance

            return {
                "voltage": voltage,
                "unit": "Volts (V)"
            }

        elif current is None and voltage is not None and resistance is not None:

            if resistance == 0:
                return "Resistance cannot be zero."

            current = voltage / resistance

            return {
                "current": current,
                "unit": "Amperes (A)"
            }

        elif resistance is None and voltage is not None and current is not None:

            if current == 0:
                return "Current cannot be zero."

            resistance = voltage / current

            return {
                "resistance": resistance,
                "unit": "Ohms (Ω)"
            }

        else:
            return "Provide exactly two known values."

    except Exception as error:
        return f"Calculation error: {error}"


def calculate_power(voltage, current):
    """
    Calculate electrical power.
    P = V * I
    """

    try:

        power = voltage * current

        return {
            "power": power,
            "unit": "Watts (W)"
        }

    except Exception as error:
        return f"Calculation error: {error}"