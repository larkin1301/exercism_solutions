"""Module to determine if strings are pangrams."""

def is_pangram(sentence):
    """Return True if string is a pangram."""
    alphabet = set("abcdefghijklmnopqrstuvwxyz")

    return alphabet.issubset(sentence.lower())
