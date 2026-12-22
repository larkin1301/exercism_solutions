"""Module for determining if a year is a leap year."""

def leap_year(year) -> bool:
    """Calculate if the given year is a leap year.

    Args:
        year : int - Given year to determine if it's a leap year.

    Return:
        bool - True if it is a leap year, false if it's not.
    """

    
    if year % 100 == 0:
        if year % 400 == 0:
            return True
        return False
    if year % 4 == 0:
        return True
    return False
