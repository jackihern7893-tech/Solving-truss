import streamlit as st
import matplotlib.pyplot as plt
from solver import solve_truss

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

if "edit_member" not in st.session_state:
    st.session_state.edit_member = None

if "edit_support" not in st.session_state:
    st.session_state.edit_support = None

if "edit_load" not in st.session_state:
    st.session_state.edit_load = None
    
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

for i, member in enumerate(st.session_state.members):

    col1, col2, col3 = st.columns([4,1,1])

    with col1:
        st.write(f"{member[0]} -> {member[1]}")

    with col2:
        if st.button("Edit", key=f"edit_member_{i}"):
            st.session_state.edit_member = i

    with col3:
        if st.button("Delete", key=f"delete_member_{i}"):
            st.session_state.members.pop(i)
            st.rerun()

if st.session_state.edit_member is not None:

    idx = st.session_state.edit_member

    member = st.session_state.members[idx]

    st.subheader("Edit Member")

    new_start = st.selectbox(
        "New Start Node",
        node_names,
        index=node_names.index(member[0]),
        key="member_start_edit"
    )

    new_end = st.selectbox(
        "New End Node",
        node_names,
        index=node_names.index(member[1]),
        key="member_end_edit"
    )

    if st.button("Save Member"):

        st.session_state.members[idx] = (
            new_start,
            new_end
        )

        st.session_state.edit_member = None
        st.rerun()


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

for i, support in enumerate(st.session_state.supports):

    col1, col2, col3 = st.columns([4,1,1])

    with col1:
        st.write(f"{support['node']} : {support['type']}")

    with col2:
        if st.button("Edit", key=f"edit_support_{i}"):
            st.session_state.edit_support = i

    with col3:
        if st.button("Delete", key=f"delete_support_{i}"):
            st.session_state.supports.pop(i)
            st.rerun()

if st.session_state.edit_support is not None:

    idx = st.session_state.edit_support

    support = st.session_state.supports[idx]

    st.subheader("Edit Support")

    new_node = st.selectbox(
        "Support Node",
        node_names,
        index=node_names.index(support["node"]),
        key="support_node_edit"
    )

    new_type = st.selectbox(
        "Support Type",
        ["Pin", "Roller"],
        index=["Pin", "Roller"].index(
            support["type"]
        ),
        key="support_type_edit"
    )

    if st.button("Save Support"):

        st.session_state.supports[idx] = {
            "node": new_node,
            "type": new_type
        }

        st.session_state.edit_support = None
        st.rerun()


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

for i, load in enumerate(st.session_state.loads):

    col1, col2, col3 = st.columns([4,1,1])

    with col1:
        st.write(
            f"{load['node']} : Fx = {load['fx']} , Fy = {load['fy']}"
        )

    with col2:
        if st.button("Edit", key=f"edit_load_{i}"):
            st.session_state.edit_load = i

    with col3:
        if st.button("Delete", key=f"delete_load_{i}"):
            st.session_state.loads.pop(i)
            st.rerun()

if st.session_state.edit_load is not None:

    idx = st.session_state.edit_load

    load = st.session_state.loads[idx]

    st.subheader("Edit Load")

    new_node = st.selectbox(
        "Load Node",
        node_names,
        index=node_names.index(load["node"]),
        key="load_node_edit"
    )

    new_fx = st.number_input(
        "Edit Fx",
        value=float(load["fx"]),
        key="edit_fx"
    )

    new_fy = st.number_input(
        "Edit Fy",
        value=float(load["fy"]),
        key="edit_fy"
    )

    if st.button("Save Load"):

        st.session_state.loads[idx] = {
            "node": new_node,
            "fx": new_fx,
            "fy": new_fy
        }

        st.session_state.edit_load = None
        st.rerun()

# ==================
# TRUSS DIAGRAM
# ==================

st.header("Truss Diagram")

if len(st.session_state.nodes) > 0:

    import math

    fig, ax = plt.subplots(figsize=(8, 6))

    # ------------------
    # NODES
    # ------------------

    for node in st.session_state.nodes:

        ax.scatter(
            node["x"],
            node["y"],
            color="blue",
            s=100
        )

        ax.text(
            node["x"],
            node["y"] + 0.15,
            f"{node['name']}\n({node['x']:.1f}, {node['y']:.1f})"
        )

    # ------------------
    # MEMBERS
    # ------------------

    for i, (start, end) in enumerate(st.session_state.members):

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

        mx = (node1["x"] + node2["x"]) / 2
        my = (node1["y"] + node2["y"]) / 2

        length = math.sqrt(
            (node2["x"] - node1["x"])**2 +
            (node2["y"] - node1["y"])**2
        )

        ax.text(
            mx,
            my,
            f"{start}-{end}\nL={length:.2f}",
            color="red",
            fontsize=9,
            ha="center",
            bbox=dict(
                facecolor="white",
                alpha=0.7
            )
        )

    # ------------------
    # SUPPORTS
    # ------------------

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
                s=250,
                color="green"
            )

            ax.text(
                node["x"] - 0.3,
                node["y"] - 0.6,
                "Ax, Ay",
                color="green",
                fontweight="bold"
            )

        elif support["type"] == "Roller":

            ax.scatter(
                node["x"],
                node["y"] - 0.25,
                marker="o",
                s=150,
                color="orange"
            )

            ax.text(
                node["x"] + 0.15,
                node["y"] - 0.45,
                "By",
                color="orange",
                fontweight="bold"
            )

    # ------------------
    # LOADS
    # ------------------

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

        ax.text(
            node["x"] + 0.2,
            node["y"] + 0.2,
            f"Fx={load['fx']}\nFy={load['fy']}",
            color="red"
        )

    # ------------------
    # AXES / LEGEND
    # ------------------

    ax.set_title("Truss Geometry")
    ax.set_xlabel("X Coordinate")
    ax.set_ylabel("Y Coordinate")

    ax.set_aspect("equal")
    ax.grid(True)

    ax.scatter(
        [],
        [],
        marker="^",
        color="green",
        s=200,
        label="Pin Support"
    )

    ax.scatter(
        [],
        [],
        marker="o",
        color="orange",
        s=100,
        label="Roller Support"
    )

    ax.plot(
        [],
        [],
        color="red",
        label="Applied Load"
    )

    ax.legend()

    st.pyplot(fig)
    
    st.header("Model Data")

    st.write("Nodes")
    st.write(st.session_state.nodes)

    st.write("Members")
    st.write(st.session_state.members)

    st.write("Supports")
    st.write(st.session_state.supports)

    st.write("Loads")
    st.write(st.session_state.loads)

# ==================
# ANALYSIS
# ==================

st.header("Analysis")

if st.button("Analyze Truss"):

    results = solve_truss(
        st.session_state.nodes,
        st.session_state.members,
        st.session_state.supports,
        st.session_state.loads
    )

    st.subheader("Results")

    for key, value in results.items():

        if key == "Members":

            st.subheader("Member Geometry")

            for member in value:

                st.write(
                    f"{member['Member']} | "
                    f"Length = {member['Length']} | "
                    f"cx = {member['cx']} | "
                    f"cy = {member['cy']}"
                )

        else:

            st.metric(
                label=key,
                value=value
            )
