"""Module to categorise a number by its aliquot type."""

def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    
    aliquot = 0
    for value in range(1, (number//2 + 1)):
        if number % value == 0:
            aliquot += value

    if aliquot == number:
        return "perfect"
    if aliquot < number:
        return "deficient"

    return "abundant"
