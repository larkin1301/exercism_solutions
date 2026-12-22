"""
Module to determine how many grains of wheat are present on a particular square of a chess
board, if the grain doubles for each consequtive square.
"""

def square(number):
    """Return how many grains of wheat are present on any given square, up to 64."""

    if number > 64 or number < 1:
        raise ValueError("square must be between 1 and 64")
    
    output = 1
    for __ in range(1, number): #pylint:disable=invalid-name
        output += output
    return output


def total():
    """Return the total grains of wheat present on the board."""
    output = 0
    for value in range(1, 65):
        output += square(value)
    return output
