# Project tasks

### Always sync in both repos
- [ ] docs/real_game.md
- [ ] The repo structure in README.md after each commit

### Backlog
- [ ] Consider comparing DQN with Q-learning or SARSA (for course experiment)
- [ ] Add extra agent actions (taking out trash, washing dishes, closing out the cafe, wiping tables) 

## Phase 1: Initializing the project (due 20.12.2026.)

**Week 1**: 30.11.-6.12.  
**Week 2**: 7.12.-13.12.  
**Week 3**: 14.12.-20.12. 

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
| Day   | Duration worked |  Day  | Duration worked |  Day  | Duration worked |
| ----- | ------ | ----- | ------ | ----- | ------ |
| 30.11. | cca 4 hrs | 7.12.  | -  |  14.12.   |   | 
| 1.12. | cca 2 hrs | 8.12.  | -  |  15.12.   |   | 
| 2.12. | cca 3.5 hrs | 9.12. | -  |  16.12.   |   | 
| 3.12. | - | 10.12. | -  |  17.12.   |   | 
| 4.12. | - | 11.12. | -  |  18.12.   |   | 
| 5.12. | - | 12.12. | cca 1 hr  |  19.12.   |   | 
| 6.12. | - | 13.12. | cca 4.5 hrs  |  20.12.   |   | 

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
  - Note: Customer queue uses 4 slots in front of the counter (`counter_front` Vector3 in `spawner.gd`).
- [x] `OrderBubble.tscn` shows the ordered drink
  - Implemented as a `Label3D` child inside `Customer.tscn` rather than a separate `OrderBubble.tscn`. Billboard = Enabled.
- [x] `FeedbackPanel.tscn` with 3 buttons: Praise / Criticize / Ignore
  - Note: Embedded inside `Cafe.tscn` under `CanvasLayer/FeedbackUI` rather than a separate `FeedbackPanel.tscn`. Connected in `feedback_ui.gd`; currently prints reward signals to console (will wire to GameManager/bridge in RL step).
- [x] Manual drink-making buttons (no RL — you click the 4 steps yourself)
  - Note: `DrinkUI` PanelContainer under CanvasLayer; manual recipe is Boil Water → Add Coffee → Pour → Serve via `GameManager.attempt_action()` and `serve_drink()`.
- [x] Serve button → customer leaves happy/sad
  - `CustomerSpawner` listens to `GameManager.drink_served`, pops the oldest waiting customer, calls `react_to_service(success)`, which walks them to exit and `queue_free()`s after 3.5s.
- [x] Commit: `"feat(godot): playable cafe loop without RL (safety net)"`

### Step 4 — Gymnasium Wrapper (Week 3)

- [x] Write `python/envs/kafana_env.py` with reset(), step(), observation_space, action_space
- [x] Define state as the 29-dimensional vector from the README
- [ ] Define action as the 12 discrete primitives
- [ ] Wire the bridge so the env sends state → receives action
- [ ] Test with `gymnasium.utils.env_checker.check_env()`
- [ ] Commit: `"feat(python): Gymnasium wrapper passing env_checker"`

### Step 5 — Sanity Check (Week 3, End)
- [ ] Run a random policy for 1 hour

    ```bash
    python python/training/train_random.py
    ```

- [ ] Confirm: the bridge does not crash, episodes terminate cleanly, rewards accumulate
- [ ] Commit: `"chore: random-policy sanity check passing"`

### Report
- [ ] Write introduction and literature review

## Phase 2: Finishing the Course Experiment (due 22.1.2027.)

- [ ] Report written

## Phase 3: The real game design integration (due cca mid Feb 2027)

### Presentation
- [ ] Make the presentation using provided template
- [ ] Record backup demo video by **[7 days before presentation day]**.
- [ ] Rehearse 10-min timing by **[presentation day TBD - cca Feb 2027]**.

