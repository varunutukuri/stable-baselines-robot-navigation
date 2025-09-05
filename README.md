# Stable Baselines3: MountainCar and Robot Navigation

Use Stable Baselines3 (PyTorch) to train agents on MountainCar‑v0 and a custom robot navigation environment. Includes reward shaping via Gymnasium wrappers and a modified mini‑episode navigation variant.

Important notes:
- Install Gymnasium, Classic Control, PyGame, PyTorch, and `stable-baselines3[extra]`.
- Use SB3’s PyTorch backend; you will write minimal training code and a custom callback for logging/testing/saving.
- Keep submitted models small (≤ 10 MB for navigation tasks).

## 1) Repo contents
- `RobotNavigation.py`: fully implemented `RobotNavigationEnv` (lidar + GPS observations, 4‑action grid movement, obstacles, rendering)
- `training3.py`: scaffold with `LoggingAndSavingCallback` for SB3 training on `RobotNavigationEnv`; you must implement callback logic and training
- `training4.py`: modified environment wrapper `ModifiedRobotNavigationEnv` and skeleton to train on continuous mini‑episode goals; fill `conventional_policy` and training + custom callback
- `RobotNavigation_Testing.py` / `RobotNavigation_Testing2.py`: run a saved model (`MODEL3`/`MODEL4`) for one episode and print summed reward
- `visualize3.py`, `visualize4.py`: SB3 DQN training/eval scaffolds to be filled for MountainCar and the modified wrapper task
- `model performance/`: analysis utilities and logs
- `programming_assignment_5.pdf`: instructions with sections on SB3, wrappers, reward shaping, and navigation

## 2) Installation
```bash
pip install gymnasium pygame numpy torch stable-baselines3[extra]
```
If needed for classic control: `pip install gymnasium[classic-control]`.

## 3) Get familiar with Stable Baselines (MountainCar)
- Copy `training1.py` and fill 4–6 lines to instantiate and train SB3 DQN for MountainCar
- Read SB3 DQN docs and review parameters like `train_freq`, `buffer_size`, `learning_rate`, `batch_size`, `target_update_interval`, `learning_starts`, `exploration_initial_eps`, `exploration_final_eps`, `policy_kwargs`
- Modify a couple of parameters to demonstrate you experimented (document them via comments)
- Save the model and re‑load to visualize its performance

## 4) Reward shaping with a Gymnasium wrapper (MountainCar)
- Copy `training2.py` and implement a general Gym wrapper to shape rewards without altering original rewards at test time
- Suggested shaping components (weighted sum):
  - Goal position proximity (+ as the car approaches 0.5)
  - Positive shaping based on speed (encourage momentum)
  - Penalty for reaching/falling into the left ditch forever
- Train a DQN on the modified environment; keep the NN small and the final zip model under 1 MB
- Submit `training2.py` and the final model zip as `MODEL2`

## 5) Robot Navigation with SB3
Environment summary (`RobotNavigationEnv`):
- Observation: 38‑dim vector `[36 lidar distances, x, y]`
- Action: Discrete(4) = up/down/left/right
- Reward: negative distance to goal; −10000 on collision; +1000 on reaching goal; truncation by horizon

Deliverables via `training3.py`:
- Implement `LoggingAndSavingCallback` with:
  - Episode reward accumulation and periodic write to `training_log.npy`
  - Every `test_period` steps: save `LATEST_MODEL.zip`; test average sum of rewards over `test_count` episodes in a fresh env; append to `testing_log.npy`; update `BEST_MODEL.zip` if best so far
- Train an SB3 agent (e.g., DQN/PPO) on `RobotNavigationEnv`, keep the model under 10 MB
- Save final model as `MODEL3`

Testing: use `RobotNavigation_Testing.py` to simulate one episode and print total reward; optional render by setting `render_mode='human'`.

## 6) Don’t Use a Bazooka to Kill an Ant! (Modified env)
- The problem is split into mini‑episodes of length `H`. At each mini‑episode the agent outputs a continuous displacement `(δx, δy)` toward an intermediate grid‑snapped goal; inside the mini‑episode the robot follows a conventional policy to move to that intermediate goal while avoiding obstacles
- `training4.py` implements `ModifiedRobotNavigationEnv` (action space Box for `(δx, δy)`) and the mini‑episode simulation; you must:
  - Implement `conventional_policy(robot_position, goal_intermediate)` that maps to discrete moves {-1,0,1,2,3} while respecting tolerance and obstacle checks
  - Add a custom callback (copy from Section 6 and adjust) and train an agent; save latest and best models periodically
- Submit `MODEL4` and `training4.py`

Testing: use `RobotNavigation_Testing2.py` which loads `MODEL4` and runs a single episode.

## 7) How to run
```bash
# MountainCar warmup (fill in training1.py first)
python training1.py

# Reward shaping + wrapper
python training2.py

# Robot Navigation (discrete)
python training3.py
python RobotNavigation_Testing.py

# Modified navigation (mini-episodes, continuous delta)
python training4.py
python RobotNavigation_Testing2.py
```

## 8) Tips
- Keep architectures modest to fit within size limits
- Save models periodically; long trainings can be interrupted
- Use vectorized envs if you want faster training; not required
- Prefer deterministic evaluation for logging; keep testing env separate from training

## 9) Academic integrity
Use this repository for educational/portfolio purposes. Implement the wrappers, callbacks, and training code yourself following the assignment rules.
