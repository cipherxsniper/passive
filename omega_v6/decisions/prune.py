from omega_v6.portfolio.channels import load, save

def prune():
    data = load()

    before = len(data["channels"])

    data["channels"] = [
        c for c in data["channels"]
        if c["performance_score"] > 0.5
    ]

    save(data)

    after = len(data["channels"])

    print(f"🧹 Pruned {before - after} low-performance channels")

    return data
