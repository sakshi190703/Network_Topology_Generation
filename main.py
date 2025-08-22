#!/usr/bin/env python3
"""
Network Topology Generator and Analyzer
-------------------------------------
This tool takes network configuration files and generates a visual network topology,
validates the configuration, and analyzes network performance.

Usage:
    python main.py --conf ./conf --endpoints ./data/endpoints.yaml
"""

import argparse
from tool import parser, topology, validate, loadplan, simulate, threads_ipc

def main():
    # Set up command line arguments
    parser_cli = argparse.ArgumentParser(
        description="Network Topology Generator and Analyzer",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser_cli.add_argument("--conf", required=True,
                           help="Directory containing device configuration files")
    parser_cli.add_argument("--endpoints", required=True,
                           help="YAML file containing endpoint (PC) configurations")
    args = parser_cli.parse_args()

    # Step 1: Parse configuration files
    print("\n📂 Reading network configurations...")
    devices, links = parser.parse_configs(args.conf)
    
    # Display parsed network devices
    print("\n=== 📱 NETWORK DEVICES ===")
    for device in devices:
        print(f"Device: {device['name']}")
        if device['interfaces']:
            print("  Interfaces:")
            for iface in device['interfaces']:
                print(f"    - {iface[0]}: IP {iface[1]}, Mask {iface[2]}")
        else:
            print("  No interfaces configured")
    
    # Display network connections
    print("\n=== 🔗 NETWORK CONNECTIONS ===")
    for link in links:
        print(f"Connected: {link[0]}({link[1]}) ←→ {link[2]}({link[3]})")

    # Step 2: Build and visualize network topology
    print("\n🔨 Building network topology...")
    G = topology.build_topology(devices, links)
    topology.save_graph_artifacts(G, outdir="out")
    print("✨ Network diagram saved as 'out/topology.png'")

    # Step 3: Validate network configuration
    print("\n=== 🔍 NETWORK VALIDATION ===")
    validation_results = validate.run_validations(G)
    if not validation_results['duplicate_ips'] and not validation_results['loops_detected']:
        print("✅ No configuration issues found")
    else:
        if validation_results['duplicate_ips']:
            print("⚠️  Duplicate IP addresses detected:")
            for dup in validation_results['duplicate_ips']:
                print(f"  - IP {dup['ip']} used {dup['count']} times")
        if validation_results['loops_detected']:
            print("⚠️  Routing loops detected!")

    # Step 4: Analyze network load and capacity
    print("\n=== 📊 NETWORK PERFORMANCE ANALYSIS ===")
    load_report = loadplan.run_loadplan(G, args.endpoints)
    print("Link Utilization:")
    for link in load_report['links']:
        util = link['utilization'] * 100
        status = "🟢" if util < 50 else "🟡" if util < 80 else "🔴"
        print(f"  {status} {link['edge']}: {util:.1f}% utilized")
    print(f"Total Network Demand: {load_report['total_endpoint_demand_mbps']} Mbps")

    # Step 5: Run network simulation
    print("\n=== 🔄 NETWORK SIMULATION ===")
    sim_results = simulate.run_day1(G, args.endpoints)
    print("Device Connectivity:")
    for node in sim_results['neighbors']:
        print(f"  📱 {node['node']} connects to: {', '.join(node['neighbors'])}")
    
    # Step 6: Demonstrate inter-device communication
    print("\n=== 📡 NETWORK COMMUNICATION TEST ===")
    thread_results = threads_ipc.run_threads(devices)
    for device, stats in thread_results.items():
        print(f"  Device {device}: {stats['messages']} messages processed")

if __name__ == "__main__":
    main()
