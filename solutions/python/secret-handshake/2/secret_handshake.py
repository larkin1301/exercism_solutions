"""From any given binary integer between 1 & 31, determine the correct secret passphrase."""

def commands(binary_str):
    """Accept a binary string between 1 & 31, use this to determine the secret passphrase."""
    result = []
    
    if int(binary_str[-1]): 
        result.append("wink")
        
    if int(binary_str[-2]): 
        result.append("double blink")
        
    if int(binary_str[-3]): 
        result.append("close your eyes")
        
    if int(binary_str[-4]): 
        result.append("jump")
        
    if int(binary_str[-5]): 
        result.reverse()

    return result
    
