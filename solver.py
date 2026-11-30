import numpy as np

def solve_truss(nodes, members, supports, loads):

    results = {}

    # -------------------
    # Basic Model Stats
    # -------------------

    j = len(nodes)
    m = len(members)

    results["Node Count"] = j
    results["Member Count"] = m
    results["Support Count"] = len(supports)
    results["Load Count"] = len(loads)

    # -------------------
    # Determine Supports
    # -------------------

    pin = None
    roller = None

    for support in supports:

        if support["type"] == "Pin":
            pin = support

        elif support["type"] == "Roller":
            roller = support

    if pin is None or roller is None:

        results["Error"] = (
            "Need one Pin and one Roller support."
        )

        return results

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
    # Applied Loads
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

        results["Error"] = (
            "Supports cannot be vertically aligned."
        )

        return results

    By = -total_moment / span

    Ay = -total_fy - By

    Ax = -total_fx

    results["Ax"] = round(Ax, 3)
    results["Ay"] = round(Ay, 3)
    results["By"] = round(By, 3)

    # -------------------
    # Node Numbering
    # -------------------

    node_map = {}

    for i, node in enumerate(nodes):

        node_map[node["name"]] = i

    results["Node Map"] = str(node_map)

    # -------------------
    # Member Geometry
    # -------------------

    member_geometry = []

    for start, end in members:

        node1 = next(
            n for n in nodes
            if n["name"] == start
        )

        node2 = next(
            n for n in nodes
            if n["name"] == end
        )

        dx = node2["x"] - node1["x"]
        dy = node2["y"] - node1["y"]

        length = (dx**2 + dy**2) ** 0.5

        cx = dx / length
        cy = dy / length

        member_geometry.append(
            {
                "Member": f"{start}-{end}",
                "Length": round(length, 3),
                "cx": round(cx, 3),
                "cy": round(cy, 3)
            }
        )

    results["Members"] = member_geometry

    # -------------------
    # Determinacy Check
    # -------------------

    r = 3

    determinate = (m + r == 2 * j)

    results["Determinate"] = determinate

    # -------------------
    # Matrix Setup
    # -------------------

    equations = 2 * j

    unknowns = m + r

    A = np.zeros((equations, unknowns))
    b = np.zeros(equations)

    results["Matrix Rows"] = equations
    results["Matrix Cols"] = unknowns

    return results
