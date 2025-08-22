import os

def parse_configs(conf_dir):
    devices, links = [], []
    for fname in os.listdir(conf_dir):
        if not fname.endswith(".txt"):
            continue
        with open(os.path.join(conf_dir, fname)) as f:
            lines = f.read().splitlines()
        dev = {"name": None, "interfaces": []}
        for line in lines:
            if line.startswith("DEVICE"):
                dev["name"] = line.split()[1]
            elif line.startswith("INT"):
                parts = line.split()
                iface, ip, mask = parts[1], parts[2], parts[3]
                dev["interfaces"].append((iface, ip, mask))
            elif line.startswith("LINK"):
                parts = line.split()
                links.append((parts[1], parts[2], parts[3], parts[4]))
        devices.append(dev)
    return devices, links
