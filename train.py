from env import FarmingEnv
from agent import agent

env = FarmingEnv()

for episode in range(50):
    state = env.reset()
    total_reward = 0

    for step in range(20):
        action = agent(state)
        state, reward, done = env.step(action)
        total_reward += reward

        if done:
            break

    print(f"Episode {episode}: Total Reward = {total_reward}")