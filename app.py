import streamlit as st

st.title("🔺 Truss Solver")

# Create storage for nodes
if "nodes" not in st.session_state:
    st.session_state.nodes = []

st.header("Add Node")

node_name = st.text_input("Node Name")
x = st.number_input("X Coordinate", value=0.0)
y = st.number_input("Y Coordinate", value=0.0)

if st.button("Add Node"):
    st.session_state.nodes.append(
        {"name": node_name, "x": x, "y": y}
    )

st.header("Current Nodes")

for node in st.session_state.nodes:
    st.write(
        f"{node['name']}: ({node['x']}, {node['y']})"
    )
