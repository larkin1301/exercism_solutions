"""Module to determine if candidate list contains anagrams of a target word."""

def find_anagrams(word, candidates):
    """Return a list of anagrams."""
    output = []
    
    for candidate in candidates:

        # Guard against silly cases
        if word.lower() == candidate.lower() or len(word) != len(candidate):
            continue # Skips this iteration

        if sorted(word.lower()) == sorted(candidate.lower()):
            output.append(candidate)
        
            
    return output
