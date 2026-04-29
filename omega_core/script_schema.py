SCRIPT_SCHEMA = {
    "type": "object",
    "required": ["title", "hook", "story", "ending"],
    "properties": {
        "title": {"type": "string"},
        "hook": {"type": "string"},
        "story": {"type": "string"},
        "ending": {"type": "string"}
    }
}
