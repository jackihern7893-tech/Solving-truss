import math

def solve_truss(nodes, members, supports, loads):

    # Basic determinate check

    m = len(members)
    j = len(nodes)

    r = 0

    for support in supports:

        if support["type"] == "Pin":
            r += 2

        elif support["type"] == "Roller":
            r += 1

    determinate = (m + r == 2 * j)

    # Sum applied loads

    total_fx = 0.0
    total_fy = 0.0

    for load in loads:

        total_fx += load["fx"]
        total_fy += load["fy"]

    # Simple reaction estimate
    # (works only for the common pin/roller educational setup)

    Ax = -total_fx
    Ay = -total_fy / 2
    By = -total_fy / 2

    return {
        "Members (m)": m,
        "Joints (j)": j,
        "Reactions (r)": r,
        "Determinate": determinate,
        "Total Fx": total_fx,
        "Total Fy": total_fy,
        "Ax": round(Ax, 3),
        "Ay": round(Ay, 3),
        "By": round(By, 3)
    }
