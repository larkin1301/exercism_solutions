"""Module to decode resistor value based on colours."""

# very well aware this can be done with a list but I need the dict practice :P
code_map = {
    0: "black",
    1: "brown",
    2: "red",
    3: "orange",
    4: "yellow",
    5: "green",
    6: "blue",
    7: "violet",
    8: "grey",
    9: "white",
}

def color_code(color):
    return list(code_map.keys())[list(code_map.values()).index(color)]


def colors():
    return list(code_map.values())
