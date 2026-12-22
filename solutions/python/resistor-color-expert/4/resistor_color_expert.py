"""Determine the resistance given a list of strings containing band colours."""

def resistor_label(resistor):
    """Return resistance based on colours in the provided list."""
    # input will be a list of strings: ["orange", "orange", "black", "green"]

    value_bands = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    tolerance_values = {"grey": 0.05, "violet": 0.1, "blue": 0.25, "green": 0.5, "brown": 1, "red": 2, "gold": 5, "silver": 10}

    colors = resistor
    result = ""
    tolerance = 0
    multiplier = 1
    label = "ohms"

    if len(colors) > 3:
        tolerance = tolerance_values[colors.pop()]
        multiplier = value_bands.index(colors.pop())
    for term in colors:
        result += str(value_bands.index(term))

    result = int(result + "0"*multiplier)
    #result = int(result)

    if result >= 1000000:
        result = result / 1000000
        label = "megaohms"
    if result >= 1000:
        result = result / 1000
        label= "kiloohms"

    output = f"{result:g} {label}"
    if tolerance > 0:
        output += f" ±{tolerance}%"

    return output
