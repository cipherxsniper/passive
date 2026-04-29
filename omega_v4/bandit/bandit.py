import random

class MultiArmedBandit:
    def __init__(self, arms):
        self.arms = arms

        # initialize stats
        self.counts = {a: 1 for a in arms}
        self.values = {a: 0.5 for a in arms}

    def select_arm(self, epsilon=0.2):
        """
        epsilon-greedy selection:
        - explore (random)
        - exploit (best known)
        """

        if random.random() < epsilon:
            return random.choice(self.arms)

        return max(self.arms, key=lambda a: self.values[a])

    def update(self, arm, reward):

        self.counts[arm] += 1

        # incremental update (running average)
        n = self.counts[arm]
        value = self.values[arm]

        self.values[arm] = value + (reward - value) / n


    def best_arm(self):
        return max(self.values, key=self.values.get)
