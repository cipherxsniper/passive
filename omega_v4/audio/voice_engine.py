import asyncio
import edge_tts

VOICE = "en-US-GuyNeural"

async def _generate(text, output_file):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_file)

def tts(text, output_file="temp_audio.mp3"):
    try:
        asyncio.run(_generate(text, output_file))
        return output_file
    except Exception as e:
        print(f"⚠️ TTS error: {e}")
        return None
