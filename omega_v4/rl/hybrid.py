from omega_v4.ml.neural_ctr import NeuralCTR
import random


class HybridBrain:

    def __init__(self):

        self.nn = NeuralCTR()
        self.bandit = {}

    def score(self, title):

        if title not in self.bandit:
            self.bandit[title] = 0.5

        title_score = len(title) / 100
        trend_score = random.random()
        length_score = min(len(title) / 80, 1)

        nn_score = self.nn.predict(title_score, trend_score, length_score)
        bandit_score = self.bandit[title]

        return (0.7 * nn_score) + (0.3 * bandit_score)

    def select(self, candidates):

        best = None
        best_score = -1

        for c in candidates:

            s = self.score(c["title"])

            if s > best_score:
                best = c
                best_score = s

        return best

    def update(self, title, ctr):

        self.bandit[title] = self.bandit.get(title, 0.5) + 0.1 * (ctr - 0.5)
