from omega_core.parser import parse_script
from omega_v4.video.build_video_final import build_video

class OmegaExecutor:

    def run(self, scripts):
        results = []

        for raw_script in scripts:

            script = parse_script(raw_script)

            try:
                output = build_video(script, None, f"media/output/{script.title}.mp4")
                results.append({
                    "title": script.title,
                    "status": "success",
                    "output": output
                })

            except Exception as e:
                results.append({
                    "title": script.title,
                    "status": "failed",
                    "error": str(e)
                })

        return results
