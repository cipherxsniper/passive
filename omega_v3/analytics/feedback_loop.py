from omega_v3.analytics.db import log_video
from omega_v3.optimizer.learning import adjust_weights

state = {
    "hook_weight": 1.0,
    "retention_weight": 1.0,
    "trend_weight": 1.0
}

def process_feedback(video_id, title, metrics):
    global state

    views = metrics.get("views", 0)
    watch_time = metrics.get("watch_time", 0)

    log_video(video_id, title, views, watch_time)

    state = adjust_weights(state, {
        "views": views,
        "watch_time": watch_time
    })

    return state
