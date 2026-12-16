"""Generator example: yield one prepared bus record at a time."""

from bus_functions import prepare_bus_data


def generate_bus_updates(records):
    """
    Yield bus records one at a time.
    A generator produces values when the caller requests them.
    """
    # Using 'yield' pauses execution after each record and resumes on the next request.
    for bus in prepare_bus_data(records):
        yield bus


if __name__ == "__main__":
    # Import sample data only when this file is run directly.
    from bus_data import bus_records

    print("BUS UPDATES FROM GENERATOR")
    # Iterating over the generator pulls one prepared dictionary at a time.
    for bus in generate_bus_updates(bus_records):
        print(bus)
