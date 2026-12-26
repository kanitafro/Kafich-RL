"""Shared constants and JSON schemas for the Godot <-> Python TCP bridge."""

HOST = "127.0.0.1"
PORT = 5005

# 12 discrete actions (indices 0..11)
ACTIONS = [
    "grind_beans",    # 0
    "tamp",           # 1
    "pull_shot",      # 2
    "boil_water",     # 3
    "add_coffee",     # 4
    "steam_milk",     # 5
    "add_ingredient", # 6
    "pour",           # 7
    "serve",          # 8
    "wait",           # 9
    "wash_dishes",    # 10
    "take_out_trash", # 11
]

NUM_ACTIONS = len(ACTIONS)  # 12

# 5 drinks for the 5-dim one-hot
DRINKS = [
    "bosanska_kafa",
    "espresso",
    "tea",
    "latte",
    "cappuccino",
]

# 4 politeness types for the 4-dim one-hot
POLITENESS_TYPES = ["rude", "shy", "normal", "polite"]

# 3 manager feedback states for the 3-dim one-hot
FEEDBACK_STATES = ["praise", "criticism", "none"]

STATE_DIM = 29