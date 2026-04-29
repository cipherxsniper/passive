from omega_core.graph.engine import ExecutionGraph
from omega_core.graph.runtime import GraphRuntime
from omega_core.graph.build_media_graph import build_graph
from omega_core.graph.handlers import *

def run_omega_graph(script):
    graph = ExecutionGraph()

    for node in build_graph(script):
        graph.add_node(node)

    runtime = GraphRuntime(graph)

    handlers = {
        "script_gen": script_gen,
        "tts": tts,
        "video_build": video_build,
        "youtube_upload": youtube_upload
    }

    runtime.run(handlers)
    return graph.nodes
