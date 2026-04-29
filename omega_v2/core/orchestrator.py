from omega_v2.ingest.trends import get_trending
from omega_v2.script.generate import generate_script
from omega_v2.media.stock import fetch_stock
from omega_v2.voice.tts import generate_voice
from omega_v2.render.video import render
from omega_v2.upload.youtube import upload_video

def run():

    print("\n🧠 OMEGA PRODUCTION PIPELINE v2 START\n")

    topic = get_trending()[0]
    script = generate_script(topic)

    stock = fetch_stock(topic)
    voice = generate_voice(script)

    video = render(stock, voice)

    video_id = upload_video(video, topic)

    print("\n🚀 UPLOAD COMPLETE:", video_id)

if __name__ == "__main__":
    run()
