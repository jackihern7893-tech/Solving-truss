import streamlit as st

st.set_page_config(
    page_title="Truss Solver",
    layout="wide"
)

st.title("🔺 2D Truss Analysis Tool")

st.write(
    """
    Welcome to the Truss Solver.

    Features coming soon:
    - Node creation
    - Member creation
    - Pin and roller supports
    - Joint loads
    - Reaction calculations
    - Member force calculations
    """
)

st.header("Example Truss")

st.write(
    """
    A (Pin) ------ B (Roller)
         \\      /
          \\    /
           \\  /
             C
    """
)

if st.button("Analyze"):
    st.success("Analysis functionality will be added next.")
