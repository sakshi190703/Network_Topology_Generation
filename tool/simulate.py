def run_day1(G, endpoints_file):
    neighbors = []
    for n in G.nodes():
        neighbors.append({"node": n, "neighbors": list(G.neighbors(n))})
    return {"neighbors": neighbors, "reachability": "basic-sim"}
