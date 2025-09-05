import numpy as np
import gymnasium as gym
import pygame
# Write just ONE line of code below this comment to import DQN from stable baseline


def visualize_model_performance(model):
    env = gym.make('MountainCar-v0', render_mode='human')
    
    x, _ = env.reset()
    total_reward = 0
    terminated, truncated = False, False
    while not(terminated) and not(truncated):
        action, _ = model.predict(x)
        x, reward, terminated, truncated, _ = env.step(action)
        total_reward += reward
    
    print('Total reward = {}'.format(total_reward))
    env.close()
    # pygame.display.quit() # Use this line when the display screen is not going away
        

class Custom_Wrapper(gym.Wrapper):
    def __init__(self, env):
        super().__init__(env)

    def step(self, action):
        observation, reward, terminated, truncated, info = self.env.step(action)
        
        # Write your own code here to implement the modified reward.
        modified_reward = reward # Replace this line with the modified reward.
        
        return observation, modified_reward, terminated, truncated, info


# Initiate the mountain car environment.
env = gym.make('MountainCar-v0')


# Write just one line of code below this comment to create a modified environment using Custom_Wrapper class.


# Write just TWO lines of code below this comment to train a DQN model for mountain car.


# Close the mountain car environment.
env.close


# Write just ONE line of code below to save the DQN model that you have trained.
# YOU HAVE TO SUBMIT THIS MODEL. THE NAME OF THE MODEL MUST BE MODEL2.
# THE MODEL THAT YOU SUBMIT MUST NOT EXCEED 1 MB. ELSE ZERO FOR SECTION 4.


# Write just ONE line of code below this comment to call visualize_model_performance in order to test the performance of the trained model