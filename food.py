import streamlit as st
import joblib
import numpy as np

# =========================
# LOAD MODEL
# =========================
@st.cache_resource
def load_model():
    return joblib.load("rf_model.pkl")

model = load_model()

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Delivery Time Predictor", page_icon="🛵", layout="centered")

# =========================
# PREMIUM CSS
# =========================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Rajdhani:wght@400;600&display=swap');

/* Background */
[data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at top, #1a1a40, #0f0c29);
}

/* Main Card */
.card {
    background: rgba(255,255,255,0.05);
    padding: 30px;
    border-radius: 25px;
    backdrop-filter: blur(20px);
    box-shadow: 0 10px 60px rgba(0,0,0,0.6);
}

/* Title */
.title {
    font-family: 'Orbitron', sans-serif;
    font-size: 2.5rem;
    text-align: center;
    background: linear-gradient(90deg,#ff9a00,#ffd000);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: glow 3s infinite linear;
}

@keyframes glow {
    0% { filter: brightness(1); }
    50% { filter: brightness(1.5); }
    100% { filter: brightness(1); }
}

/* Labels */
label {
    font-family: 'Rajdhani', sans-serif !important;
    color: #fff !important;
    font-size: 14px !important;
}

/* Button */
.stButton>button {
    width:100%;
    padding:14px;
    border-radius:12px;
    background: linear-gradient(90deg,#ff9a00,#ffd000);
    color:#000;
    font-weight:bold;
    letter-spacing:1px;
    transition:0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow:0 0 25px #ffd000;
}

/* Result Box */
.result-box {
    margin-top:20px;
    padding:25px;
    border-radius:20px;
    text-align:center;
    background: rgba(255,208,0,0.1);
    border:1px solid #ffd000;
}

.result-text {
    font-size:40px;
    font-weight:bold;
    font-family:'Orbitron';
    color:#ffd000;
}

/* Inputs */
input, .stSelectbox {
    background: rgba(255,255,255,0.08) !important;
    border-radius:10px !important;
    color:#fff !important;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown('<div class="title">⚡ DELIVERY TIME PREDICTOR</div>', unsafe_allow_html=True)

# =========================
# CARD START
# =========================
st.markdown('<div class="card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    Distance_km = st.number_input("Distance_km", 0.0, 200.0, 10.0)
    Preparation_Time_min = st.number_input("Preparation_Time_min", 0, 120, 15)

with col2:
    Courier_Experience_yrs = st.slider("Courier_Experience_yrs", 0.0, 20.0, 2.0)

weather = st.selectbox("Weather", ["Clear","Foggy","Rainy","Snowy","Windy"])
traffic = st.selectbox("Traffic_Level", ["High","Low","Medium"])
time_of_day = st.selectbox("Time_of_Day", ["Afternoon","Evening","Morning","Night"])
vehicle = st.selectbox("Vehicle_Type", ["Bike","Car","Scooter"])

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# PREDICT
# =========================
if st.button("🚀 PREDICT DELIVERY TIME"):

    X = np.array([[ 
        Distance_km,
        Preparation_Time_min,
        Courier_Experience_yrs,

        1 if weather=="Clear" else 0,
        1 if weather=="Foggy" else 0,
        1 if weather=="Rainy" else 0,
        1 if weather=="Snowy" else 0,
        1 if weather=="Windy" else 0,

        1 if traffic=="High" else 0,
        1 if traffic=="Low" else 0,
        1 if traffic=="Medium" else 0,

        1 if time_of_day=="Afternoon" else 0,
        1 if time_of_day=="Evening" else 0,
        1 if time_of_day=="Morning" else 0,
        1 if time_of_day=="Night" else 0,

        1 if vehicle=="Bike" else 0,
        1 if vehicle=="Car" else 0,
        1 if vehicle=="Scooter" else 0,
    ]])

    prediction = model.predict(X)[0]

    st.markdown(f"""
    <div class="result-box">
        <div class="result-text">⏱ {prediction:.1f} min</div>
    </div>
    """, unsafe_allow_html=True)