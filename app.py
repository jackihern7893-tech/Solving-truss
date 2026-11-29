import streamlit as st
import matplotlib.pyplot as plt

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

if st.button("Add Node"):
    st.session_state.nodes.append(
        {"name": node_name, "x": x, "y": y}
    )

# ------------------
# SHOW NODES
# ------------------

st.header("Nodes")

for node in st.session_state.nodes:
    st.write(f"{node['name']} : ({node['x']}, {node['y']})")

node_names = [n["name"] for n in st.session_state.nodes]

# ------------------
# ADD MEMBER
# ------------------

st.header("Add Member")

if len(node_names) >= 2:

    start = st.selectbox(
        "Start Node",
        node_names
    )

    end = st.selectbox(
        "End Node",
        node_names
    )

    if st.button("Add Member"):

        if start != end:
            st.session_state.members.append(
                (start, end)
            )

# ------------------
# SHOW MEMBERS
# ------------------

st.header("Members")

for member in st.session_state.members:
    st.write(f"{member[0]} → {member[1]}")

# ------------------
# SUPPORTS
# ------------------

st.header("Add Support")

if len(node_names) > 0:

    support_node = st.selectbox(
        "Support Node",
        node_names,
        key="support"
    )

    support_type = st.selectbox(
        "Support Type",
        ["Pin", "Roller"]
    )

    if st.button("Add Support"):

        st.session_state.supports.append(
            {
                "node": support_node,
                "type": support_type
            }
        )

st.header("Supports")

for support in st.session_state.supports:
    st.write(
        f"{support['node']} : {support['type']}"
    )

# ------------------
# LOADS
# ------------------

st.header("Add Load")

if len(node_names) > 0:

    load_node = st.selectbox(
        "Load Node",
        node_names,
        key="load"
    )

    fx = st.number_input(
        "Fx",
        value=0.0
    )

    fy = st.number_input(
        "Fy",
        value=0.0
    )

    if st.button("Add Load"):

        st.session_state.loads.append(
            {
                "node": load_node,
                "fx": fx,
                "fy": fy
            }
        )

st.header("Loads")

for load in st.session_state.loads:

    st.write(
        f"{load['node']} : Fx={load['fx']}, Fy={load['fy']}"
    )

# ------------------
# DIAGRAM
# ------------------

st.header("Truss Diagram")

if len(st.session_state.nodes) > 0:

    fig, ax = plt.subplots(figsize=(8, 6))

    for node in st.session_state.nodes:

        ax.scatter(
            node["x"],
            node["y"],
            s=100,
            color="blue"
        )

        ax.text(
            node["x"],
            node["y"],
            node["name"]
        )

    for start, end in st.session_state.members:

        n1 = next(
            n for n in st.session_state.nodes
            if n["name"] == start
        )

        n2 = next(
            n for n in st.session_state.nodes
            if n["name"] == end
        )

        ax.plot(
            [n1["x"], n2["x"]],
            [n1["y"], n2["y"]],
            color="black",
            linewidth=2
        )

    ax.set_aspect("equal")
    ax.grid(True)

    st.pyplot(fig)
