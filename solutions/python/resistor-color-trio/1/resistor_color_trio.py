"""Module to determine resistor value based on three colours."""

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

def label(colours):
    """Given a list containing resistor colour bands, determine resistor value."""
    print(colours)
    first, second, third = colours[0], colours[1], colours[2]

    third = str("0" * bands[third])

    ohms = int(str(bands[first]) + str(bands[second]) + third)
    
    if ohms // 1000 > 1:
        ohms = int(ohms / 1000)
        if ohms // 1000 > 1:
            ohms = int(ohms / 1000)
            if ohms // 1000 > 1:
                ohms = int(ohms / 1000)
                return str(ohms) + " gigaohms"
            return str(ohms) + " megaohms"
        return str(ohms) + " kiloohms"
    
    return str(ohms) + " ohms"
    
