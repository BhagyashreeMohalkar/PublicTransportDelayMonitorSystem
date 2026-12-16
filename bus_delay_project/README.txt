PUBLIC TRANSPORT DELAY MONITOR - RUNNING INSTRUCTIONS

1. Install Python 3.10 or newer.
2. Open Command Prompt or a terminal in this project folder.
3. Optional but recommended: create a virtual environment.

   python -m venv .venv

   Windows:
   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Run the Streamlit web application:

   streamlit run app.py

6. A local browser page normally opens at:

   http://localhost:8501

OTHER PROGRAMS

Run the functions demonstration:
   python bus_functions.py

Run the generator demonstration:
   python bus_generator.py

Run sorting and filtering examples:
   python bus_monitor.py

Run the simulated repeated monitor:
   python live_monitor.py

IMPORTANT

The included bus data is sample data for learning. The repeated monitor
simulates arrival-time changes. For genuinely live arrivals, the project
must connect to an official transport API or GPS data source.
