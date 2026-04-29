

class NeuralCTR:

    def __init__(self):

        self.w1 = 0.4
        self.w2 = 0.4
        self.w3 = 0.2

    def predict(self, title_score, trend_score, length_score):

        return (
            title_score * self.w1 +
            trend_score * self.w2 +
            length_score * self.w3
        )

    def train(self, ctr, title_score, trend_score, length_score):

        pred = self.predict(title_score, trend_score, length_score)

        error = ctr - pred

        lr = 0.05

        self.w1 += lr * error * title_score
        self.w2 += lr * error * trend_score
        self.w3 += lr * error * length_score
