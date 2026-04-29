

def retention_curve(views, watch_time):

    if views == 0:
        return 0

    avg_watch = watch_time / views

    # simple decay model
    return max(0, min(1, avg_watch / 60))
