1. For all the three models, 100 random instances were created. THESE INTANCES DID NOT CHANGE WITH TEAMS TO REDUCE NOISE AND HENCE MAKE THE GRADING MORE FAIR.

2. For mountain car, a instance consist of the initial position of the car. For robot navigation, a random instance consist of the obstacles and the initial robot position.

3. Average reward was calculated across these 100 instances. For mountain car, reward implies the original reward and not the reward the team created using reward shaping. For robot navigation, other than average reward, I also considered average success ratio of reaching the goal. Both average reward and average success ratio of reaching the goal was given equal weightage during final model performance calculation for robot navigation (MODEL3 and MODEL4).

4. Your score for each model is linearly dependent on the model performance.

CHECK result_analysis.py for details.