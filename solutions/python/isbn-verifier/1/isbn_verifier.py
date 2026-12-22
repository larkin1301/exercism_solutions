"""Module to determine if an ISBN is valid."""

def is_valid(isbn):
    """Return True if ISBN is valid."""    
    code = isbn.replace("-","")

    if len(code) != 10:
        return False

    sum = 0
    
    for position, value in enumerate(code[::-1]):
        if value == "X":
            if position != 0:
                return False
            value = 10
        elif value.isdigit():
            value = int(value)
        else:
            return False

        sum += value * (position + 1)

    if sum % 11 == 0:
        return True
    return False