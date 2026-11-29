import streamlit as st
import matplotlib.pyplot as plt
from solver import solve_triangle_truss

st.set_page_config(
    page_title="Truss Solver",
    layout="wide"
)

st.title("🔺 Truss Solver")

# Reset Button
if st.button("Reset Project"):
    st.session_state.clear()
    st.rerun()

# Session State
if "nodes" not in st.session_state:
    st.session_state.nodes = []

if "members" not in st.session_state:
    st.session_state.members = []

if "supports" not in st.session_state:
    st.session_state.supports = []

if "loads" not in st.session_state:
    st.session_state.loads = []

# ADD NODE

st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.session_state.nodes.append(
        {
            "name": node_name,
            "x": x,
            "y": y,
        }
    )

# DISPLAY NODES

st.header("Nodes")

for node in st.session_state.nodes:
    st.write(f"{node['name']} : ({node['x']}, {node['y']})")

node_names = [node["name"] for node in st.session_state.nodes]

# ADD MEMBER

st.header("Add Member")

if len(node_names) >=
