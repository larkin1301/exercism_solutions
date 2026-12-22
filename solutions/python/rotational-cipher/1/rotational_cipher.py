"""Module to apply caesar cipher to a string."""

def rotate(text, key):
    """Return string with cipher rotation applied."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    for letter in text:
        if letter.lower() in alphabet:
            position = alphabet.index(letter.lower())
            position += key
            if position > 25:
                position -= 26
                
            if letter == letter.upper():
                result += alphabet[position].upper()
            else:
                result += alphabet[position]
        else:
            result += letter
    return result
