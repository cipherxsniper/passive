import random


class BanditV3:

    def __init__(self):

        self.weights = {}

    def score(self, title):

        if title not in self.weights:
            self.weights[title] = 0.5

        return self.weights[title]

    def select(self, candidates):

        scored = [(c, self.score(c["title"])) for c in candidates]

        scored.sort(key=lambda x: x[1], reverse=True)

        return scored[0][0]

    def update(self, title, reward):

        if title not in self.weights:
            self.weights[title] = 0.5

        # reinforcement learning update
        self.weights[title] += 0.1 * (reward - self.weights[title])
