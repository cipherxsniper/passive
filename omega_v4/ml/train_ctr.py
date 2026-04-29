import torch
import torch.nn as nn
import torch.optim as optim

from omega_v4.rl.state import load
from omega_v4.ml.features import extract_features
from omega_v4.ml.ctr_model import CTRNet


def train():

    data = load()["history"]

    if len(data) < 5:
        print("⚠ not enough data yet")
        return

    X = []
    y = []

    for item in data:

        X.append(extract_features(item["title"]))
        y.append(item["reward"])

    X = torch.tensor(X, dtype=torch.float32)
    y = torch.tensor(y, dtype=torch.float32).view(-1, 1)

    model = CTRNet()
    opt = optim.Adam(model.parameters(), lr=0.001)
    loss_fn = nn.MSELoss()

    for epoch in range(30):

        pred = model(X)
        loss = loss_fn(pred, y)

        opt.zero_grad()
        loss.backward()
        opt.step()

        print("epoch", epoch, "loss", loss.item())

    torch.save(model.state_dict(), "omega_v4/ml/ctr_model.pt")

    print("✅ CTR model trained")


if __name__ == "__main__":
    train()
