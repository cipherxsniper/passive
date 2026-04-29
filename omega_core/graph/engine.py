from omega_core.graph.node import Node

class ExecutionGraph:
    def __init__(self):
        self.nodes = {}

    def add_node(self, node: Node):
        self.nodes[node.id] = node

    def get_ready_nodes(self):
        ready = []
        for node in self.nodes.values():
            if node.status == "pending":
                if all(self.nodes[d].status == "done" for d in node.deps):
                    ready.append(node)
        return ready

    def mark_done(self, node_id, outputs=None):
        node = self.nodes[node_id]
        node.status = "done"
        if outputs:
            node.outputs = outputs

    def mark_failed(self, node_id):
        node = self.nodes[node_id]
        node.status = "failed"
        node.retries += 1
