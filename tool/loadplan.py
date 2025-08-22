import yaml

def run_loadplan(G, endpoints_file):
    with open(endpoints_file) as f:
        endpoints = yaml.safe_load(f)
    report = {"links": [], "total_endpoint_demand_mbps": 0}
    for ep in endpoints:
        report["total_endpoint_demand_mbps"] += ep["demand_mbps"]
    for u, v in G.edges():
        report["links"].append({
            "edge": f"{u}-{v}",
            "capacity_mbps": 1000,
            "demand_mbps": 0,
            "utilization": 0.0
        })
    return report
