import streamlit as st
from solver import solve_triangle_truss

st.title("🔺 Truss Solver")

# Store nodes
if "nodes" not in st.session_state:
    st.session_state.nodes = []

# Store members
if "members" not in st.session_state:
    st.session_state.members = []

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

node_names = [
    node["name"]
    for node in st.session_state.nodes
]

# -----------------
# Add Members
# -----------------

st.header("Add Member")

if len(node_names) >= 2:

    start_node = st.selectbox(
        "Start Node",
        node_names,
        key="start_node"
    )

    end_node = st.selectbox(
        "End Node",
        node_names,
        key="end_node"
    )

    if st.button("Add Member"):

        if start_node != end_node:

            st.session_state.members.append(
                (start_node, end_node)
            )

# -----------------
# Display Members
# -----------------

st.header("Current Members")

for member in st.session_state.members:

    st.write(
        f"{member[0]} -> {member[1]}"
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
