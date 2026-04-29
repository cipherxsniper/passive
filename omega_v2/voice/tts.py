import os

def generate_voice(text):
    output = "output/voice.mp3"

    os.system(f'echo "{text}" | espeak -w {output} 2>/dev/null')

    return output
