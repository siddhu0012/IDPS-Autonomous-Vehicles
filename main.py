from resource_allocation.allocator import ResourceAllocator
from intrusion_prevention.detector import IntrusionDetector

# Function to simulate metrics (previously in Flask)
def get_metrics():
    return {
        "node1": {"cpu": 50, "memory": 256, "bandwidth": 500},
        "node2": {"cpu": 75, "memory": 128, "bandwidth": 300}
    }

def main():
    # Simulate metrics
    metrics = get_metrics()
    print("Node Metrics:")
    for node, data in metrics.items():
        print(f"  {node}: {data}")

    # Resource Allocation
    nodes = ['node1', 'node2']
    resources = {'cpu': 100, 'memory': 512, 'bandwidth': 1000}
    demand = {
        'node1': {'cpu': 50, 'memory': 256, 'bandwidth': 500},
        'node2': {'cpu': 75, 'memory': 128, 'bandwidth': 300}
    }
    
    allocator = ResourceAllocator(nodes, resources)
    allocation = allocator.allocate_resources(demand)

    print("\nResource Allocation:")
    for node, res in allocation.items():
        print(f"  {node}: {res}")

    # Intrusion Detection
    detector = IntrusionDetector()
    packet = "malicious_payload detected"
    action = detector.detect_intrusion(packet)

    print("\nIntrusion Action:", action)

if __name__ == "__main__":
    main()
