"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate.

    Attributes
    ----------
    (class)total_aliens_created: int
    x_coordinate: int - Position on the x-axis.
    y_coordinate: int - Position on the y-axis.
    health: int - Number of health points.

    Methods
    -------
    hit(): Decrement Alien health by one point.
    is_alive(): Return a boolean for if Alien is alive (if health is > 0).
    teleport(new_x_coordinate, new_y_coordinate): Move Alien object to new coordinates.
    collision_detection(other): Implementation TBD.
    """
    total_aliens_created = 0

    def __init__(self, x_coordinate: int, y_coordinate: int) -> None:
        """
        Instantiate class, set Alien health to 3, increment 'total_aliens_created' by 1.

        Args:
            x_coordinate int : x position of Alien.
            y_coordinate int : y position of Alien.

        Returns:
            type: None
        """
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        Alien.total_aliens_created += 1


    def hit(self) -> None:
        """Decrement Alien health by one."""
        self.health -= 1


    def is_alive(self) -> bool:
        """Check if alien health is greater than zero."""
        if self.health > 0:
            return True
        return False


    def teleport(self, x_coordinate: int, y_coordinate: int) -> None:
        """Change x, y coordinate of Alien."""
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

    def collision_detection(self, other_object) -> bool:
        pass


#TODO:  create the new_aliens_collection() function below to call your Alien class with a list of coordinates.
    
def new_aliens_collection(coordinates: list) -> list:
    """
    Instantiate Alien objects using a list of tuples, return positions of new Alien objects in a list.

    Args:
        coordinates list[tuple] : List of Tuples, containing coordinates.

    Returns:
        list : Coordinates of new Alien objects.
    """
    alien_list = []
    for alien in coordinates:
        alien_list.append(Alien(*alien))
    return alien_list
