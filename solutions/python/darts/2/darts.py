"""Module to determine points of shots taken in a game of darts."""

def score(x_coord, y_coord):
    """Return the score of a shot taken, given its x and y coordinates."""
    distance_from_centre = x_coord**2 + y_coord**2

    if distance_from_centre <= 1:
        return 10
    if distance_from_centre <= 5**2:
        return 5
    if distance_from_centre <= 10**2:
        return 1
    return 0
        
