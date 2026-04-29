class GraphRuntime:
    def __init__(self, engine):
        self.engine = engine

    def run(self, handlers):
        while True:
            ready = self.engine.get_ready_nodes()
            if not ready:
                break

            for node in ready:
                node.status = "running"
                try:
                    result = handlers[node.type](node.inputs)
                    self.engine.mark_done(node.id, result)
                except Exception as e:
                    self.engine.mark_failed(node.id)
                    print("❌ Node failed:", node.id, e)
