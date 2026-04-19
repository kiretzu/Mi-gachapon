import random

class GachaSimulator:

    def __init__(self, model):
        self.model = model
        self.pity_5 = 0
        self.pity_4 = 0
        self.total_pulls = 0

    def pull(self, bonus=0): 
        self.pity_5 += 1
        self.pity_4 += 1
        self.total_pulls += 1

        prob5 = self.model.probability_5(self.pity_5) + bonus
        prob5 = min(prob5, 1.0)

        roll = random.random()

        if roll < prob5:
            self.pity_5 = 0
            self.pity_4 = 0
            return 5

        if self.pity_4 >= 10:
            self.pity_4 = 0
            return 4

        if roll < prob5 + self.model.base_4:
            self.pity_4 = 0
            return 4

        return 3