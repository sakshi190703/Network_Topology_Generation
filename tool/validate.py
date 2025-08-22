def run_validations(G):
    report = {
        "duplicate_ips": [],
        "loops_detected": [],
    }
    ips = {}
    import json
    for n, data in G.nodes(data=True):
        interfaces = data.get("interfaces", [])
        # If interfaces is a string (from GraphML compatibility), decode it
        if isinstance(interfaces, str):
            try:
                interfaces = json.loads(interfaces)
            except Exception as e:
                print(f"Error decoding interfaces for node {n}: {e}")
                print(f"Raw interfaces data: {interfaces}")
                interfaces = []
        
        # Handle each interface tuple safely
        for iface in interfaces:
            try:
                if isinstance(iface, (list, tuple)) and len(iface) >= 2:
                    ip = iface[1]  # Get IP address from tuple
                    if ip:  # Only count non-empty IPs
                        ips[ip] = ips.get(ip, 0) + 1
            except Exception as e:
                print(f"Error processing interface {iface} for node {n}: {e}")
    for ip, count in ips.items():
        if count > 1:
            report["duplicate_ips"].append({"ip": ip, "count": count})
    return report
