import math

def solve_truss(nodes, members, supports, loads):

    m = len(members)
    j = len(nodes)

    r = 0

    for support in supports:

        if support["type"] == "Pin":
            r += 2

        elif support["type"] == "Roller":
            r += 1

    total_fx = sum(load["fx"] for load in loads)
    total_fy = sum(load["fy"] for load in loads)

    return {
        "Members (m)": m,
        "Joints (j)": j,
        "Reactions (r)": r,
        "Determinate": (m + r == 2 * j),
        "Total Fx": total_fx,
        "Total Fy": total_fy,
        "Nodes": len(nodes),
        "Members": len(members),
        "Supports": len(supports),
        "Loads": len(loads)
    }

