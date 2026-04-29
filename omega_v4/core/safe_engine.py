from omega_v4.core.import_guard import import_omega


def run_engine():

    trends = import_omega("omega_v4.intelligence.signals")

    print("🎬 Omega production engine online")

    return trends
