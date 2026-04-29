from omega_v3.learning.error import compute_error
from omega_v3.learning.weights import adjust_weights
from omega_v3.learning.update import update_result

def learning_step(title, predicted_score, views, watch_time):
    error = compute_error(predicted_score, views)

    adjust_weights(error)

    update_result(title, views, watch_time)

    print("🧠 Learning cycle complete")
    print("📊 error:", error)
