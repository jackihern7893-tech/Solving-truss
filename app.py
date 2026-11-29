import streamlit as st
from solver import solve_triangle_truss

st.title("🔺 Truss Solver")

st.write("Test Version")

if st.button("Analyze Truss"):

    results = solve_triangle_truss()

    st.write("Support Reactions")

    for name, value in results["Reactions"].items():
        st.write(f"{name}: {value}")

    st.write("Member Forces")

    for name, value in results["Members"].items():
        st.write(f"{name}: {value}")
