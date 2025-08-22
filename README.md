# Network Topology Generator and Analyzer 🌐

A Python tool that generates, validates, and analyzes network topologies from configuration files. Perfect companion for Cisco Packet Tracer designs!

![Network Topology Example](out/topology.png)

## 🌟 Features

- 📋 Parses network device configurations
- 🔍 Validates IP addressing and connectivity
- 📊 Analyzes network load and capacity
- 🖼️ Generates visual network topology diagrams
- 🔄 Simulates basic network behavior
- 📡 Tests inter-device communication

## 🚀 Quick Start

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd router0_network_tool
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the tool:
   ```bash
   python main.py --conf ./conf --endpoints ./data/endpoints.yaml
   ```

## 📁 Project Structure

```
router0_network_tool/
├── main.py              # Main entry point
├── conf/               # Device configurations
│   ├── Router0.txt     # Router configurations
│   ├── Router1.txt
│   ├── Router2.txt
│   └── Switch0.txt
├── data/
│   └── endpoints.yaml  # End device (PC) configurations
└── tool/              # Core functionality
    ├── topology.py    # Network topology builder
    ├── validate.py    # Configuration validator
    ├── loadplan.py    # Network load analysis
    ├── simulate.py    # Network simulation
    └── threads_ipc.py # Inter-process communication
```

## 📝 Configuration Format

### Device Configuration (conf/*.txt):
```
DEVICE Router0
INT g0/0 192.168.10.1 255.255.255.0
INT g0/1 10.1.1.1 255.255.255.252
LINK Router0 g0/1 Router1 g0/1
```

### Endpoint Configuration (data/endpoints.yaml):
```yaml
- name: PC0
  ip: 192.168.10.10
  vlan: 10
  demand_mbps: 200
```

## 🔍 Validation Checks

- Duplicate IP addresses
- Network connectivity
- Routing loops
- Interface configurations
- Link utilization

## 📊 Output

1. Network device configurations
2. Connection details
3. Validation report
4. Performance analysis
5. Simulation results
6. Visual network topology diagram

## 🛠️ Requirements

- Python 3.8+
- NetworkX
- Matplotlib
- PyYAML
- lxml

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
