"""Streamlit front end for the Public Transport Delay Monitor.

Provides an interactive web dashboard with summary metrics and six tabs:
All Buses, Search Route, Delayed Buses, Soon Arrivals, Sort Buses, and
Generator Updates.
"""

import streamlit as st
import pandas as pd

from bus_data import bus_records
from bus_functions import (
    calculate_delay,
    prepare_bus_data,
    get_delayed_buses,
    get_soon_arrivals,
    get_buses_by_route,
)
from bus_generator import generate_bus_updates


# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Public Transport Delay Monitor",
    page_icon="🚌",
    layout="wide",
)

st.title("🚌 Public Transport Delay Monitor")
st.write(
    "Explore bus arrivals, find delayed buses, search routes, "
    "sort records, and view generator-based updates."
)
st.caption(
    "This college project uses sample data. It is not connected "
    "to a live transport authority or GPS service."
)
st.divider()


# --------------------------------------------------
# Prepare records for display
# --------------------------------------------------
# Precompute enriched records and common filtered views for metrics and tabs.
all_buses = prepare_bus_data(bus_records)
delayed_buses = get_delayed_buses(bus_records)
soon_buses = get_soon_arrivals(bus_records)


# --------------------------------------------------
# Summary metrics
# --------------------------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Buses", len(all_buses))

with col2:
    st.metric("Delayed by More Than 5 Minutes", len(delayed_buses))

with col3:
    st.metric("Estimated Arrival Within 15 Minutes", len(soon_buses))

st.divider()


# --------------------------------------------------
# Dashboard tabs
# --------------------------------------------------
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "All Buses",
    "Search Route",
    "Delayed Buses",
    "Soon Arrivals",
    "Sort Buses",
    "Generator Updates",
])

# TAB 1: Show every bus
with tab1:
    st.subheader("All Bus Records")
    # Convert list of dictionaries to a pandas DataFrame for tabular display.
    st.dataframe(
        pd.DataFrame(all_buses),
        width="stretch",
        hide_index=True,
    )

# TAB 2: Search by route
with tab2:
    st.subheader("Search Buses by Route")

    # Build a sorted list of unique route names for the dropdown selector.
    route_names = sorted(
        list(set(bus["route"] for bus in bus_records))
    )

    selected_route = st.selectbox(
        "Select a route",
        route_names,
    )

    if st.button("Search Route"):
        route_buses = get_buses_by_route(
            bus_records,
            selected_route,
        )

        if route_buses:
            st.success(f"Found {len(route_buses)} bus record(s).")
            st.dataframe(
                pd.DataFrame(route_buses),
                width="stretch",
                hide_index=True,
            )
        else:
            st.warning("No buses found for this route.")

# TAB 3: Delayed buses
with tab3:
    st.subheader("Delayed Buses")
    st.write("Rule: delay must be greater than five minutes.")

    if delayed_buses:
        st.dataframe(
            pd.DataFrame(delayed_buses),
            width="stretch",
            hide_index=True,
        )
    else:
        st.success("No delayed buses found.")

# TAB 4: Arriving soon
with tab4:
    st.subheader("Buses Arriving Within 15 Minutes")

    if soon_buses:
        st.dataframe(
            pd.DataFrame(soon_buses),
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No buses are estimated to arrive within 15 minutes.")

# TAB 5: Sort using lambda
with tab5:
    st.subheader("Sort Bus Records")

    sort_option = st.selectbox(
        "Choose a sorting method",
        [
            "Estimated Arrival (lowest first)",
            "Highest Delay (highest first)",
            "Route Name (A to Z)",
        ],
    )

    # Apply the selected lambda key function to sort records dynamically.
    if sort_option == "Estimated Arrival (lowest first)":
        sorted_buses = sorted(
            all_buses,
            key=lambda bus: bus["estimated_min"],
        )
    elif sort_option == "Highest Delay (highest first)":
        sorted_buses = sorted(
            all_buses,
            key=lambda bus: bus["delay_min"],
            reverse=True,
        )
    else:
        sorted_buses = sorted(
            all_buses,
            key=lambda bus: bus["route"],
        )

    st.dataframe(
        pd.DataFrame(sorted_buses),
        width="stretch",
        hide_index=True,
    )

# TAB 6: Generator updates
with tab6:
    st.subheader("Generator-Based Bus Updates")
    st.write(
        "The generator yields one prepared bus record at a time. "
        "Choose how many records to display."
    )

    # Keep generator results visible when the user adjusts the slider.
    if "show_generator_updates" not in st.session_state:
        st.session_state["show_generator_updates"] = False

    def enable_generator_updates():
        """Callback to display/update generator records when the slider moves."""
        st.session_state["show_generator_updates"] = True

    number_of_buses = st.slider(
        "Number of bus records",
        min_value=1,
        max_value=len(bus_records),
        value=min(3, len(bus_records)),
        key="generator_record_count",
        on_change=enable_generator_updates,
    )

    if st.button("Get Generator Updates"):
        st.session_state["show_generator_updates"] = True

    if st.session_state["show_generator_updates"]:
        # Request only the chosen number of records from the generator.
        update_generator = generate_bus_updates(bus_records)
        update_list = []

        for bus in update_generator:
            update_list.append(bus)
            if len(update_list) >= number_of_buses:
                break

        if update_list:
            st.success(
                f"Received {len(update_list)} record(s) from the generator."
            )
            st.dataframe(
                pd.DataFrame(update_list),
                width="stretch",
                hide_index=True,
            )
        else:
            st.info("No updates available.")


# --------------------------------------------------
# Footer
# --------------------------------------------------
st.divider()
st.caption(
    "Learning topics: functions, generators, yield, lambda, "
    "list comprehension, sorting, modules, pandas, and Streamlit."
)
