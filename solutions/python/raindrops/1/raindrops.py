"""Module to resolve 'pling, plang, plong'."""

def convert(number):
    """
    Return 'pling', 'plang', or 'plong', if input is divisible by 3, 5, 7. 
    If not, return the number.

    Args:
        number : int - number to be evaluated.

    Return:
        string - String containing 'pling', 'plang', or 'plong', or the number.
    """
    output = ""
    
    if number % 3 == 0:
        output += "Pling"
    if number % 5 == 0:
        output += "Plang"
    if number % 7 == 0:
        output += "Plong"

    if not output:
        return str(number)
    return output