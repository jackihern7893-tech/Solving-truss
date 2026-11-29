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
            "Error":
            "Need one Pin and one Roller support."
        }

    # -------------------
    # Get Support Coordinates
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
    y_pin = pin_node["y"]

    x_roller = roller_node["x"]

    # -------------------
    # Sum Loads
    # -------------------

    total_fx = 0.0
    total_fy = 0.0
    total_moment_about_pin = 0.0

    for load in loads:

        node = next(
            n for n in nodes
            if n["name"] == load["node"]
        )

        x = node["x"]
        y = node["y"]

        fx = load["fx"]
        fy = load["fy"]

        total_fx += fx
        total_fy += fy

        # Moment about pin
        dx = x - x_pin
        dy = y - y_pin

        moment = dx * fy - dy * fx

        total_moment_about_pin += moment

    # -------------------
    # ΣM = 0
    # Solve Roller Reaction
    # -------------------

    span = x_roller - x_pin

    if span == 0:

        return {
            "Error":
            "Pin and Roller cannot be at same x-coordinate."
        }

    By = -total_moment_about_pin / span

    # -------------------
    # ΣFy = 0
    # -------------------

    Ay = -total_fy - By

    # -------------------
    # ΣFx = 0
    # -------------------

    Ax = -total_fx

    # -------------------
    # Determinacy Check
    # -------------------

    m = len(members)
    j = len(nodes)
    r = 3

    return {
        "Members (m)": m,
        "Joints (j)": j,
        "Reactions (r)": r,
        "Determinate": (m + r == 2 * j),

        "Ax": round(Ax, 3),
        "Ay": round(Ay, 3),
        "By": round(By, 3),

        "ΣFx Applied": round(total_fx, 3),
        "ΣFy Applied": round(total_fy, 3),
        "ΣM Applied": round(
            total_moment_about_pin,
            3
        )
    }
