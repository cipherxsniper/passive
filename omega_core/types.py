from dataclasses import dataclass
from typing import Optional, List

# =========================
# 🧠 STRUCTURED SCRIPT MODEL
# =========================

@dataclass
class Script:
    title: str
    hook: str
    story: str
    ending: str

@dataclass
class VideoAsset:
    video_path: str
    audio_path: Optional[str] = None

@dataclass
class BuildResult:
    output_path: str
    success: bool
    error: Optional[str] = None
