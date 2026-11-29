import streamlit as st
from solver import solve_triangle_truss

st.title("🔺 Truss Solver")

# Store nodes
if "nodes" not in st.session_state:
    st.session_state.nodes = []

# -----------------
# Add Nodes
# -----------------

st.header("Add Node")

node_name = st.text_input("Node Name")

x = st.number_input(
    "X Coordinate",
    value=0.0
)

y = st.number_input(
    "Y Coordinate",
    value=0.0
)

if st.button("Add Node"):

    st.session_state.nodes.append(
        {
            "name": node_name,
            "x": x,
            "y": y
        }
    )

# -----------------
# Display Nodes
# -----------------

st.header("Current Nodes")

for node in st.session_state.nodes:

    st.write(
        f"{node['name']} : ({node['x']}, {node['y']})"
    )

# -----------------
# Analysis
# -----------------

st.header("Analysis")

if st.button("Analyze Truss"):

    results = solve_triangle_truss()

    st.write("Support Reactions")

    for name, value in results["Reactions"].items():

        st.write(
            f"{name}: {value}"
        )

    st.write("Member Forces")

    for name, value in results["Members"].items():

        st.write(
            f"{name}: {value}"
        )
