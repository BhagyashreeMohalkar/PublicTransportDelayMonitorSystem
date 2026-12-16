# Public Transport Delay Monitor

A beginner-friendly Python project with console demonstrations and an interactive **Streamlit** web dashboard for monitoring bus arrival estimates, calculating delays, filtering routes, and exploring Python generators.

> **Note:** This educational project uses static sample bus data (`bus_data.py`) and a simulated countdown loop (`live_monitor.py`). It is not connected to a live transport authority API or GPS feed.

---

## Project Structure

```text
PublicTransportDelayMonitor/
├── README.md
├── .gitignore
└── bus_delay_project/
    ├── app.py             # Streamlit web dashboard
    ├── bus_data.py        # Sample bus arrival records
    ├── bus_functions.py   # Delay calculation, filtering, and route search
    ├── bus_generator.py   # Generator using yield
    ├── bus_monitor.py     # Sorting with lambda and filtering demos
    ├── live_monitor.py    # Simulated repeated arrival updates
    ├── requirements.txt   # Python dependencies (streamlit, pandas)
    └── README.txt         # Concise run instructions
```

---

## How Delay Calculation Works

Each sample record includes:
- `scheduled_min`: Planned minutes until arrival.
- `estimated_min`: Current estimated minutes until arrival.
- `delay_min`: Calculated as `estimated_min - scheduled_min`
  - **Positive** (`> 0`): Late
  - **Zero** (`0`): On schedule
  - **Negative** (`< 0`): Early

Filtering rules used in the app:
- **Delayed Buses**: `delay_min > 5`
- **Soon Arrivals**: `0 <= estimated_min <= 15`

---

## Setup & Installation

### Prerequisites
- Python **3.10** or newer

### Steps

1. Clone the repository and open the project directory:
   ```bash
   git clone https://github.com/BhagyashreeMohalkar/PublicTransportDelayMonitorSystem.git
   cd PublicTransportDelayMonitorSystem/bus_delay_project
   ```

2. (Optional, recommended) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Project

### 1. Streamlit Web Dashboard
From inside `bus_delay_project/`:
```bash
streamlit run app.py
```
Then open the local URL printed in your terminal (usually `http://localhost:8501`).

#### Dashboard Features
- **Summary Metrics**: Total buses, buses delayed by more than 5 minutes, and buses arriving within 15 minutes.
- **All Buses**: Full table of bus records with calculated delays.
- **Search Route**: Filter buses by selecting a route from the dropdown.
- **Delayed Buses**: Buses delayed by more than 5 minutes.
- **Soon Arrivals**: Buses estimated to arrive within 0–15 minutes.
- **Sort Buses**: Sort records dynamically using `lambda` expressions (Estimated Arrival, Highest Delay, or Route Name).
- **Generator Updates**: Choose how many records to pull one at a time from `generate_bus_updates()`.

### 2. Console Programs
Run any of the standalone Python scripts from inside `bus_delay_project/`:

| Command | Description |
| --- | --- |
| `python bus_functions.py` | Displays all buses, delayed buses, soon arrivals, and Airport Road matches |
| `python bus_generator.py` | Prints prepared bus records yielded one at a time using `yield` |
| `python bus_monitor.py` | Demonstrates list comprehension filtering and `lambda` sorting |
| `python live_monitor.py` | Runs a 5-round simulated countdown monitor (stop anytime with `Ctrl+C`) |

---

## Python Concepts Demonstrated

- **Functions**: Reusable single-purpose helpers (`calculate_delay`, `prepare_bus_data`, etc.)
- **List Comprehensions**: Compact filtering (`get_delayed_buses`, `get_soon_arrivals`, `get_buses_by_route`)
- **Lambda Expressions**: Inline sort keys for `sorted()`
- **Generators & `yield`**: Lazy record streaming via `generate_bus_updates()`
- **Modules & Imports**: Separating data, logic, generators, and UI across `.py` files
- **Pandas & Streamlit**: Converting records to `DataFrame` tables and building an interactive web UI
