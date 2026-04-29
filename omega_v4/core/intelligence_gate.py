from omega_v4.ml.retention_model import predict_retention
from omega_v4.ml.viral_model import predict_viral_score


def evaluate(title):

    retention = predict_retention(title)

    viral = predict_viral_score(title, retention["score"])

    print("📉 retention:", retention["score"])
    print("🔥 viral score:", viral)

    return {
        "title": title,
        "retention": retention,
        "viral": viral
    }


def should_build(metrics):

    return metrics["viral"] > 0.55
