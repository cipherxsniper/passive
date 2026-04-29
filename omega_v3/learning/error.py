def compute_error(predicted, actual_views):
    actual_score = min(actual_views / 10000, 1.0)
    error = actual_score - predicted
    return error
