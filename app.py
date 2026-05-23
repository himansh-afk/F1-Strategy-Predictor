import streamlit as st
import pandas as pd
import pickle


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="F1 Strategy Predictor",
    page_icon="🏎️",
    layout="wide"
)


# =========================
# CUSTOM FONT
# =========================

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;700&display=swap" rel="stylesheet">

<style>
html, body, [class*="css"]  {
    font-family: 'Orbitron', sans-serif;
}
</style>
""", unsafe_allow_html=True)


# =========================
# LOAD MODELS
# =========================

with open('models/f1_strategy_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('models/driver_mapping.pkl', 'rb') as f:
    driver_mapping = pickle.load(f)

with open('models/team_mapping.pkl', 'rb') as f:
    team_mapping = pickle.load(f)

with open('models/compound_map.pkl', 'rb') as f:
    compound_map = pickle.load(f)


# =========================
# TITLE
# =========================

st.title("🏎️ Formula 1 Strategy Predictor")

st.markdown("""
### Predict next lap pace using:
- Tyre degradation
- Race progression
- Weather conditions
- Driver behaviour
""")


# =========================
# SIDEBAR INPUTS
# =========================

st.sidebar.header("Race Inputs")

driver = st.sidebar.selectbox(
    "Driver",
    list(driver_mapping.keys())
)

team = st.sidebar.selectbox(
    "Team",
    list(team_mapping.keys())
)

compound = st.sidebar.selectbox(
    "Tyre Compound",
    list(compound_map.keys())
)

lap_number = st.sidebar.number_input(
    "Lap Number",
    min_value=1,
    max_value=70,
    value=10
)

tyre_life = st.sidebar.number_input(
    "Tyre Life",
    min_value=1,
    max_value=40,
    value=5
)

position = st.sidebar.number_input(
    "Position",
    min_value=1,
    max_value=20,
    value=5
)

track_temp = st.sidebar.slider(
    "Track Temperature",
    15,
    60,
    35
)


# =========================
# ENCODING
# =========================

driver_encoded = driver_mapping[driver]

team_encoded = team_mapping[team]

compound_encoded = compound_map[compound]


# =========================
# FEATURE ENGINEERING
# =========================

realistic_wear = (
    (tyre_life / 25) ** 2
) * 100


# =========================
# INPUT DATAFRAME
# =========================

input_data = pd.DataFrame([{
    'Driver': driver_encoded,
    'Team': team_encoded,
    'LapNumber': lap_number,
    'PrevLapTime': 82.0,
    'Compound': compound_encoded,
    'TyreLife': tyre_life,
    'Stint': 1,
    'Position': position,
    'TrackTemp': track_temp,
    'RaceProgress': lap_number / 70,
    'tyreWearRate': tyre_life * 0.4,
    'RealisticTyreWear': realistic_wear
}])


# =========================
# PREDICTION
# =========================

prediction = model.predict(input_data)[0]


# =========================
# OUTPUT LAYOUT
# =========================

col1, col2 = st.columns(2)

with col1:
    st.subheader("🏁 Race Inputs")

    st.write(f"Driver: {driver}")
    st.write(f"Team: {team}")
    st.write(f"Compound: {compound}")
    st.write(f"Lap Number: {lap_number}")

with col2:
    st.subheader("📊 Prediction")

    st.metric(
        "Predicted Next Lap Time",
        f"{prediction:.2f} sec"
    )