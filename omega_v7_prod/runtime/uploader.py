from omega_v3.pipeline.upload import upload_video
from omega_v7_prod.logs.logger import log
from omega_v7_prod.retry.retry import retry

def safe_upload(video, title):

    def task():
        log("UPLOAD_START", title)
        result = upload_video(video, title)
        log("UPLOAD_SUCCESS", result)
        return result

    return retry(task)
