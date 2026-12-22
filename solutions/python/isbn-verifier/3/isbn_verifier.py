"""Module to determine if an ISBN is valid."""

def is_valid(isbn):
    """Return True if ISBN is valid."""    
    code = isbn.replace("-","")

    if len(code) != 10:
        return False

    total = 0
    
    for position, value in enumerate(code[::-1]):
        t_value = value
        if t_value == "X":
            if position != 0:
                return False
            t_value = 10
        elif t_value.isdigit():
            t_value = int(value)
        else:
            return False

        total += t_value * (position + 1)

    if total % 11 == 0:
        return True
    return False