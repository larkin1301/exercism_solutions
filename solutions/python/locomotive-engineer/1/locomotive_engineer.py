"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons.

    :param: arbitrary number of wagons.
    :return: list - list of wagons.
    """
    # *wagons, = args
    # but because args is a tuple:
    return list(args)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    :param each_wagons_id: list - the list of wagons.
    :param missing_wagons: list - the list of missing wagons.
    :return: list - list of wagons.
    """
    fixed_wagons = []
    
    first, second, loco, *remaining = each_wagons_id
    fixed_wagons.extend([loco, *missing_wagons, *remaining, first, second])
    return fixed_wagons


def add_missing_stops(from_to, **stops):
    """Add missing stops to route dict.

    :param route: dict - the dict of routing information.
    :param: arbitrary number of stops.
    :return: dict - updated route dictionary.
    """
    from_to["stops"] = list(stops.values())
    return from_to


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    :param route: dict - the route information.
    :param more_route_information: dict -  extra route information.
    :return: dict - extended route information.
    """
    # route.update(more_route_information)
    merged = route | more_route_information
    return merged


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    :param wagons_rows: list[list[tuple]] - the list of rows of wagons.
    :return: list[list[tuple]] - list of rows of wagons.
    """
    red1, red2, red3 = wagons_rows[0]
    blue1, blue2, blue3 = wagons_rows[1]
    orange1, orange2, orange3 = wagons_rows[2]

    depot_redux = [[red1, blue1, orange1], [red2, blue2, orange2], [red3, blue3, orange3]]
    return depot_redux

    print(red2)
    pass
