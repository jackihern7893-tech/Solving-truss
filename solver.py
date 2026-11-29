def solve_truss(nodes, members, supports, loads):

    m = len(members)

    j = len(nodes)

    r = 0

    for support in supports:

        if support["type"] == "Pin":
            r += 2

        elif support["type"] == "Roller":
            r += 1

    return {
        "Members (m)": m,
        "Joints (j)": j,
        "Reactions (r)": r,
        "m + r": m + r,
        "2j": 2 * j,
        "Determinate": (m + r == 2 * j)
    }
