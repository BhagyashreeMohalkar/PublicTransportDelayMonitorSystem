"""Sample bus arrival data for the Public Transport Delay Monitor.

All time values are measured in minutes from the current observation time:
- scheduled_min: Planned minutes until the bus arrives.
- estimated_min: Current estimated minutes until the bus arrives.
- Delay (calculated later): estimated_min - scheduled_min
  (positive = late, zero = on schedule, negative = early).
"""

# Static educational dataset representing sample bus routes and arrival times.
# Note: This is sample data for learning, not a live transport API feed.
bus_records = [
    {
        "bus_no": "B101",
        "route": "Airport Road",
        "scheduled_min": 10,
        "estimated_min": 18,   # 8 minutes late
    },
    {
        "bus_no": "B102",
        "route": "City Centre",
        "scheduled_min": 15,
        "estimated_min": 14,   # 1 minute early
    },
    {
        "bus_no": "B103",
        "route": "Railway Station",
        "scheduled_min": 20,
        "estimated_min": 32,   # 12 minutes late
    },
    {
        "bus_no": "B104",
        "route": "Airport Road",
        "scheduled_min": 25,
        "estimated_min": 28,   # 3 minutes late
    },
    {
        "bus_no": "B105",
        "route": "University",
        "scheduled_min": 8,
        "estimated_min": 7,    # 1 minute early
    },
    {
        "bus_no": "B106",
        "route": "City Centre",
        "scheduled_min": 30,
        "estimated_min": 37,   # 7 minutes late
    },
    {
        "bus_no": "B107",
        "route": "University",
        "scheduled_min": 12,
        "estimated_min": 12,   # On schedule (0 delay)
    },
]
