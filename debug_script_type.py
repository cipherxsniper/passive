from omega_core.omega_core import OmegaCore

engine = OmegaCore()

scripts = engine.generate_candidates(["test"])

print("TYPE:", type(scripts))
print("VALUE:", scripts)
