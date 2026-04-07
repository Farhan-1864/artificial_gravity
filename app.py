import matplotlib.pyplot as plt
import streamlit as st
import numpy as np

st.title("Artificial Gravity Habitat Calculator")

st.write("Calculate required radius, hoop stress, and structural mass for a rotating space habitat.")

gravity = st.number_input("Desired gravity (m/s^2)", value=9.8)
rpm = st.number_input("Rotation rate (rpm)", value=4.0)
density = st.number_input("Material density (kg/m^3)", value=2700.0)
thickness = st.number_input("Ring thickness (meters)", value=2.0)
height = st.number_input("Ring height (meters)", value=10.0)
strength = st.number_input("Material Yield Strength (MPa)", value=250.0)

if st.button("Calculate"):
    rpm_values = np.linspace(1, 10, 100)
    omega_values = rpm_values * 2 * np.pi / 60
    radius_values = gravity / (omega_values**2)
    omega = rpm * 2 * np.pi / 60
    radius = gravity / (omega**2)
    circumference = 2 * np.pi * radius
    cross_section = thickness * height
    volume = circumference * cross_section
    mass = density * volume
    hoop_stress = density * (omega**2) * (radius**2)
    hoop_stress_mpa = hoop_stress / 1e6
    safety_factor = strength / hoop_stress_mpa
   


    fig, ax = plt.subplots()

    ax.plot(rpm_values, radius_values)
    
    ax.set_xlabel("Rotation Rate (RPM)")
    ax.set_ylabel("Required Radius (meters)")
    ax.set_title("RPM vs Required Habitat Radius for 1g")

    st.pyplot(fig)
    st.write(f"Required Radius: {radius:.2f} meters")
    st.write(f"Angular Velocity: {omega:.4f} rad/s")
    st.write(f"Hoop Stress: {hoop_stress_mpa:.2f} MPa")
    st.write(f"Hoop Stress: {hoop_stress:.2f} Pa")
    st.write(f"Estimated Ring Mass: {mass/1000:.2f} metric tons")
    st.write(f"Safety Factor: {safety_factor:.2f}")
    if safety_factor < 1:
        st.error("Structure would fail under this configuration.")
    elif safety_factor < 2:
        st.warning("Structure is possible but with low safety margin.")
    else:
        st.success("Structure is within reasonable structural limits.")