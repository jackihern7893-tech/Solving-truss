import streamlit as st
import matplotlib.pyplot as plt
from solver import solve_triangle_truss

st.set_page_config(
    page_title="Truss Solver",
    layout="wide"
)

st.title("🔺 Truss Solver")

# Storage
if "nodes" not in st.session_state:
    st.session_state.nodes = []

if "members" not in st.session_state:
    st.session_state.members = []

if "supports" not in st.session_state:
    st.session_state.supports = []

if "loads" not in st.session_state:
    st.session_state.loads = []

# ------------------
# ADD NODE
# ------------------

st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node
