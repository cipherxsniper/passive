from omega_v6.portfolio.channels import load, save

def rebalance():
    data = load()

    total = sum(c["performance_score"] for c in data["channels"])

    for c in data["channels"]:
        weight = c["performance_score"] / total
        c["budget"] = max(0.2, weight * 3)

    save(data)

    return data
