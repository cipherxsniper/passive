from omega_core.omega_core import OmegaCore
from core.reddit_engine import fetch_reddit
from omega_v4.intelligence.script_engine_v2 import build_script

print("\n🚀 OMEGA SELF-LEARNING SYSTEM BOOT\n")

try:
    posts = fetch_reddit()
except Exception as e:
    print("⚠️ Reddit failed → using fallback topics")
    posts = [None, None, None, None, None]

scripts = []

for p in posts[:5]:
    scripts.append(build_script(p))

engine = OmegaCore()
engine.run(scripts)
