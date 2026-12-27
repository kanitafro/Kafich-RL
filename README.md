# Human-in-the-Loop RL in a Stochastic Cafe Simulator

**Developer:** Kanita Tafro  
**Course:** Reinforcement Learning  
**Project Type:** Academic prototype / RLHF experiment  
**Status:** 🚧 In development

**Kafich RL** is a Bosnian Cafe Simulator where the player acts as the manager of a small coffee shop, and the Reinforcement Learning (RL) agent is a newly hired barista. The agent has a hidden personality seed that evolves based on how the manager talks to them (nice, rude, encouraging, discouraging). 

The game serves as an **RLHF (Reinforcement Learning from Human Feedback)** experiment. It investigates how intermittent, sparse human feedback (praise/criticism) affects the convergence speed and final performance of an RL agent learning a multi-step sequential task in a stochastic environment.

***Current status (as of 27.12.2026.)**:* 
<p align="left">
  <img src="figs/week4_update.png" alt="Current status of the game" width="500">  
  <img src="figs/random_policy_rewards.png" alt="Random Policy rewards" width="350">
</p>

* **LEFT**: *Human player is white cylinder (movable), agent is blue cylinder behind the counter, customers (pink cylinders) spawn every 5s. Top-right buttons are for testing the order steps for 'Latte'. Customers leave after getting their order right. No RL yet, the buttons are pressed by the human player.*
* **RIGHT**: *Ran the random policy (baseline) for 60 minutes. Baseline establishes a clear negative performance floor for DQN Agents A and B to improve upon*

<img src="figs/convergence_agent_a_vs_b.png" alt="Current status of the game" width="500">

* **EXPERIMENT 2 RAN:** *Agent A (no manager feedback) vs Agent B (always get manager feedback) comparison with 10 seeds*


## Table of Contents


- [1. Repository Structure](#1-repository-structure)
- [2. Gameplay & Mechanics](#2-gameplay--mechanics)
  - [The Manager (Human Player)](#the-manager-human-player)
  - [The Agent (RL Barista)](#the-agent-rl-barista)
  - [The Customers (Scripted NPCs)](#the-customers-scripted-npcs)
- [3. RL Architecture](#3-rl-architecture)
  - [State Space (29 Dimensions)](#state-space-29-dimensions)
  - [Action Space (Shared Primitives)](#action-space-shared-primitives)
    - [The 10 Drink Action Primitives](#the-10-drink-action-primitives)
    - [Extra Chores (Integrated into Action Space)](#extra-chores-integrated-into-action-space)
    - [The 5 Drinks (Sequences)](#the-5-drinks-sequences)
  - [Reward Function](#reward-function)
  - [Algorithm & Implementation](#algorithm--implementation)
- [4. Technical Setup](#4-technical-setup)
- [5. Experimental Plan](#5-experimental-plan)

## 1. Repository Structure

```
  Kafich-RL/
  │
  ├── docs/
  │ ├── proposal.pdf
  │ └── todo.md
  │
  ├── figs/ # Small images only (<5 MB each)
  │ ├── .gitkeep
  │
  ├── godot/ # Godot 4.x project (the simulator)
  │ ├── .gitkeep
  │
  ├── python/ # Python side (RL + bridge)
  │ ├── envs/
  │ │ └── kafana_env.py # Gymnasium environment wrapper
  │ ├── bridge/
  │ │ ├── server.py # TCP server — Godot connects here
  │ │ └── protocol.py # Shared JSON schema (state/action)
  │ ├── agents/
  │ │ └── attitude.py # Attitude update logic (negativity bias)
  │ ├── training/
  │ │ ├── train_agent_a.py # No manager feedback
  │ │ ├── train_agent_b.py # With manager feedback (RLHF)
  │ │ ├── train_random.py # Sanity-check random policy
  │ │ └── evaluate.py # Runs 10 seeds × 1000 episodes
  │ ├── configs/
  │ │ ├── drinks.json # Drink recipes (shared action sequences)
  │ │ ├── customers.json # 50 NPC parameter ranges
  │ │ └── hyperparams.yaml # DQN hyperparameters per agent
  │ └── utils/
  │ ├── logging.py
  │ └── plotting.py # Convergence curves → figs/
  │
  ├── utils/ # Shared helper scripts (root-level)
  │ └── check_bridge.py # One-shot TCP smoke test
  │
  ├── .gitignore
  ├── README.md
  └── requirements.txt
```

## 2. Gameplay & Mechanics
### The Manager (Human Player)
- **Feedback System:** After an order, the manager can choose to Praise ("Good job"), Criticize ("Terrible job"), or Ignore. 
- **Management Tasks:** Unlock new drinks, decorate the interior (future work), hire/fire the agent, set shop hours, manage finances.
- **Garden (Future Work):** Plant/harvest herbs to unlock new recipes, water plants, collect rare seeds.

### The Agent (RL Barista)
- **Learning:** Learns 5 drink recipes using shared action primitives.
- **Personality:** 
  - *Nice treatment:* Sweet & loyal (anticipates needs, covers shifts).
  - *Rude treatment:* Resentful & mischievous (steals from register, burns milk, gossip).
  - *Mixed treatment:* Inconsistent / Prankster (hides the džezva, overly honest).
  - *Strict but fair:* Perfectionist.
- **Visual Feedback:** Avatar expressions and speech bubble colors change based on the agent's mood (e.g., Warm orange for sweet, Dark red for resentful, Purple for mischievous).

### The Customers (Scripted NPCs)
- **50 Customers** with fixed, stochastic parameters generated at spawn:
  - `moody_probability`: 0.15 to 0.90
  - `politeness`: rude / shy / normal / polite
  - `patience`: 60-180 seconds
- **Regulars System:** Customers become "regulars" after 5 good orders (tracked via a simple integer counter, not RL).

## 3. RL Architecture
### State Space (29 Dimensions)
1. Current drink ordered (One-hot, 5)
2. Current step (Normalized, 1)
3. Steps completed correctly (Binary, 10)
4. Customer politeness (One-hot, 4)
5. Customer is moody (Normalized, 1)
6. Customer patience (Normalized, 1)
7. Customer is regular (Binary, 1)
8. Agent attitude (Normalized, 1)
9. Last manager feedback (One-hot, 3)
10. Queue length (Normalized, 1)
11. Time of day (Normalized, 1)

### Action Space (Shared Primitives)
Instead of 40+ actions for 5 drinks, the agent learns ~10-12 shared action primitives. 

#### The 10 Drink Action Primitives:
1. `Grind Beans`
2. `Tamp`
3. `Pull Shot`
4. `Boil Water`
5. `Add Coffee`
6. `Steam Milk`
7. `Add Ingredient` (Syrup, Tea bag, or Foam)
8. `Pour`
9. `Serve`
10. `Wait` (Crucial for tea steeping or allowing the machine to finish)

**Extra Chores (integrated into action space)**
To make the environment richer, I added 2 extra actions to the action space:  

11. `Wash Dishes`  
12. `Take Out Trash`

#### The 5 Drinks (Sequences)
- **Bosanska Kafa (Bosnian Coffee):** `Boil Water` -> `Add Coffee` -> `Pour` -> `Serve` (4 steps)
- **Espresso:** `Grind Beans` -> `Tamp` -> `Pull Shot` -> `Pour` -> `Serve` (5 steps)
- **Tea (Any flavor):** `Boil Water` -> `Add Ingredient` -> `Wait` -> `Pour` -> `Serve` (5 steps)
- **Latte:** `Grind Beans` -> `Tamp` -> `Pull Shot` -> `Steam Milk` -> `Pour` -> `Serve` (6 steps)
- **Cappuccino:** `Grind Beans` -> `Tamp` -> `Pull Shot` -> `Steam Milk` -> `Add Ingredient (Foam)` -> `Pour` -> `Serve` (7 steps)

*(Note: If a customer orders coffee "with milk", the agent simply inserts `Steam Milk` before the `Pour` action).*


### Reward Function
- **Automatic (Environment):** +2 correct step, -4 wrong step, +5 correct drink, -15 wrong drink, -10 if customer leaves angry.
- **Manager Feedback (RLHF):** +15 Praise, -15 Criticism, 0 Ignore.
- **Attitude Modifier (Negativity Bias):** Praise +5, Criticism -10, Ignored good work -1. (Criticism hurts more than praise helps).
- **Personality Bonus/Penalty:** If attitude > 70, +5 bonus on completed drinks. If attitude < 30, -5 penalty on "Wait" action.

### Algorithm & Implementation
- **Algorithm:** Deep Q-Network (DQN) for the discrete action space.
- **Library:** Stable-Baselines3 (PyTorch).
- **Discount factor:** 0.99 (Standard for DQN).
- **Environment:** Custom Godot 3D simulator bridged to Python via TCP/JSON (fallback to file-based state.json/action.json). Wrapped as a Gymnasium environment.

## 4. Technical Setup
- **Engine:** Godot 4.x (Isometric 3D perspective).
- **Assets:** Placeholders for characters, open-source fonts, free pre-made chairs/tables.
- **Compute:** NVIDIA L40S GPU (48GB VRAM). Allows for 10 random seeds and vectorized environments (16 parallel instances).
- **Episode Termination:** 1 in-game day/shift.

## 5. Experimental Plan
1. **Sanity Check:** Run a random policy to ensure the bridge works.
2. **Main Comparison:** Agent A (No Manager Feedback) vs. Agent B (With Manager Feedback).
3. **Ablation:** Vary manager feedback frequency (100% vs. 90% vs. 75% vs 50% vs. 25% vs. 10% vs. 0%).

**Metrics:** Convergence speed, final average reward, drink accuracy, customer satisfaction.
