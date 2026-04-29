import torch
from omega_v4.ml.viral_model import ViralNet

# ---------------------------
# 🧠 LOAD MODEL
# ---------------------------
def load_model():

    model = ViralNet()

    try:
        model.load_state_dict(
            torch.load("omega_v4/ml/viral_model.pt")
        )
    except:
        print("⚠ model not trained yet - using random init")

    model.eval()
    return model


# ---------------------------
# 🧠 FEATURE ENGINE
# ---------------------------
def build_features(item):

    title = item["title"].lower()

    return [
        len(title),
        1 if "why" in title or "secret" in title else 0,
        item.get("score", 0.5),
        0.5  # placeholder historical performance (will evolve later)
    ]


# ---------------------------
# 🧠 NEURAL RANKING
# ---------------------------
def rank(items):

    model = load_model()

    scored = []

    for i in items:

        x = build_features(i)
        score = model(torch.tensor(x, dtype=torch.float32)).detach().numpy()

        ctr, retention = score[0], score[1]

        virality = (0.6 * ctr) + (0.4 * retention)

        scored.append((i, virality))

    scored.sort(key=lambda x: x[1], reverse=True)

    return scored
