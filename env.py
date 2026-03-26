import random

class FarmingEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.moisture = random.randint(40, 60)
        self.health = 100
        self.rain = random.choice([0, 1])
        return self.state()

    def state(self):
        return {
            "moisture": self.moisture,
            "rain": self.rain,
            "health": self.health
        }

    def step(self, action):
        reward = 0

        # Action: irrigate
        if action == 1:
            self.moisture += 15

        # Rain effect
        if self.rain:
            self.moisture += 10

        # Clamp
        self.moisture = max(0, min(self.moisture, 100))

        # Reward logic
        if 40 <= self.moisture <= 70:
            reward = 1
        else:
            reward = -1
            self.health -= 5

        # Update rain
        self.rain = random.choice([0, 1])

        done = self.health <= 0

        return self.state(), reward, done