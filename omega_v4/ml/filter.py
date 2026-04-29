import torch

from omega_v4.ml.features import extract_features
from omega_v4.ml.ctr_model import CTRNet


def load_model():

    model = CTRNet()

    try:
        model.load_state_dict(
            torch.load("omega_v4/ml/ctr_model.pt")
        )
    except:
        pass

    model.eval()

    return model


MODEL = load_model()


def should_build(title):

    features = extract_features(title)

    x = torch.tensor(features, dtype=torch.float32)

    with torch.no_grad():

        score = MODEL(x).item()

    print("🧠 predicted CTR:", round(score, 3))

    return score > 0.5
