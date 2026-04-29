import sys
from omega_v4.core.engine import OmegaEngine


def main():

    engine = OmegaEngine()

    if len(sys.argv) < 2:
        print("Usage: omega upload to youtube")
        return

    command = " ".join(sys.argv[1:])

    if command == "upload to youtube":
        engine.run_cycle()

    else:
        print("Unknown command:", command)


if __name__ == "__main__":
    main()
