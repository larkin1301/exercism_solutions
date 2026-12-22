"""Module to determine if a value is an Armstrong number."""

def is_armstrong_number(number):
    """Return true if given value is an Armstrong number."""
    power = len(str(number))
    cumulative = 0
    for value in str(number):
        cumulative += int(value) ** power

    if cumulative == number:
        return True
    return False
