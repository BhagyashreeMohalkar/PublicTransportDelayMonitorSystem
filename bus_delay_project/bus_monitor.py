"""Demonstrate sorting with lambda expressions and filtering with list comprehensions."""

from bus_data import bus_records
from bus_functions import prepare_bus_data, get_delayed_buses, get_soon_arrivals


def show_sorted_buses(records):
    """Sort and print bus records by arrival time, highest delay, and route name."""
    prepared_records = prepare_bus_data(records)

    # Sort ascending by estimated arrival minutes using a lambda key function.
    print("\nSORT BY ESTIMATED ARRIVAL")
    by_arrival = sorted(
        prepared_records,
        key=lambda bus: bus["estimated_min"]
    )
    for bus in by_arrival:
        print(bus)

    # Sort descending (reverse=True) so the largest delay appears first.
    print("\nSORT BY HIGHEST DELAY")
    by_delay = sorted(
        prepared_records,
        key=lambda bus: bus["delay_min"],
        reverse=True
    )
    for bus in by_delay:
        print(bus)

    # Sort alphabetically by route name.
    print("\nSORT BY ROUTE")
    by_route = sorted(
        prepared_records,
        key=lambda bus: bus["route"]
    )
    for bus in by_route:
        print(bus)


if __name__ == "__main__":
    # Show filtered subsets first, then display the sorted views.
    print("DELAYED BUSES")
    for bus in get_delayed_buses(bus_records):
        print(bus)

    print("\nBUSES ARRIVING SOON")
    for bus in get_soon_arrivals(bus_records):
        print(bus)

    show_sorted_buses(bus_records)
