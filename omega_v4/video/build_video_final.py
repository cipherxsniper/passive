import subprocess
import os
from omega_v4.audio.voice_engine import tts
from omega_v4.video.media_engine import get_stock_video

def build_video(script, _, output_path):

    try:
        # 1. Get video (REAL SOURCE ONLY)
        video_url = get_stock_video()

        # 2. Generate voice from script
        narration_text = f"{script['hook']} {script['story']} {script['ending']}"
        audio_file = tts(narration_text)

        if not audio_file:
            print("❌ No audio generated")
            return False

        # 3. Download video safely
        temp_video = "temp_video.mp4"
        subprocess.run(["curl", "-L", video_url, "-o", temp_video], check=True)

        # 4. Build final video (NO TEXT INPUT BUG)
        cmd = [
            "ffmpeg",
            "-y",
            "-i", temp_video,
            "-i", audio_file,
            "-shortest",
            "-vf", "scale=1080:1920",
            "-c:v", "libx264",
            "-c:a", "aac",
            output_path
        ]

        subprocess.run(cmd, check=True)

        print(f"✅ Video built: {output_path}")

        # cleanup
        os.remove(temp_video)
        os.remove(audio_file)

        return True

    except Exception as e:
        print(f"❌ Build failed: {e}")
        return False
