

def build_script(title):

    return {
        "hook": f"You’re not supposed to understand this about: {title}",
        "body": f"Most people completely misunderstand {title}. Here's why it matters.",
        "retention_hook": "Wait until the end — this changes everything.",
        "cta": "This is what nobody tells you."
    }


def to_voice_text(script):

    return f"{script['hook']} {script['body']} {script['retention_hook']}"
