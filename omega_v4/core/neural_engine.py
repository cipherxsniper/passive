import time

from omega_v4.intelligence.signals import aggregate_signals
from omega_v4.rl.hybrid import HybridBrain
from omega_v4.video.builder import build_short


class OmegaNeuralV4:

    def __init__(self):

        self.brain = HybridBrain()

    def cycle(self):

        print("\n🧠 OMEGA NEURAL v4 CYCLE")

        try:

            signals = aggregate_signals()

            if not signals:
                print("⚠ no signals, skipping cycle")
                return

            best = max(signals, key=lambda x: x["score"])

            title = best["title"]

            print("📊 selected:", title)

            video = build_short(title)

            print("🎬 video built:", video)

        except Exception as e:

            print("⚠ cycle error (handled):", e)


    def start(self):

        while True:

            self.cycle()

            time.sleep(300)


if __name__ == "__main__":
    OmegaNeuralV4().start()
