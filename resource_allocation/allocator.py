import logging

# Logging Configuration
logging.basicConfig(filename='edge_computing.log', level=logging.INFO, format='%(asctime)s - %(message)s')

class ResourceAllocator:
    def __init__(self, nodes, resources):
        self.nodes = nodes
        self.resources = resources

    def allocate_resources(self, demand):
        allocation = {}
        for node in self.nodes:
            allocation[node] = {
                'cpu': min(demand[node]['cpu'], self.resources['cpu']),
                'memory': min(demand[node]['memory'], self.resources['memory']),
                'bandwidth': min(demand[node]['bandwidth'], self.resources['bandwidth'])
            }
        logging.info("Resource allocation completed.")
        return allocation

    def adjust_allocation(self, node, adjustment):
        # Example method to adjust resource allocation dynamically
        if node in self.resources:
            self.resources[node] += adjustment
            logging.info(f"Adjusted resource allocation for {node} by {adjustment}")
