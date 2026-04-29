import json
from omega_core.types import Script

def parse_script(raw):
    """
    Converts ANY model output into a strict Script object.
    Eliminates 'string indices' crashes.
    """

    if isinstance(raw, Script):
        return raw

    if isinstance(raw, dict):
        return Script(
            title=raw.get("title", ""),
            hook=raw.get("hook", ""),
            story=raw.get("story", ""),
            ending=raw.get("ending", "")
        )

    if isinstance(raw, str):
        # fallback: treat whole string as hook
        return Script(
            title="auto",
            hook=raw,
            story=raw,
            ending="auto"
        )

    raise ValueError("Invalid script format")
