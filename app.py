import streamlit as st
import matplotlib.pyplot as plt
from solver import solve_triangle_truss

st.set_page_config(
    page_title="Truss Solver",
    layout="wide"
)

st.title("🔺 Truss Solver")

project_name = st.text_input(
    "Project Name",
    "My Truss Project"
)

st.write(f"Current Project: {project_name}")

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

# ----------------------------
# ADD NODE
# ----------------------------

st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.session_state.nodes.append(
        {
            "name": node_name,
            "x": x,
            "y": y
        }
    )

# ----------------------------
# DISPLAY NODES
# ----------------------------

st.header("Nodes")

for node in st.session_state.nodes:
    st.write(
        f"{node['name']} : ({node['x']}, {node['y']})"
    )

node_names = [node["name"] for node in st.session_state.nodes]

# ----------------------------
# ADD MEMBER
# ----------------------------

st.header("Add Member")

if len(node_names) >= 2:

    start = st.selectbox(
        "Start Node",
        node_names,
        key="start_member"
    )

    end = st.selectbox(
        "End Node",
        node_names,
        key="end_member"
    )

    if st.button("Add Member"):

        if start != end:

            st.session_state.members.append(
                (start, end)
            )

# ----------------------------
# DISPLAY MEMBERS
# ----------------------------

st.header("Members")

for member in st.session_state.members:
    st.write(f"{member[0]} → {member[1]}")

# ----------------------------
# ADD SUPPORT
# ----------------------------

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

# ----------------------------
# DISPLAY SUPPORTS
# ----------------------------

st.header("Supports")

for support in st.session_state.supports:
    st.write(
        f"{support['node']} : {support['type']}"
    )

# ----------------------------
# ADD LOAD
# ----------------------------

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
        key="fx"
    )

    fy = st.number_input(
        "Fy",
        value=0.0,
        key="fy"
    )

    if st.button("Add Load"):

        st.session_state.loads.append(
            {
                "node": load_node,
                "fx": fx,
                "fy": fy
            }
        )

# ----------------------------
# DISPLAY LOADS
# ----------------------------

st.header("Loads")

for load in st.session_state.loads:

    st.write(
        f"{load['node']} : Fx = {load['fx']} , Fy = {load['fy']}"
    )

# ANALYSIS

st.header("Analysis")

if st.button("Analyze Truss"):

    st.subheader("Model Summary")

    st.write(f"Nodes: {len(st.session_state.nodes)}")
    st.write(f"Members: {len(st.session_state.members)}")
    st.write(f"Supports: {len(st.session_state.supports)}")
    st.write(f"Loads: {len(st.session_state.loads)}")

    results = solve_triangle_truss()

    st.subheader("Support Reactions")

    reactions_data = []

    for name, value in results["Reactions"].items():

        reactions_data.append(
            {
                "Reaction": name,
                "Force (kN)": value
            }
        )

    st.table(reactions_data)

    st.subheader("Member Forces")

    member_data = []

    for name, value in results["Members"].items():

        if value > 0:
            force_type = "Tension"
        elif value < 0:
            force_type = "Compression"
        else:
            force_type = "Zero Force"

        member_data.append(
            {
                "Member": name,
                "Force (kN)": abs(value),
                "Type": force_type
            }
        )

    st.table(member_data)

# ----------------------------
# TRUSS DIAGRAM
# ----------------------------

st.header("Truss Diagram")

if len(st.session_state.nodes) > 0:

    fig, ax = plt.subplots(figsize=(8, 6))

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

    ax.set_aspect("equal")

    ax.grid(True)

    st.pyplot(fig)
