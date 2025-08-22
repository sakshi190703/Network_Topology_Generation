import threading, queue

def device_thread(name, q, stats):
    for i in range(3):
        q.put(f"{name} message {i}")
        stats[name]["messages"] += 1

def run_threads(devices):
    stats = {d["name"]: {"messages": 0} for d in devices}
    q = queue.Queue()
    threads = []
    for d in devices:
        t = threading.Thread(target=device_thread, args=(d["name"], q, stats))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    return stats
