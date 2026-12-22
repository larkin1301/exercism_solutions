"""Module to determine what response Bob will give when spoken to."""

def response(hey_bob):
    """Return what Bob is likely to say when spoken to."""
    
    if hey_bob.strip() == "":
        return "Fine. Be that way!"      
    
    question_flag = False
    shouting_flag = False

    if hey_bob.strip()[-1] == "?":
        question_flag = True
    
    if hey_bob.upper() == hey_bob and any(character.isalpha() for character in hey_bob):
        shouting_flag = True

    match question_flag, shouting_flag:
        case True, False:
            return "Sure."
        case True, True:
            return "Calm down, I know what I'm doing!"
        case False, True:
            return "Whoa, chill out!"
            
    return "Whatever."
        