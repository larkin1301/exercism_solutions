"""Module to determine resistor value based on first two colours."""

bands = {
    "black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9,
}

def value(colours):
    """Given a list containing resistor colour bands, determine resistor value."""
    print(colours)
    first, second = colours[0], colours[1]
    return int(str(bands[first]) + str(bands[second]))
    
