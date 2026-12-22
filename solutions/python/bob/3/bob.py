"""Module to determine what response Bob will give when spoken to."""

def response(hey_bob):
    """Return what Bob is likely to say when spoken to."""
    
    if hey_bob.strip() == "":
        return "Fine. Be that way!"      
    
    question_flag = hey_bob.strip().endswith("?")
    shouting_flag = hey_bob.isupper()

    match question_flag, shouting_flag:
        case True, False:
            return "Sure."
        case True, True:
            return "Calm down, I know what I'm doing!"
        case False, True:
            return "Whoa, chill out!"
            
    return "Whatever."
        