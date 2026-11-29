import streamlit as st

st.title("🔺 Truss Solver")

# Store nodes
if "nodes" not in st.session_state:
    st.session_state.nodes = []

# Store members
if "members" not in st.session_state:
    st.session_state.members = []

st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.session_state.nodes.append(
        {"name": node_name, "x": x, "y": y}
    )

st.header("Nodes")

for node in st.session_state.nodes:
    st.write(
        f"{node['name']}: ({node['x']}, {node['y']})"
    )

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

st.header("Members")

for member in st.session_state.members:
    st.write(f"{member[0]} → {member[1]}")
