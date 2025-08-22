import os
import networkx as nx
import matplotlib.pyplot as plt

def build_topology(devices, links):
    G = nx.Graph()
    import json
    # Add all devices (routers, switches, and PCs)
    for d in devices:
        # Convert interfaces list to a JSON string for GraphML compatibility
        G.add_node(d["name"], 
                  interfaces=json.dumps(d["interfaces"]),
                  type=d.get("type", "router"))  # Default to router if not specified
    
    # Add PC endpoints from endpoints.yaml
    try:
        import yaml
        with open("data/endpoints.yaml") as f:
            endpoints = yaml.safe_load(f)
            for ep in endpoints:
                G.add_node(ep["name"], 
                          type="pc",
                          ip=ep["ip"],
                          vlan=ep.get("vlan", 1),
                          interfaces=json.dumps([("eth0", ep["ip"], "255.255.255.0")]))
    except Exception as e:
        print(f"Warning: Could not load endpoints: {e}")
    
    # Add all links
    for l in links:
        G.add_edge(l[0], l[2], iface1=l[1], iface2=l[3])
    return G

def save_graph_artifacts(G, outdir="out"):
    """
    Generate and save network topology visualization and GraphML file.
    
    Args:
        G: NetworkX graph object containing the network topology
        outdir: Output directory for generated files
    """
    # Create output directory if it doesn't exist
    os.makedirs(outdir, exist_ok=True)
    
    # Save GraphML file for programmatic access
    nx.write_graphml(G, os.path.join(outdir, "topology.graphml"))
    
    # Create network visualization
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, k=1, iterations=50)
    
    # Draw nodes with different colors and shapes based on device type
    routers = [n for n,d in G.nodes(data=True) if d.get('type','router') == 'router']
    switches = [n for n,d in G.nodes(data=True) if d.get('type') == 'switch']
    pcs = [n for n,d in G.nodes(data=True) if d.get('type') == 'pc']
    
    # Draw different device types
    nx.draw_networkx_nodes(G, pos, nodelist=routers, node_color='lightblue',
                          node_size=2000, node_shape='o', label='Routers')
    nx.draw_networkx_nodes(G, pos, nodelist=switches, node_color='lightgreen',
                          node_size=2000, node_shape='s', label='Switches')
    nx.draw_networkx_nodes(G, pos, nodelist=pcs, node_color='lightgray',
                          node_size=1500, node_shape='^', label='PCs')
    
    # Draw edges and labels
    nx.draw_networkx_edges(G, pos, width=2, edge_color='gray')
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    
    # Add legend and title
    plt.title("Network Topology Visualization", pad=20, size=16)
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
    
    # Remove axis
    plt.axis('off')
    
    # Save the visualization
    plt.savefig(os.path.join(outdir, "topology.png"), 
                bbox_inches='tight', 
                dpi=300)
    plt.close()
