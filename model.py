class ProbabilityModel:
    
    def __init__(self):
        self.base_5 = 0.008
        self.base_4 = 0.06

    def probability_5(self, pity_5):

        if pity_5 >= 79:
            return 1.0

        if pity_5 >= 60:
            return 0.02 + (pity_5 - 60) * 0.05

        bloque = pity_5 // 10
        return self.base_5 + bloque * 0.002