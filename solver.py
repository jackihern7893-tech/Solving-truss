def solve_truss(nodes, members, supports, loads):

    # -------------------
    # Find Supports
    # -------------------

    pin = None
    roller = None

    for support in supports:

        if support["type"] == "Pin":
            pin = support

        elif support["type"] == "Roller":
            roller = support

    if pin is None or roller is None:

        return {
            "Error": "Need one Pin and one Roller support."
        }

    # -------------------
    # Support Coordinates
    # -------------------

    pin_node = next(
        n for n in nodes
        if n["name"] == pin["node"]
    )

    roller_node = next(
        n for n in nodes
        if n["name"] == roller["node"]
    )

    x_pin = pin_node["x"]
    x_roller = roller_node["x"]

    # -------------------
    # Sum Loads
    # -------------------

    total_fx = 0.0
    total_fy = 0.0
    total_moment = 0.0

    for load in loads:

        node = next(
            n for n in nodes
            if n["name"] == load["node"]
        )

        fx = load["fx"]
        fy = load["fy"]

        total_fx += fx
        total_fy += fy

        dx = node["x"] - x_pin

        total_moment += dx * fy

    # -------------------
    # Reactions
    # -------------------

    span = x_roller - x_pin

    if span == 0:

        return {
            "Error": "Supports cannot be vertically aligned."
        }

    By = -total_moment / span

    Ay = -total_fy - By

    Ax = -total_fx

    # -------------------
    # Node Numbering
    # -------------------

    node_index = {}

    for i, node in enumerate(nodes):

        node_index[node["name"]] = i

    # -------------------
    # Member Geometry
    # -------------------

    member_data = []

 
