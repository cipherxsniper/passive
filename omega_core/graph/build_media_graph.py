from omega_core.graph.node import Node

def build_graph(script):
    return [
        Node(id="script", type="script_gen", inputs={"seed": script}),
        Node(id="audio", type="tts", deps=["script"]),
        Node(id="video", type="video_build", deps=["script", "audio"]),
        Node(id="upload", type="youtube_upload", deps=["video"]),
    ]
