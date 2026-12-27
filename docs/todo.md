# Project tasks

[Phase 1](#phase-1-initializing-the-project-due-27122026) 
* [Week 1](#step-0--repository--environment--day)
* [Week 2](#step-3--cafe-mechanics-without-rl-week-2)
* [Week 3](#step-4--gymnasium-wrapper-week-3)

[Phase 2](#phase-2-finishing-the-course-experiment-due-1012027)  
* [Week 1](#week-1-26122026--112027--wire-feedback--implement-training-scripts)
* [Week 2](#week-2-212027--1012027--ablation-analysis-writing)

[Phase 3](#phase-3-the-real-game-design-integration-due-cca-mid-feb-2027)

### Report
- [ ] Write the **introduction**
- [ ] Write the **literature review**
- [ ] Write the **experimental setup**
- [ ] Write the **results**
- [ ] Write the **discussion** and **conclusion**
- [ ] Write **abstract**

### Always sync in both repos
- [ ] docs/real_game.md
- [ ] The repo structure in README.md after each commit

### Backlog
- [ ] Consider comparing DQN with Q-learning or SARSA (for course experiment)
- [ ] Add extra agent actions (taking out trash, washing dishes, closing out the cafe, wiping tables) 

## Phase 1: Initializing the project (due 27.12.2026.)

**Week 1**: 30.11.-6.12.  
**Week 2**: 7.12.-13.12.  
**Week 3**: 14.12.-20.12.   
**Week 4**: 21.12.-27.12. (extra week)

<style>
  table {
    border-collapse: collapse;
  }
  td:nth-child(1) {
    font-weight: bold;
  }
  th:nth-child(2),
  td:nth-child(2) {
    border-right: 2px solid white;

  }
  td:nth-child(3) {
    font-weight: bold;
  }
  th:nth-child(4),
  td:nth-child(4) {
    border-right: 2px solid white; 
  }
  td:nth-child(5) {
    font-weight: bold;
  }
  th:nth-child(6),
  td:nth-child(6) {
    border-right: 2px solid white; 
  }
  td:nth-child(7) {
    font-weight: bold;
  }
</style>
| Day   | Duration worked |  Day  | Duration worked |  Day  | Duration worked |   Day  | Duration worked |
| ----- | ------ | ----- | ------ | ----- | ------ |  ----- | ------ |
| 30.11. | cca 4 hrs | 7.12.  | -  |  14.12.   |  cca 0.5 hrs |   21.12.   | - | 
| 1.12. | cca 2 hrs | 8.12.  | -  |  15.12.   |  cca 0.5 hrs |   22.12.   | - | 
| 2.12. | cca 3.5 hrs | 9.12. | -  |  16.12.   | -  |   23.12.   | - | 
| 3.12. | - | 10.12. | -  |  17.12.   | -  |   24.12.   | - | 
| 4.12. | - | 11.12. | -  |  18.12.   | -  |   25.12.   | - | 
| 5.12. | - | 12.12. | cca 1 hr  |  19.12.   | -  |   26.12.   | cca 3 hrs  | 
| 6.12. | - | 13.12. | cca 4.5 hrs  |  20.12.   | -  |   27.12.   |  PHASE 2 STARTS | 

### Step 0 — Repository & Environment (½ day)

- [x] Create the GitHub repo `Kafich-RL` 
- [x] Add the `.gitignore` above
- [x] Create `requirements.txt`
- [x] Create `docs/private/` and move the existing `decisions.md` into it
- [x] Create coplete project structure with empty `py` and `json` files
- [x] Commit: `"chore: initial repo structure, gitignore, requirements"` ***(done 30.11.2026.)***

**NOTE (1.12.2026.)**: I realized that the differences between the course experiment and real game need to be defined better. So, I decided to make another (private repo) to store my code for the real game

- [x] Get the SSH key ***(done: 1.12.2026.)***
- [x] Create new ***private*** repo `Kafich-game` 
- [x] Create repo structure (`.gitignore` update, file structure, open godot)
- [x] Define how each repo is updated (in parallel or the real game is updated after all of the course experiment is finished)
  - **Phase 1** (now → 20.12.2026): `Kafich-RL` is primary. `Kafich-game` is scaffold only.
  - **Phase 2** (21.12.2026 → 22.1.2027(finals start)): Copy attitude.py + reward constants from Kafich-RL to Kafich-game.
  - **Phase 3** (until mid Feb): Kafich-game is primary. Kafich-RL is frozen.
  - `real_game.md` is the only shared file. Sync manually when meaningful changes occur.
- [x] Define what am I presenting: the results of the experiment with DQN BUT how do I demonstrate the game?
  - 10-min presentation: 1 min motivation, 9 min DQN results, 3 min Godot demo, 2 min real-game translation, + Q&A.
  - Live demo: Agent A vs Agent B side-by-side in Godot, both loading trained models via Python bridge.
  - Backup: 2-min screen recording in case the live demo crashes.
  - Report covers the full experiment; presentation is a highlight reel.
  
- [x] Write the `real_game.md` for differences between the versions
- [x] Address the design decisions and algorithm for the real game ***(done: 2.12.2026.)***


### Step 1 — Godot Scene Foundation (Week 1)
- [x] Install Godot 4.x ***(done: July 2026)***
- [x] Create a new 3D project inside godot/
- [x] Add an isometric camera (orthogonal, `(-35.264°, 45°, 0°)` angle)
- [x] Build a 10×10 TileMap floor (scale down from 20×20 for the prototype)
- [x] Add a Player capsule with click-to-move (`player.gd` script)
- [x] Add walls (StaticBody2D) around the cafe perimeter
- [x] Commit: `"feat(godot): isometric cafe scene with player movement"` ***(done 13.12.2026.)***

### Step 2 — De-Risk the Bridge Early (Week 1, Day 5)

Do this before Week 4. The Godot ↔ Python bridge is your highest-risk item. Prove it works with a "hello world" message now.

- [x] Write `python/bridge/server.py` — a 20-line TCP server that prints what it receives
- [x] Write `godot/scripts/bridge.gd` — sends {"msg": "hello"} on _ready()
- [x] Run the server, run the Godot scene, confirm the server prints hello
- [x] Commit: `"feat(bridge): minimal TCP smoke test passing"`  
  Output cmd: 
  ```bash
  python python/bridge/server.py

  [SERVER] Listening on 127.0.0.1:5005... Waiting for Godot to connect.
  [SERVER] Connected to Godot at ('127.0.0.1', 62518)!
  [SERVER] Received from Godot:
  [SERVER] Received from Godot: Hello from Godot!
  [SERVER] Godot disconnected.
  ```
  Output Godot.
  ```bash
  [GODOT] Attempting to connect to Python server...
  [GODOT] Sent to Python: Hello from Godot!
  ```

  ***(done: 13.12.2026.)***
  
- [x] Upgrade the bridge to send mock game data
  cmd output: 
  ```bash
  python python/bridge/server.py

  [SERVER] Listening on 127.0.0.1:5005... Waiting for Godot to connect.
  [SERVER] Connected to Godot at ('127.0.0.1', 54048)!
  [SERVER] Received State: {'attitude': 50, 'customer_patience': 0.8, 'drink_order': 'latte', 'step': 3}
  [SERVER] Sent Action: 8
  [SERVER] Received State: {'attitude': 50, 'customer_patience': 0.8, 'drink_order': 'latte', 'step': 3}
  [SERVER] Sent Action: 7
  [SERVER] Received State: {'attitude': 50, 'customer_patience': 0.8, 'drink_order': 'latte', 'step': 3}
  [SERVER] Sent Action: 4
  [SERVER] Received State: {'attitude': 50, 'customer_patience': 0.8, 'drink_order': 'latte', 'step': 3}
  [SERVER] Sent Action: 9
  [SERVER] Received State: {'attitude': 50, 'customer_patience': 0.8, 'drink_order': 'latte', 'step': 3}
  [SERVER] Sent Action: 4
  ...(and so on)
  ```
  Godot output:
  ```bash
  [GODOT] Attempting to connect to Python server...
  [GODOT] Received Action from Python: 8.0
  [GODOT] Received Action from Python: 7.0
  [GODOT] Received Action from Python: 4.0
  [GODOT] Received Action from Python: 9.0
  [GODOT] Received Action from Python: 4.0
  ...(and so on)
  ```
- [x] Commit: `"feat(bridge): two-way JSON TCP bridge working between Godot and Python"` ***(done: 13.12.2026.)***


### Step 3 — Cafe Mechanics Without RL (Week 2)

- [x] Duplicate `Player.tscn` and make `Agent.tscn`
- [x] Recolor Agent's cylinder so Player and Agent can be differentiated
- [x] Add a counter with `CSGBox3D` (and turn on collision)
- [x] Add a `CanvasLayer` in `Cafe.tscn` as a child of the root
- [x] Add a `Control` node as a child to `CanvasLayer` and rename it **FeedbackUI**. Set its **Layout > Anchors Preset** to **Bottom Wide**.
- [x] Add an `HBoxContainer` as a child to `CanvasLayer` and set its **Layout > Anchors Preset** to **Center Bottom**.
- [x] Right-click the  and Add 3 `Button` nodes to `HBoxContainer`: **PraiseBtn**, **CriticizeBtn**, and **IgnoreBtn** (and add custom msgs)
- [x] Commit: **`"feat(godot): added Agent, Counter, Feedback UI, and connected bridge actions"`** ***(done: 13.12.2026.)***

Customer NPCs:
- [x] `Customer.tscn` spawns at the door, walks to a seat
  - Note: Customer **queue uses 4 slots in front of the counter** (`counter_front` Vector3 in `spawner.gd`).
- [x] `OrderBubble.tscn` shows the ordered drink
  - Implemented as a `Label3D` child inside `Customer.tscn` rather than a separate `OrderBubble.tscn`. Billboard = Enabled.
- [x] `FeedbackPanel.tscn` with 3 buttons: **Praise** / **Criticize** / **Ignore**
  - Note: Embedded inside `Cafe.tscn` under `CanvasLayer/FeedbackUI` rather than a separate `FeedbackPanel.tscn`. Connected in `feedback_ui.gd`; currently prints reward signals to console (will wire to GameManager/bridge in RL step).
- [x] Manual drink-making buttons (no RL — you click the 4 steps yourself)
  - Note: `DrinkUI` **PanelContainer** under **CanvasLayer**; manual recipe is **Boil Water → Add Coffee → Pour → Serve** via `GameManager.attempt_action()` and `serve_drink()`.
- [x] Serve button → customer leaves happy/sad
  - `CustomerSpawner` listens to `GameManager.drink_served`, pops the oldest waiting customer, calls `react_to_service(success)`, which walks them to exit and `queue_free()`s after 3.5s.
- [x] Commit: `"feat(godot): playable cafe loop without RL (safety net)"` ***(done: 26.12.2026.)***

### Step 4 — Gymnasium Wrapper (Week 3)

- [x] Write `python/envs/kafana_env.py` with **reset()**, **step()**, **observation_space**, **action_space**
- [x] Define state as the **29-dimensional vector** from the README
- [x] Define action as the **12 discrete primitives**
- [x] Wire the bridge so the env sends state → receives action
- [x] Test with `gymnasium.utils.env_checker.check_env()`
- [x] Commit: `"feat(python): Gymnasium wrapper passing env_checker"` ***(done: 26.12.2026.)***

### Step 5 — Sanity Check (Week 3, End)
- [x] Run a random policy for 1 hour

    ```bash
    python python/training/train_random.py
    ```

- [x] Confirm: the bridge does not crash, episodes terminate cleanly, rewards accumulate
- [x] Commit: `"chore: random-policy sanity check passing"` ***(done: 26.12.2026.)***

#### **TEST RUN (1 minute)**

```bash
python -m python.training.train_random --minutes 1.0 --seed 42

[RANDOM] t=   5.0s | episodes=10655 | steps=51137 | avg_step_reward=-4.418 | avg_ep_reward=-21.025 | last_obs_shape=(29,)
[RANDOM] t=  10.0s | episodes=21108 | steps=101345 | avg_step_reward=-4.411 | avg_ep_reward=-21.192 | last_obs_shape=(29,)
[RANDOM] t=  15.0s | episodes=29623 | steps=142158 | avg_step_reward=-4.412 | avg_ep_reward=-21.248 | last_obs_shape=(29,)
[RANDOM] t=  20.0s | episodes=39505 | steps=189402 | avg_step_reward=-4.420 | avg_ep_reward=-21.162 | last_obs_shape=(29,)
[RANDOM] t=  25.0s | episodes=50190 | steps=240650 | avg_step_reward=-4.420 | avg_ep_reward=-21.282 | last_obs_shape=(29,)
[RANDOM] t=  30.0s | episodes=60887 | steps=291836 | avg_step_reward=-4.423 | avg_ep_reward=-21.272 | last_obs_shape=(29,)
[RANDOM] t=  35.0s | episodes=71566 | steps=343225 | avg_step_reward=-4.417 | avg_ep_reward=-21.297 | last_obs_shape=(29,)
[RANDOM] t=  40.0s | episodes=82148 | steps=394053 | avg_step_reward=-4.416 | avg_ep_reward=-21.041 | last_obs_shape=(29,)
[RANDOM] t=  45.0s | episodes=92896 | steps=445681 | avg_step_reward=-4.414 | avg_ep_reward=-21.231 | last_obs_shape=(29,)
[RANDOM] t=  50.0s | episodes=103584 | steps=497133 | avg_step_reward=-4.412 | avg_ep_reward=-21.171 | last_obs_shape=(29,)
[RANDOM] t=  55.0s | episodes=114292 | steps=548536 | avg_step_reward=-4.413 | avg_ep_reward=-21.152 | last_obs_shape=(29,)

[RANDOM] Done.
{
  "use_godot": false,
  "duration_sec_target": 60.0,
  "duration_sec_actual": 60.00050497055054,
  "episodes_done": 124885,
  "steps_done": 599283,
  "terminated_count": 124885,
  "truncated_count": 0,
  "total_reward": -2645537.0,
  "avg_step_reward": -4.414503665213263,
  "avg_episode_reward": -21.160212201591513,
  "min_episode_reward": -25.0,
  "max_episode_reward": 42.0,
  "final_info_keys": [
    "action_name",
    "mock_index",
    "drink"
  ]
}
[RANDOM] Summary saved to logs\random_policy_summary.json
[RANDOM] Timeseries saved to logs/random_policy_timeseries.json and logs/random_policy_timeseries.jsonl
[RANDOM] Plot saved to figs\random_policy_rewards.png
```

#### **60 MIN BASELINE RUN**

- **Run type:** Experiment 1 baseline — random action policy in headless mock mode (`use_godot=false`).
- **Seed:** Not fixed for this run; random sampling used for baseline exploration.
- **Wall-clock duration:** 3,600.0 seconds (60 minutes)
- **Total episodes completed:** 7,462,303.
- **Total environment steps:** 35,798,347.
- **Average steps per episode:** ≈ 4.80 (35,798,347 / 7,462,303).
- **Episode terminations:**
  - `terminated_count`: 7,462,303 (100% of episodes ended by environment logic).
  - `truncated_count`: 0 (no step-limit or external truncation failures).
- **Rewards:**
  - Total cumulative reward: `-158,080,261.0`.
  - Average step reward: `-4.4159`.
  - Average episode reward: `-21.1873`.
  - Minimum episode reward: `-25.0`.
  - Maximum episode reward: `+52.0`.
- **Numerical stability:**
  - No non-finite observations or rewards raised exceptions.
  - All 29-dimensional observations remained within expected bounds.
- **Throughput:**
  - ≈ 2,072 episodes per second and ≈ 9,944 steps per second in mock mode.
- **Plot (`figs/random_policy_rewards.png`):**
  - Most episodes cluster between `-25` and `-10`.
  - Occasional spikes reach `0` to `+52` when random actions happen to match part or all of a short recipe by chance.
  - Average is clearly negative (`-21.19`), confirming random behavior fails as expected.
- **Sanity-check conclusion:**
  - Environment loop is stable over a 1-hour continuous run.
  - Episodes terminate cleanly.
  - Rewards accumulate and stay finite.
  - Baseline establishes a clear negative performance floor for DQN Agents A and B to improve upon.
 
<img src="../figs/random_policy_rewards.png" alt="Random Policy rewards" width="600"> 


---


## Phase 2: Finishing the Course Experiment (due 10.1.2027.)


<style>
  table {
    border-collapse: collapse;
  }
  td:nth-child(1) {
    font-weight: bold;
  }
  th:nth-child(2),
  td:nth-child(2) {
    border-right: 2px solid white;

  }
  td:nth-child(3) {
    font-weight: bold;
  }
  th:nth-child(4),
  td:nth-child(4) {
    border-right: 2px solid white; 
  }
  td:nth-child(5) {
    font-weight: bold;
  }
</style>
| Day    | Duration worked |  Day  | Duration worked |  Day  | Duration worked | 
| ------ | ----------- | -----| --------- | ----- | ------- | 
| 26.12. | cca 5.5 hrs | 2.1. |           | 9.1.  |         | 
| 27.12. | cca 2.5 hrs | 3.1. |           | 10.1. |         |  
| 28.12. |             | 4.1. |           |       |         | 
| 29.12. |             | 5.1. |           |       |         |  
| 30.12. |             | 6.1. |           |       |         |  
| 31.12. |      -      | 7.1. |           |       |         |    
| 1.1.   |             | 8.1. |           |       |         |   


### Week 1: 26.12.2026 – 1.1.2027 — Wire feedback + implement training scripts

#### 26.12. — Manager feedback + attitude inside KafanaEnv
- [x] Add `feedback_mode` parameter to `KafanaEnv`:
  - `"never"` (Agent A: always "none")
  - `"always"` (Agent B: manager gives praise/criticism based on drink outcome)
  - `"sparse_10"` (ablation: feedback only 10% of the time)
- [x] Implement attitude update in env:
  - praise → +5, criticism → −10, ignored good work → −1
  - customer angry → −5, customer happy → +2
- [x] Add attitude to 29-dim observation (already dimension #8, verify normalization 0–1)
- [x] Add last manager feedback one-hot to observation (already dimensions #9–11, verify)
  * **Feedback modes work as intended** (`never`, `always`, `sparse_10`).
  * **Attitude loop works**:
    * criticism -10, angry customer -5, wait-penalty when attitude < 30.
    * attitude is correctly normalized into observation (dimension 8).
  * **Reward math is correct**:
    * wrong step -4, criticism -15, angry -10, wait penalty -5.
  * **Episodes under random policy are very short (~4 steps)** because wrong steps decay patience quickly. This is fine for the baseline, and it means DQN will need to learn the first few steps fast — which is exactly where feedback helps most.
  * **No bug in determinism** — same seed gives same actions and same episode end across modes, which is what you want for fair comparison.

- [x] Commit: `"feat(env): manager feedback modes + attitude update in KafanaEnv"` ***(done: 26.12.2026.)***


#### 27.12. — Training scripts for Agent A and Agent B
- [x] Create shared training config in `python/configs/hyperparams.yaml`:
  - DQN, `gamma=0.99`, replay buffer, target network, epsilon decay
  - total timesteps = 200,000 per seed (adjust after pilot)
- [x] Implement `python/training/train_agent_a.py`:
  - uses `KafanaEnv(feedback_mode="never")`
  - DQN from Stable-Baselines3
  - saves model to `models/agent_a_seed{n}.zip`
  - logs to `logs/agent_a_seed{n}/`
- [x] Implement `python/training/train_agent_b.py`:
  - uses `KafanaEnv(feedback_mode="always")`
  - same hyperparameters as Agent A
- [x] Smoke test 5k steps each, confirm no crash
  * Stable-Baselines3 saves each DQN model as a .zip containing:
    * `policy.pth` — the neural network weights (PyTorch state dict).
    * `policy.optimizer.pth` — optimizer state.
    * `data` — pickled metadata: observation space, action space, hyperparameters, class names.
    * `_stable_baselines3_version` — SB3 version string.

- [x] Commit: `"feat(training): DQN training scripts for Agent A and Agent B"` ***(done: 26.12.2026.)***

**NOTE**: I got this msg when running `python python/training/train_agent_b.py --seed 0 --timesteps 5000 --device cpu`:

      ImportError: DLL load failed while importing _C: An Application Control policy has blocked this file.

  **fix**: Turn off Smart App Control
1. Open **Windows Security** (search "Windows Security" in the Settings).
2. Go to **App & browser control**.
3. Under **Smart App Control**, click **Smart App Control settings**.
4. Set it to **Off**.

        ⚠️ Important: Once Smart App Control is turned off, Windows does not allow you to turn it back on without reinstalling Windows. Only do this if you are okay with that (most developers turn it off because it blocks many legitimate ML tools).

#### 28.12. — Pilot runs + debugging
- [x] Run 20k-step pilot for A and B
- [x] Inspect: reward curve, episode length, termination rate, drink success rate
- [x] Fix reward scaling / episode truncation / replay buffer issues if any
  * **Setup**:
    * Mode: headless mock environment (use_godot=False).
    * Budget: 20,000 timesteps per agent, seed 0.
    * Agents: Agent A (feedback_mode="never") vs Agent B (feedback_mode="always").
    * Adjustments tested: increased mock patience (initial 0.8–1.0, decay 0.01, wrong-step penalty 0.05) so episodes last long enough to learn multi-step recipes; learning_starts=200, exploration_fraction=0.15.
    * Fixed plotting issue: removed local python/utils/logging.py which was shadowing Python's standard logging module and breaking matplotlib/PIL.

  * **Environment sanity check (manual Cappuccino test)**:
    * Recipe: grind_beans -> tamp -> pull_shot -> steam_milk -> add_ingredient -> pour -> serve.
    * Steps 1–6 each returned reward +17.0 (+2 correct step, +15 praise).
    * Final serve returned +27.0 (+2 step, +5 correct drink, +15 praise, +5 loyalty bonus because attitude rose above 70) and drink_success=True.
    * Confirms reward math, termination, feedback, and attitude logic work as intended.

  * **Results (20k steps, seed 0):**
    ```bash
    File: logs/agent_a_seed0/monitor.csv
      episodes: 1117
      avg reward   (first 1000): -62.943
      avg reward   (last  1000): -62.198
      avg length   (first 1000): 17.86
      avg length   (last  1000): 18.00
      drink_success (first 1000): 2.10%
      drink_success (last  1000): 2.60%
      customer_angry (first 1000): 97.90%
      customer_angry (last  1000): 97.40%
    ```
    ```bash
    File: logs/agent_b_seed0/monitor.csv
      episodes: 1194
      avg reward   (first 1000): -275.059
      avg reward   (last  1000): -272.378
      avg length   (first 1000): 16.69
      avg length   (last  1000): 16.79
      drink_success (first 1000): 0.40%
      drink_success (last  1000): 0.10%
      customer_angry (first 1000): 99.60%
      customer_angry (last  1000): 99.90%
    ```
    | Metric | Agent A (first 1000) | Agent A (last 1000) | Agent B (first 1000) | Agent B (last 1000) |
    |---|---:|---:|---:|---:|
    | Episodes total | 1117 | 1117 | 1194 | 1194 |
    | Avg episode reward | -62.943 | -62.198 | -275.059 | -272.378 |
    | Avg episode length | 17.86 | 18.00 | 16.69 | 16.79 |
    | Drink success rate | 2.10% | 2.60% | 0.40% | 0.10% |
    | Customer angry rate | 97.90% | 97.40% | 99.60% | 99.90% |

  * **Plot:**
    - Saved to `figs/pilot_agent_a_vs_b_20k.png` via `utils/plot_pilot20k.py`.
    - Agent A (blue) sits around `-65` to `-55` with a gentle upward trend.
    - Agent B (orange) sits much lower around `-275` to `-260` with a very slight upward trend

    <img src="../figs/pilot_agent_a_vs_b_20k.png" alt="Plot pilot 20k" width="500">

  * **Interpretation / findings:**
    - Patience change worked: episodes now last ~17–18 steps instead of ~5, and drink success is no longer 0% for Agent A (reached 2.6%).
    - Agent A learns slowly and slightly at 20k steps: reward improved by +0.745, success +0.50 percentage points. This is expected because 20k steps is small for a 12-action, 4–7-step sequential task.
    - Agent B's reward is much more negative (-275 vs -62) and success is lower. Cause: manager feedback is currently applied on every single step instead of per order. A wrong step costs `-4 - 15 = -19`, and an episode with ~17 mostly wrong steps accumulates around `-275`. Attitude also crashes to 0 quickly because each wrong step gives `-10` attitude, triggering the low-attitude `wait` penalty (`-5`).
    - This does not match the intended RLHF design from the proposal/decisions, where the manager gives one praise/criticism per completed order, not per micro-step.

  * **Debugging action for next run:**
    - Move manager feedback in `KafanaEnv._mock_step()` to episode/order termination (per-order praise on happy customer, per-order criticism on angry customer, with `sparse_10` 10% sampling, and ignored good work `-1` attitude only when no feedback is given).
    - After this change, Agent B should no longer accumulate `-19` per wrong step during preparation, and both agents should be compared on the same per-order feedback basis before the 50k × 3 seeds pilot (29.12).

- [x] Commit: `"fix: 20k pilot runs for Agent A and Agent B stable"` ***(done: 26.12.2026.)***


#### 29.12. — 50k-step pilot comparison
- [ ] Run 50k steps for A and B with 3 seeds

  ```bash
  for %s in (0 1 2) do python python/training/train_agent_a.py --seed %s --timesteps 50000 --device cpu

  for %s in (0 1 2) do python python/training/train_agent_b.py --seed %s --timesteps 50000 --device cpu
  ```
  - Fixed `KafanaEnv._mock_step()` so manager feedback is now **per order** (only on episode termination) instead of per micro-step.
  - Deleted old `logs/agent_b_seed*` and `models/agent_b_seed*.zip`, then reran Agent B for 50k steps × seeds 0, 1, 2.
  - Kept Agent A logs/models from the earlier run (Agent A uses `feedback_mode="never"`, so the bug did not affect it).
  - Regenerated `figs/pilot_agent_a_vs_b_50k.png`.
  * **Results (first 1000 vs last 1000 episodes)**

  | Run | Episodes | Avg Reward (first → last) | Avg Length (first → last) | Drink Success (first → last) | Customer Angry (first → last) |
  |---|---:|---:|---:|---:|---:|
  | Agent A, seed 0 | 3493 | -59.285 → -18.438 | 17.33 → 10.98 | 8.10% → 66.80% | 91.90% → 33.20% |
  | Agent A, seed 1 | 3381 | -57.567 → -32.441 | 17.16 → 12.75 | 11.30% → 44.30% | 88.70% → 55.70% |
  | Agent A, seed 2 | 2844 | -62.502 → -57.497 | 17.48 → 17.52 | 4.20% → 10.30% | 95.80% → 89.70% |
  | Agent B, seed 0 | 3027 | -74.784 → -46.410 | 17.70 → 15.10 | 5.00% → 36.00% | 95.00% → 64.00% |
  | Agent B, seed 1 | 3813 | -67.096 → -21.569 | 17.03 → 11.55 | 13.80% → 57.50% | 86.20% → 42.50% |
  | Agent B, seed 2 | 2816 | -77.282 → -71.361 | 17.69 → 17.65 | 3.00% → 8.70% | 97.00% → 91.30% |

  * Averages across 3 seeds (computed from the table)

  | Metric | Agent A | Agent B |
  |--- |--- |--- |
  | First-1000 avg reward | -59.78 | -73.05 |
  | Last-1000 avg reward | -36.13 | -46.45 |
  | Reward improvement | +23.66 | +26.61 |
  | First-1000 drink success | 7.87% | 7.27% |
  | Last-1000 drink success | 40.47% | 34.07% |
  | Success improvement | +32.60 pp | +26.80 pp |
  | First-1000 angry rate | 92.13% | 92.73% |
  | Last-1000 angry rate | 59.53% | 65.93% |

  
  - **The per-order feedback fix worked.** Agent B moved from about `-270` (broken per-step feedback) to about `-46` at the end of 50k steps, the same order of magnitude as Agent A (`-36`). This confirms the earlier result was a bug, not a rejection of the RLHF hypothesis.
  - **Both agents learn clearly.** Agent A goes from about `-60` to `-36` reward and `7.9% → 40.5%` drink success. Agent B goes from about `-73` to `-46` reward and `7.3% → 34.1%` drink success. Customer angry rate drops for both.
  - **Agent B starts worse, as expected.** At 50k steps, Agent B's first-1000 average reward is lower (`-73` vs `-60`) because failed early orders receive `-15` criticism and `-10` attitude, while successes are rare at the start. This is the intended asymmetry of RLHF.
  - **Agent B improves slightly more in reward magnitude (+26.6 vs +23.7), but Agent A still finishes slightly ahead on average reward (-36 vs -46) and drink success (40.5% vs 34.1%).**
  - **Seed variance dominates at 50k steps.** Seeds 0 and 1 learn strongly (A: up to 66.8% and 44.3% success; B: up to 36.0% and 57.5% success), while seed 2 barely learns for both agents (around 9–10% success). The standard deviation bands on the plot are wide and overlap heavily.

- [x] Verify **Agent B learns faster** or reaches *higher reward* than Agent A (sanity hypothesis)
  ```bash
  python python/utils/plot_pilot50k.py

  python python/utils/inspect_monitor.py logs/agent_a_seed0/monitor.csv logs/agent_a_seed1/monitor.csv logs/agent_a_seed2/monitor.csv logs/agent_b_seed0/monitor.csv logs/agent_b_seed1/monitor.csv logs/agent_b_seed2/monitor.csv
  ```
  
  - The hypothesis "Agent B learns faster or reaches higher reward than Agent A" is **not clearly confirmed yet at 50k steps**, but it is **not contradicted either**:
    - B's improvement slope is comparable/slightly larger in reward.
    - B catches up from a much worse starting point.
    - Seed variance is too large to draw a conclusion with only 3 seeds and 50k steps.
  - The pilot is therefore **stable and ready for the full experiment**: 200k steps × 10 seeds on the L40S, same code for both agents, then compare convergence curves and final metrics properly.

- [x] Save pilot plot to `figs/pilot_agent_a_vs_b_50k.png`
  - **On the plot, Agent B catches up and briefly overtakes Agent A around 20k–40k steps**, then Agent A pulls ahead again in the last few thousand steps. With 3 seeds and 50k steps this is noise, not a reliable signal.
  <img src="../figs/pilot_agent_a_vs_b_50k.png" alt="Plot pilot 50k" width="500">
- [x] Commit: `"chore: 50k-step pilot comparison Agent A vs Agent B"` ***(done: 26.12.2026.)***

***Action items:***
- Proceed to 1.1. full runs on the L40S:
  - Agent A: 10 seeds × 200k steps.
  - Agent B: 10 seeds × 200k steps.
- For the ablation (2.1.2027):
  - `sparse_10`: 10 seeds × 200k steps.
  - `never` and `always` are already Agent A and Agent B.
- Keep all code frozen during full runs so A and B are compared on identical code and hyperparameters.
- Commit the fixed env and the regenerated pilot plot.

#### 30.12. — Evaluation script
- [x] Implement `python/training/evaluate.py`:
  - loads a trained model
  - runs 1,000 episodes without exploration
  - computes: avg episode reward, avg step reward, drink success rate, angry-customer rate
  - saves summary JSON to `logs/eval_{agent}_seed{n}.json`
- [x] Test with one pilot model
  ```bash
  python python/training/evaluate.py --model models/agent_a_seed0.zip --agent a --seed 0 --episodes 1000

  python python/training/evaluate.py --model models/agent_b_seed0.zip --agent b --seed 0 --episodes 1000
  ```
  * The script ran correctly and the metrics are mathematically and logically valid:
    * `drink_success_rate + customer_angry_rate = 1.0` for both, `terminated_rate = 1.0`, `truncated_rate = 0.0`, no NaNs.
    * **Agent A eval** is much **better** than training last-1000 (+2.15 reward, 86.8% success) because `deterministic=True` removes epsilon=0.05 exploration mistakes.
    * **Agent B eval** (-70.28 reward, 18.9% success) is **worse** than its training last-1000 (-46.41, 36.0%), which is **common** with `deterministic=True` on a short-horizon task when exploration noise occasionally rescues a sequence; also consistent with seed 0 variance in the 50k pilot.

- [x] Commit: `"feat(eval): evaluation script with 1000-episode metrics"` ***(done: 26.12.2026.)***

#### 31.12. — Resting :)


#### 1.1. — Launch full runs on L40S + Monitor + rest
- [x] `git push` latest code
- [x] On server: `git clone`, `python -m venv .venv`, `pip install -r requirements.txt`
- [x] Verify `torch.cuda.is_available()` and `nvidia-smi` shows L40S
- [x] Launch:
  - [x] Agent A: 10 seeds × 200k steps
    ```bash 
    for s in 0 1 2 3 4 5 6 7 8 9; do
      python python/training/train_agent_a.py --seed $s --timesteps 200000 --device cuda
    done
    ```
  - [x] Agent B: 10 seeds × 200k steps
    ```bash 
    for s in 0 1 2 3 4 5 6 7 8 9; do
      python python/training/train_agent_b.py --seed $s --timesteps 200000 --device cuda
    done
    ```
- [x] Commit locally: `"chore: full experiment 2 config for 10 seeds"`

- [x] Check training logs for crashes / NaN / slow convergence
- [x] Let runs finish in background

---

**NOTE:** *Results are explained in `docs/private/runs.md` using results of evaluation, plotting, and analysis with the 3 commands below*
  ```bash
  for s in 0 1 2 3 4 5 6 7 8 9; do
    python python/training/evaluate.py --model models/agent_a_seed$s.zip --agent a --seed $s --episodes 1000
    python python/training/evaluate.py --model Smodels/agent_b_seed$s.zip --agent b --seed $s --episodes 1000
  done

  python python/utils/plotting.py --seeds 0 1 2 3 4 5 6 7 8 9

  python python/utils/analysis.py --seeds 0 1 2 3 4 5 6 7 8 9
  ```
Output:
- `figs/convergence_agent_a.png`
- `figs/convergence_agent_b.png`
- `figs/convergence_agent_a_vs_b.png`
- `figs/analysis_summary.md` (and `.json`)

---

### Week 2: 2.1.2027 – 10.1.2027 — Ablation, analysis, writing

**Experiment 3 (Ablation):** Vary manager feedback frequency (100% vs. 90% vs. 75% vs 50% vs. 25% vs. 10% vs. 0%).

#### 2.1. — Feedback-frequency ablation
- [ ] `"never"` is already Agent A (0% feedback), `"always"` is Agent B (100%)
- [ ] Launch `"sparse_10"` runs: 10 seeds × 200k steps
- [ ] Add `sparse_25`, `sparse_50`, `sparse_75`, and `sparse_90`to the design (change in `python/envs/kafana_env.py`)
- [ ] Launch `"sparse_10"` runs: 10 seeds × 200k steps
- [ ] Launch `"sparse_25"` runs: 10 seeds × 200k steps
- [ ] Launch `"sparse_50"` runs: 10 seeds × 200k steps
- [ ] Launch `"sparse_75"` runs: 10 seeds × 200k steps
- [ ] Launch `"sparse_90"` runs: 10 seeds × 200k steps
- [ ] Commit: `"chore: feedback-frequency ablation runs launched"`

#### 3.1. — Collect results
- [ ] Pull all runs / logs / summary JSONs back to laptop
- [ ] Move small result JSONs to `figs/` (logs/ and models/ are gitignored)
- [ ] Commit: `"results: raw experiment summaries in figs/"`

#### 4.1. — Convergence plots
- [ ] Generate:
  - `figs/convergence_agent_a_vs_b.png` (mean ± std across 10 seeds)
  - `figs/ablation_feedback_freq.png` (100% vs 10% vs 0%)
  - `figs/drink_accuracy_bar.png`
  - `figs/angry_customer_rate_bar.png`
- [ ] Commit: `"results: convergence and ablation plots"`

#### 5.1. — Evaluation runs + metrics table
- [ ] Run `evaluate.py` for all 10 seeds × Agent A, Agent B, ablation variants
- [ ] 1,000 test episodes per seed
- [ ] Build results table (mean ± std):
  - convergence steps to threshold
  - final avg reward
  - drink accuracy %
  - angry-customer rate
- [ ] Save table to `figs/results_table.md` and JSON
- [ ] Commit: `"results: evaluation table 10 seeds × 1000 episodes"`

#### 6.1. — Write Results + Discussion + Conclusion
- [ ] Update `docs/private/report.md`:
  - Results: Agent A vs B, ablation, metrics table
  - Discussion: does feedback help? is sparse feedback enough? negativity bias effects
  - Conclusion: answer the one-sentence project question
- [ ] Commit: `"docs: results, discussion, conclusion"`

#### 7.1. — Write Introduction + Literature Review + Abstract
- [ ] Introduction: problem, motivation, RLHF framing
- [ ] Literature Review: expand bullet points into paragraphs using the recent papers
- [ ] Abstract: 150–250 words
- [ ] Commit: `"docs: introduction, literature review, abstract"`

#### 8.1. — Full report review
- [ ] Check all numbers match `figs/` JSONs
- [ ] Check all citations exist and are accurate
- [ ] Read report end-to-end for consistency
- [ ] Commit: `"docs: final report review"`

#### 9.1. — Freeze Kafich-RL
- [ ] Final commit: `"final: course experiment complete"`
- [ ] Tag: `git tag -a v1.0-course-submission -m "Final course prototype"`
- [ ] Push tag: `git push origin v1.0-course-submission`
- [ ] Verify `Kafich-game` has latest `real_game.md` (sync if needed)
- [ ] Do NOT touch `Kafich-RL` Godot files after this point

#### 10.1. — Buffer / submission
- [ ] Submit report + code
- [ ] Prepare backup demo recording if not already done

## Phase 3: The real game design integration (due cca mid Feb 2027)

### Presentation
- [ ] Make the presentation using provided template
- [ ] Record backup demo video by **[7 days before presentation day]**.
- [ ] Rehearse 10-min timing by **[presentation day TBD - cca Feb 2027]**.

