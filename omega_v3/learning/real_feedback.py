from omega_v3.learning.weights import adjust_weights
from omega_v3.learning.error import compute_error

def apply_real_feedback(title, predicted_score, metrics, revenue):

    views = metrics["views"]

    error = compute_error(predicted_score, views)

    adjust_weights(error)

    print("📊 REAL METRICS RECEIVED")
    print("👁 views:", views)
    print("⏱ watch_time:", metrics["watch_time"])
    print("👍 likes:", metrics["likes"])
    print("💰 revenue:", revenue)
    print("📉 error:", error)
