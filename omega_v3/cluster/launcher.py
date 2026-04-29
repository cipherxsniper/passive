import multiprocessing

from omega_v3.cluster.worker_ingest import run as ingest
from omega_v3.cluster.worker_render import run as render
from omega_v3.cluster.worker_upload import run as upload

def start_cluster():
    print("🚀 Omega v3.6 Cluster Starting")

    workers = [
        multiprocessing.Process(target=ingest),
        multiprocessing.Process(target=render),
        multiprocessing.Process(target=upload)
    ]

    for w in workers:
        w.start()

    for w in workers:
        w.join()

if __name__ == "__main__":
    start_cluster()
