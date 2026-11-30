def solve_truss(nodes, members, supports, loads):

    results = {}

    results["Node Count"] = len(nodes)
    results["Member Count"] = len(members)
    results["Support Count"] = len(supports)
    results["Load Count"] = len(loads)

    # Support reactions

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

    span = x_roller - x_pin

    if span != 0:

        By = -total_moment / span

        Ay = -total_fy - By

        Ax = -total_fx

        results["Ax"] = round(Ax, 3)
        results["Ay"] = round(Ay, 3)
        results["By"] = round(By, 3)

    # Member Geometry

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

        member_geometry.append(
            f"{start}-{end}  Length={length:.3f}"
        )

    results["Member Geometry"] = member_geometry

    return results
