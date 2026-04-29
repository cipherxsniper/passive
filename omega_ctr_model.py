import torch
import torch.nn as nn
import torch.optim as optim

# =========================
# 🧠 NEURAL CTR MODEL
# =========================

class CTRNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(3, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.net(x)


# =========================
# 📊 TRAINING LOOP
# =========================

def train(X, y):

    model = CTRNet()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    loss_fn = nn.MSELoss()

    X = torch.tensor(X, dtype=torch.float32)
    y = torch.tensor(y, dtype=torch.float32).view(-1, 1)

    for epoch in range(50):

        pred = model(X)
        loss = loss_fn(pred, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        print("epoch", epoch, "loss", loss.item())

    torch.save(model.state_dict(), "omega_ctr_model.pt")


# =========================
# 🔁 HYBRID RL + NEURAL SCORER
# =========================

def hybrid_score(model, state, rl_weights):

    x = torch.tensor([
        state["hook"],
        state["trend"],
        state["title_length"]
    ], dtype=torch.float32)

    nn_score = model(x).item()

    rl_score = (
        state["hook"] * rl_weights["hook"] +
        state["trend"] * rl_weights["trend"] +
        state["title_length"] * rl_weights["title"]
    )

    # blend neural + reinforcement learning
    return (0.7 * nn_score) + (0.3 * rl_score)


# =========================
# 🚀 MODEL LOADER
# =========================

def load_model():
    model = CTRNet()
    model.load_state_dict(torch.load("omega_ctr_model.pt", map_location="cpu"))
    model.eval()
    return model
