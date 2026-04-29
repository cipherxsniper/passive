from omega_v3.scheduler import schedule_batch

def run():
    print("🧠 OMEGA v3 SCALING SYSTEM START")

    posts = [
        {"title": "Secret money habits", "topic": "money"},
        {"title": "Betrayal story", "topic": "story"},
        {"title": "Hidden psychology trick", "topic": "psychology"}
    ]

    schedule_batch(posts)

if __name__ == "__main__":
    run()
