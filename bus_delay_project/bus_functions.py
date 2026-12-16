"""Reusable functions for the Public Transport Delay Monitor.

Covers delay calculation, record preparation, filtering with list
comprehensions, route searching, and formatted console output.
"""

from bus_data import bus_records


def calculate_delay(bus):
    """Return the delay in minutes. Negative values mean early arrival."""
    return bus["estimated_min"] - bus["scheduled_min"]


def prepare_bus_data(records):
    """Copy each record and add its calculated delay."""
    prepared_records = []

    for bus in records:
        # Copy the dictionary so the original sample data is not mutated.
        bus_copy = bus.copy()
        bus_copy["delay_min"] = calculate_delay(bus_copy)
        prepared_records.append(bus_copy)

    return prepared_records


def get_delayed_buses(records):
    """Return buses delayed by more than five minutes."""
    prepared_records = prepare_bus_data(records)

    # Filter records using a list comprehension based on the > 5 min delay rule.
    delayed_buses = [
        bus for bus in prepared_records
        if bus["delay_min"] > 5
    ]

    return delayed_buses


def get_soon_arrivals(records):
    """Return buses estimated to arrive within the next 15 minutes."""
    prepared_records = prepare_bus_data(records)

    # Include buses arriving between 0 and 15 minutes (inclusive).
    soon_buses = [
        bus for bus in prepared_records
        if 0 <= bus["estimated_min"] <= 15
    ]

    return soon_buses


def get_buses_by_route(records, route_name):
    """Return buses whose route matches the selected route."""
    prepared_records = prepare_bus_data(records)

    # Compare route names in lowercase for case-insensitive matching.
    matching_buses = [
        bus for bus in prepared_records
        if bus["route"].lower() == route_name.lower()
    ]

    return matching_buses


def display_buses(records):
    """Print bus records in a simple readable format."""
    prepared_records = prepare_bus_data(records)

    # Handle empty result sets gracefully before looping.
    if not prepared_records:
        print("No bus records available.")
        return

    for bus in prepared_records:
        print(
            f'Bus: {bus["bus_no"]} | '
            f'Route: {bus["route"]} | '
            f'Scheduled: {bus["scheduled_min"]} min | '
            f'Estimated: {bus["estimated_min"]} min | '
            f'Delay: {bus["delay_min"]} min'
        )


# Run demonstrations only when this file is executed directly.
if __name__ == "__main__":
    print("\nALL BUSES")
    display_buses(bus_records)

    print("\nDELAYED BUSES")
    display_buses(get_delayed_buses(bus_records))

    print("\nBUSES ARRIVING SOON")
    display_buses(get_soon_arrivals(bus_records))

    print("\nBUSES ON AIRPORT ROAD")
    display_buses(get_buses_by_route(bus_records, "Airport Road"))
