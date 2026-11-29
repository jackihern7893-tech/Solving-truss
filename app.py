import streamlit as st

st.set_page_config(page_title="Truss Solver", layout="wide")

st.title("🔺 2D Truss Analysis Tool")

st.header("Node Input")

x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.success(f"Node added at ({x}, {y})")

st.header("Analysis")

if st.button("Analyze Truss"):
    st.write("Analysis functionality coming soon...")
