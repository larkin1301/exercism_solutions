"""Module to determine what response Bob will give when spoken to."""

def response(hey_bob):
    """Return what Bob is likely to say when spoken to."""
    sentence = hey_bob.strip()
    
    if not sentence:
        return "Fine. Be that way!"
    
    question_flag = sentence.endswith("?")
    shouting_flag = sentence.isupper()

    match question_flag, shouting_flag:
        case True, False:
            return "Sure."
        case True, True:
            return "Calm down, I know what I'm doing!"
        case False, True:
            return "Whoa, chill out!"
            
    return "Whatever."
        