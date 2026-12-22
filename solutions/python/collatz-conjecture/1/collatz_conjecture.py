"""Module to calculate quantity of steps to reach 1, according to collatz conjecture."""

def steps(number):
    """Return the number of steps required to react 1, when even numbers are halved and odd numbers
    are multiplied by 3 and have 1 subtracted.
    """
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    
    number_of_steps = 0
    value = number

    while value > 1:
        number_of_steps += 1
    
        if value % 2 == 0:
            value = value / 2
        else:
            value = (value * 3) + 1
        
    
    return number_of_steps
