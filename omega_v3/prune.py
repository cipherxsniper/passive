def should_keep(metrics):
    return metrics["views"] > 2000 and metrics["retention"] > 0.35
