
def generate_voice(text, out_file="omega_v4/output/voice.mp3"):
    """
    Fallback voice system (NO DEPENDENCIES)
    Prevents pipeline breakage in Termux.
    """

    print("🎧 [VOICE DISABLED - FALLBACK MODE]")
    print("TEXT WOULD BE SPOKEN:")
    print(text)

    return None
