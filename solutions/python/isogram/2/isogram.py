"""Module to determine if a word is an isogram."""

from string import ascii_lowercase

def is_isogram(string):
    """Return True if string is an isogram."""
    letter_list = []
    for letter in string.lower():
        if letter in ascii_lowercase:
            letter_list += letter

    if len(letter_list) == len(set(letter_list)):
        return True
    return False
        
