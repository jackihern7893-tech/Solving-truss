def solve_truss(nodes, members, supports, loads):

    return {
        "Node Count": len(nodes),
        "Member Count": len(members),
        "Support Count": len(supports),
        "Load Count": len(loads)
    }
