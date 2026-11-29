import streamlit as st
import matplotlib.pyplot as plt

st.title("🔺 Truss Solver")

# Store nodes
if "nodes" not in st.session_state:
    st.session_state.nodes = []

# Store members
if "members" not in st.session_state:
    st.session_state.members = []

# Add nodes
st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.session_state.nodes.append(
        {"name": node_name, "x": x, "y": y}
    )

# Show nodes
st.header("Nodes")

for node in st.session_state.nodes:
    st.write(f"{node['name']}: ({node['x']}, {node['y']})")

# Add members
st.header("Add Member")

node_names = [n["name"] for n in st.session_state.nodes]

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
        st.session_state.members.append(
            (start, end)
        )

# Show members
st.header("Members")

for member in st.session_state.members:
    st.write(f"{member[0]} → {member[1]}")

# Draw truss
st.header("Truss Diagram")

if len(st.session_state.nodes) > 0:

    fig, ax = plt.subplots()

    # draw nodes
    for node in st.session_state.nodes:
        ax.scatter(node["x"], node["y"], s=100)
        ax.text(
            node["x"],
            node["y"],
            node["name"]
        )

    # draw members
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
            linewidth=2
        )

    ax.set_aspect("equal")
    ax.grid(True)

    st.pyplot(fig)
