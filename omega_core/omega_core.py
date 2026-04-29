from omega_core.executor import OmegaExecutor

class OmegaCore:
    def __init__(self):
        self.engine = OmegaExecutor()

    def run(self, scripts):
        return self.engine.run(scripts)
