"""Module for determining category of triangle when given the length of each side."""

def equilateral(sides):
    """Return true if sides belong to an equilateral triangle."""
    if 0 in sides:
        return False
    if len(set(sides)) == 1:
        return True
    return False


def isosceles(sides):
    """Return true if sides belong to an isosceles triangle."""
    if proper_triange(sides):    
        if 0 in sides:
            return False
        if equilateral(sides):
            return True
        if len(set(sides)) == 2:
            return True
        return False
    return False


def scalene(sides):
    """Return true if sides belong to a scalene triangle."""
    if proper_triange(sides):
        if 0 in sides:
            return False
        if len(set(sides)) == 3:
            return True
        return False
    return False

def proper_triange(sides):
    """Determine if the sides could feasibly produce a triangle."""
    triangle = sides.copy()
    if 0 in triangle:
        return False
    
    total = max(triangle)
    triangle.pop(triangle.index(total))
    for item in triangle:
        total -= item
    if total >= 0:
        return False
    return True