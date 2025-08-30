import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# --- Custom CSS Styling ---
st.markdown("""
    <style>
        .stApp {
            background-color: #121212;
            color: #ffffff;
            font-family: 'Arial', sans-serif;
        }
        .sidebar .sidebar-content {
            background-color: #1E1E1E;
        }
        .stTitle {
            color: #00C0F2;
            font-size: 3em;
            text-align: center;
            margin-bottom: 30px;
        }
        .stHeader {
            color: #00C0F2;
            font-size: 2em;
            margin-bottom: 20px;
        }
        .stButton>button {
            background-color: #00C0F2;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
        }
        .stButton>button:hover {
            background-color: #006B8C;
        }
        .card {
            background-color: #1E1E1E;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 10px;
        }
        .card h4 {
            color: #ffffff;
        }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.markdown('<h2 style="color: #00C0F2;">ElectroTools Pro</h2>', unsafe_allow_html=True)
page = st.sidebar.radio("Navigation", ["Dashboard", "Simulators", "Calculators", "Settings"])

# --- Dashboard ---
if page == "Dashboard":
    st.markdown('<h1 class="stTitle">Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<h2 class="stHeader">Welcome to ElectroTools Pro!</h2>', unsafe_allow_html=True)

    # Simulate Dashboard Data (for demo purposes)
    st.markdown('<div class="card"><h4>Overall Performance</h4></div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h4>Design Fit Score</h4></div>', unsafe_allow_html=True)

    # Simulate Data Visualization
    fig = px.bar(x=[1, 2, 3], y=[10, 20, 30], labels={'x': 'X-axis', 'y': 'Y-axis'}, title="Performance")
    st.plotly_chart(fig, use_container_width=True)

# --- Simulators ---
elif page == "Simulators":
    st.markdown('<h1 class="stTitle">Simulators</h1>', unsafe_allow_html=True)
    st.markdown('<h2 class="stHeader">Select a Simulation Tool</h2>', unsafe_allow_html=True)

    # Simulate tools with options
    selected_simulator = st.selectbox("Choose a simulator", ["Ohm's Law", "Circuit Design", "Voltage Calculations"])
    
    if selected_simulator == "Ohm's Law":
        voltage = st.slider("Voltage (V)", min_value=0, max_value=20, step=0.1)
        current = st.slider("Current (A)", min_value=0, max_value=10, step=0.1)
        resistance = voltage / current
        st.write(f"Calculated Resistance: {resistance:.2f} Ω")
    
    elif selected_simulator == "Circuit Design":
        st.write("Circuit Design Simulation Coming Soon...")

    elif selected_simulator == "Voltage Calculations":
        st.write("Voltage Calculation Simulation Coming Soon...")

# --- Calculators ---
elif page == "Calculators":
    st.markdown('<h1 class="stTitle">Calculators</h1>', unsafe_allow_html=True)
    st.markdown('<h2 class="stHeader">Select a Calculator</h2>', unsafe_allow_html=True)
    
    # Select calculator
    selected_calculator = st.selectbox("Choose a calculator", ["Power Factor", "LED Resistor", "Resistor Color Code"])
    
    if selected_calculator == "Power Factor":
        voltage = st.slider("Voltage (V)", min_value=0, max_value=20, step=0.1)
        current = st.slider("Current (A)", min_value=0, max_value=10, step=0.1)
        power_factor = voltage * current
        st.write(f"Calculated Power Factor: {power_factor:.2f}")
    
    elif selected_calculator == "LED Resistor":
        st.write("LED Resistor Calculation Coming Soon...")
    
    elif selected_calculator == "Resistor Color Code":
        st.write("Resistor Color Code Calculator Coming Soon...")

# --- Settings ---
elif page == "Settings":
    st.markdown('<h1 class="stTitle">Settings</h1>', unsafe_allow_html=True)
    st.markdown('<h2 class="stHeader">App Settings</h2>', unsafe_allow_html=True)
    st.write("Settings page to adjust app preferences will be added here.")
