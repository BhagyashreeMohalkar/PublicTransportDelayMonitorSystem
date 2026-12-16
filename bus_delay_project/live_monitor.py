"""Simulated live monitor for the Public Transport Delay Monitor.

This example changes estimated arrival values for demonstration only.
It does not connect to a real bus GPS or transport API.
"""

import time

from bus_data import bus_records
from bus_functions import prepare_bus_data
from bus_generator import generate_bus_updates


def sort_by_arrival(records):
    """Sort records by estimated arrival time using lambda."""
    return sorted(
        records,
        key=lambda bus: bus["estimated_min"]
    )


def display_update(records, round_number):
    """Print one formatted round of simulated arrival updates."""
    print(f"\n--- SIMULATED UPDATE {round_number} ---")
    for bus in records:
        print(
            f'{bus["bus_no"]} | {bus["route"]} | '
            f'Estimated arrival: {bus["estimated_min"]} min | '
            f'Delay: {bus["delay_min"]} min'
        )


def run_live_monitor(records, number_of_rounds=5, pause_seconds=2):
    """
    Simulate repeated bus updates.
    The estimated arrival countdown is illustrative, not real-time data.
    """
    for round_number in range(1, number_of_rounds + 1):
        simulated_records = []

        # Create a fresh copy per round and count down estimated arrival minutes.
        for bus in records:
            bus_copy = bus.copy()
            # Clamp at 0 so estimated arrival never becomes negative.
            bus_copy["estimated_min"] = max(
                0, bus_copy["estimated_min"] - (round_number - 1)
            )
            simulated_records.append(bus_copy)

        # Generator yields each prepared bus record individually.
        updates = generate_bus_updates(simulated_records)
        current_updates = list(updates)

        # Sort by soonest arrival before printing this round's status.
        sorted_updates = sort_by_arrival(current_updates)
        display_update(sorted_updates, round_number)

        # Pause between rounds, but skip sleeping after the final round.
        if round_number < number_of_rounds:
            time.sleep(pause_seconds)


if __name__ == "__main__":
    try:
        run_live_monitor(bus_records)
    except KeyboardInterrupt:
        # Allow clean exit when the user presses Ctrl+C.
        print("\nMonitor stopped by user.")
