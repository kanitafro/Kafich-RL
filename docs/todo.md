# Project tasks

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
| 30.11. | cca 4 hrs | 7.12.  | -  |  14.12.   |  cca 0.5 hrs |   21.12.   |   | 
| 1.12. | cca 2 hrs | 8.12.  | -  |  15.12.   |  cca 0.5 hrs |   22.12.   |   | 
| 2.12. | cca 3.5 hrs | 9.12. | -  |  16.12.   | -  |   23.12.   |   | 
| 3.12. | - | 10.12. | -  |  17.12.   | -  |   24.12.   |   | 
| 4.12. | - | 11.12. | -  |  18.12.   | -  |   25.12.   |   | 
| 5.12. | - | 12.12. | cca 1 hr  |  19.12.   | -  |   26.12.   | cca 3 hrs  | 
| 6.12. | - | 13.12. | cca 4.5 hrs  |  20.12.   | -  |   27.12.   |   | 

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
  - real_game.md is the only shared file. Sync manually when meaningful changes occur.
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





## Phase 2: Finishing the Course Experiment (due 22.1.2027.)

- [ ] Report written

## Phase 3: The real game design integration (due cca mid Feb 2027)

### Presentation
- [ ] Make the presentation using provided template
- [ ] Record backup demo video by **[7 days before presentation day]**.
- [ ] Rehearse 10-min timing by **[presentation day TBD - cca Feb 2027]**.

