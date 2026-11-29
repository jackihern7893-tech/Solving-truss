import streamlit as st
import matplotlib.pyplot as plt
from solver import solve_triangle_truss

st.title("🔺 Truss Solver")

# ==================
# SESSION STORAGE
# ==================

if "nodes" not in st.session_state:
    st.session_state.nodes = []

if "members" not in st.session_state:
    st.session_state.members = []

if "supports" not in st.session_state:
    st.session_state.supports = []

if "loads" not in st.session_state:
    st.session_state.loads = []

# ==================
# ADD NODE
# ==================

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

# ==================
# DISPLAY NODES
# ==================

st.header("Current Nodes")

for node in st.session_state.nodes:

    st.write(
        f"{node['name']} : ({node['x']}, {node['y']})"
    )

node_names = [
    node["name"]
    for node in st.session_state.nodes
]

# ==================
# ADD MEMBER
# ==================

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

# ==================
# DISPLAY MEMBERS
# ==================

st.header("Current Members")

for member in st.session_state.members:

    st.write(
        f"{member[0]} -> {member[1]}"
    )

# ==================
# ADD SUPPORT
# ==================

st.header("Add Support")

if len(node_names) > 0:

    support_node = st.selectbox(
        "Support Node",
        node_names,
        key="support_node"
    )

    support_type = st.selectbox(
        "Support Type",
        ["Pin", "Roller"],
        key="support_type"
    )

    if st.button("Add Support"):

        st.session_state.supports.append(
            {
                "node": support_node,
                "type": support_type
            }
        )

# ==================
# DISPLAY SUPPORTS
# ==================

st.header("Current Supports")

for support in st.session_state.supports:

    st.write(
        f"{support['node']} : {support['type']}"
    )

# ==================
# ADD LOAD
# ==================

st.header("Add Load")

if len(node_names) > 0:

    load_node = st.selectbox(
        "Load Node",
        node_names,
        key="load_node"
    )

    fx = st.number_input(
        "Fx",
        value=0.0,
        key="fx_input"
    )

    fy = st.number_input(
        "Fy",
        value=0.0,
        key="fy_input"
    )

    if st.button("Add Load"):

        st.session_state.loads.append(
            {
                "node": load_node,
                "fx": fx,
                "fy": fy
            }
        )

# ==================
# DISPLAY LOADS
# ==================

st.header("Current Loads")

for load in st.session_state.loads:

    st.write(
        f"{load['node']} : Fx = {load['fx']}  Fy = {load['fy']}"
    )

# ==================
# TRUSS DIAGRAM
# ==================

st.header("Truss Diagram")

if len(st.session_state.nodes) > 0:

    fig, ax = plt.subplots(figsize=(8, 6))

    # Draw Nodes

    for node in st.session_state.nodes:

        ax.scatter(
            node["x"],
            node["y"],
            color="blue",
            s=100
        )

        ax.text(
            node["x"],
            node["y"],
            node["name"]
        )

    # Draw Members

    for start, end in st.session_state.members:

        node1 = next(
            n for n in st.session_state.nodes
            if n["name"] == start
        )

        node2 = next(
            n for n in st.session_state.nodes
            if n["name"] == end
        )

        ax.plot(
            [node1["x"], node2["x"]],
            [node1["y"], node2["y"]],
            color="black",
            linewidth=2
        )

    # Draw Supports

    for support in st.session_state.supports:

        node = next(
            n for n in st.session_state.nodes
            if n["name"] == support["node"]
        )

        if support["type"] == "Pin":

            ax.scatter(
                node["x"],
                node["y"] - 0.25,
                marker="^",
                s=300,
                color="green"
            )

        if support["type"] == "Roller":

            ax.scatter(
                node["x"],
                node["y"] - 0.25,
                marker="o",
                s=150,
                color="orange"
            )

    # Draw Loads

    for load in st.session_state.loads:

        node = next(
            n for n in st.session_state.nodes
            if n["name"] == load["node"]
        )

        ax.arrow(
            node["x"],
            node["y"],
            load["fx"] * 0.05,
            load["fy"] * 0.05,
            color="red",
            width=0.02,
            length_includes_head=True
        )

    ax.set_aspect("equal")
    ax.grid(True)

    st.pyplot(fig)

# ==================
# ANALYSIS
# ==================

st.header("Analysis")

if st.button("Analyze Truss"):

    results = solve_triangle_truss()

    st.subheader("Support Reactions")

    for name, value in results["Reactions"].items():

        st.write(
            f"{name}: {value}"
        )

    st.subheader("Member Forces")

    for name, value in results["Members"].items():

        st.write(
            f"{name}: {value}"
        )
