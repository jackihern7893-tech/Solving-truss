import streamlit as st
from solver import solve_triangle_truss

st.set_page_config(
    page_title="Truss Solver",
    layout="wide"
)

st.title("🔺 2D Truss Analysis Tool")

st.write("Educational truss analysis software")

if st.button("Run Example Truss"):

    results = solve_triangle_truss()

    st.subheader("Results")

    for key, value in results.items():
        st.write(f"{key}: {value}")
