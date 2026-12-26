import os
import socket
import json
import numpy as np
import gymnasium as gym
from gymnasium import spaces

from python.bridge.protocol import (
    HOST, PORT, ACTIONS, NUM_ACTIONS, DRINKS,
    POLITENESS_TYPES, FEEDBACK_STATES, STATE_DIM
)


class KafanaEnv(gym.Env):
    """
    Gymnasium wrapper for the Kafana RL cafe simulator.

    State: 29-dimensional float32 vector.
    Action: Discrete(12) matching ACTIONS in protocol.py.

    use_godot=False -> fast internal mock transitions.
    use_godot=True  -> TCP JSON bridge to Godot.
    feedback_mode: "never" | "always" | "sparse_10"
    """

    metadata = {"render_modes": ["human"]}

    def __init__(self, use_godot: bool = False, feedback_mode: str = "never"):
        super().__init__()
        self.use_godot = use_godot
        if feedback_mode not in ("never", "always", "sparse_10"):
            raise ValueError("feedback_mode must be 'never', 'always', or 'sparse_10'")
        self.feedback_mode = feedback_mode

        self.observation_space = spaces.Box(
            low=0.0, high=1.0, shape=(STATE_DIM,), dtype=np.float32
        )
        self.action_space = spaces.Discrete(NUM_ACTIONS)

        # Bridge state
        self._conn = None
        self._server_sock = None
        self._buffer = ""

        # Episode state
        self.max_steps = 50
        self.current_step_count = 0
        self.done = False

        self.recipes = {
            "bosanska_kafa": ["boil_water", "add_coffee", "pour", "serve"],
            "espresso": ["grind_beans", "tamp", "pull_shot", "pour", "serve"],
            "tea": ["boil_water", "add_ingredient", "wait", "pour", "serve"],
            "latte": ["grind_beans", "tamp", "pull_shot", "steam_milk", "pour", "serve"],
            "cappuccino": ["grind_beans", "tamp", "pull_shot", "steam_milk",
                           "add_ingredient", "pour", "serve"],
        }

        # Mock state
        self._mock_drink = "bosanska_kafa"
        self._mock_recipe = self.recipes[self._mock_drink]
        self._mock_index = 0
        self._mock_patience = 1.0
        self._mock_politeness = "normal"
        self._mock_moody = 0.0
        self._mock_is_regular = 0.0
        self._mock_attitude = 50.0          # 0..100 internal
        self._mock_feedback = "none"        # "praise" | "criticism" | "none"
        self._mock_queue = 0.3
        self._mock_time = 0.1

    # ------------------------------------------------------------------
    # Bridge helpers
    # ------------------------------------------------------------------
    def _start_server_if_needed(self):
        if self._conn is not None or not self.use_godot:
            return
        self._server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._server_sock.bind((HOST, PORT))
        self._server_sock.listen(1)
        print(f"[KAFANA_ENV] Waiting for Godot on {HOST}:{PORT}...")
        self._conn, addr = self._server_sock.accept()
        print(f"[KAFANA_ENV] Godot connected from {addr}")

    def _send_json(self, payload: dict):
        if not self.use_godot or self._conn is None:
            return
        msg = json.dumps(payload) + "\n"
        self._conn.sendall(msg.encode("utf-8"))

    def _recv_json_line(self) -> dict:
        if not self.use_godot or self._conn is None:
            return {}
        while "\n" not in self._buffer:
            data = self._conn.recv(4096)
            if not data:
                raise ConnectionError("Godot closed the connection.")
            self._buffer += data.decode("utf-8")
        line, self._buffer = self._buffer.split("\n", 1)
        return json.loads(line)

    # ------------------------------------------------------------------
    # Observation builder (29 dims)
    # ------------------------------------------------------------------
    def build_observation(
        self,
        drink_id: str = "bosanska_kafa",
        current_step: int = 0,
        completed_steps=None,
        politeness: str = "normal",
        is_moody: float = 0.0,
        patience: float = 1.0,
        is_regular: float = 0.0,
        attitude: float = 0.5,           # normalized 0..1
        manager_feedback: str = "none",
        queue_len: float = 0.0,
        time_of_day: float = 0.0,
    ) -> np.ndarray:
        if completed_steps is None:
            completed_steps = [0] * 10

        obs = []

        # 1. Current drink: one-hot (5)
        drink_vec = [0.0] * len(DRINKS)
        if drink_id in DRINKS:
            drink_vec[DRINKS.index(drink_id)] = 1.0
        obs.extend(drink_vec)

        # 2. Current step normalized (1)
        obs.append(float(current_step) / 10.0)

        # 3. Completed steps correctly: 10 bits
        padded = list(completed_steps[:10]) + [0] * max(0, 10 - len(completed_steps))
        obs.extend([float(x) for x in padded[:10]])

        # 4. Politeness one-hot (4)
        pol_vec = [0.0] * len(POLITENESS_TYPES)
        if politeness in POLITENESS_TYPES:
            pol_vec[POLITENESS_TYPES.index(politeness)] = 1.0
        obs.extend(pol_vec)

        # 5-7. Moody, patience, regular (3)
        obs.append(float(np.clip(is_moody, 0.0, 1.0)))
        obs.append(float(np.clip(patience, 0.0, 1.0)))
        obs.append(float(np.clip(is_regular, 0.0, 1.0)))

        # 8. Attitude normalized (1)
        obs.append(float(np.clip(attitude, 0.0, 1.0)))

        # 9. Manager feedback one-hot (3)
        fb_vec = [0.0] * len(FEEDBACK_STATES)
        if manager_feedback in FEEDBACK_STATES:
            fb_vec[FEEDBACK_STATES.index(manager_feedback)] = 1.0
        obs.extend(fb_vec)

        # 10. Queue length normalized (1)
        obs.append(float(np.clip(queue_len, 0.0, 1.0)))

        # 11. Time of day normalized (1)
        obs.append(float(np.clip(time_of_day, 0.0, 1.0)))

        arr = np.array(obs, dtype=np.float32)
        assert arr.shape == (STATE_DIM,), f"Expected {STATE_DIM}, got {arr.shape}"
        return arr

    # ------------------------------------------------------------------
    # Gymnasium API
    # ------------------------------------------------------------------
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            self.action_space.seed(seed)
            self.observation_space.seed(seed)

        self.current_step_count = 0
        self.done = False

        if self.use_godot:
            self._start_server_if_needed()
            self._send_json({"type": "reset", "feedback_mode": self.feedback_mode})
            msg = self._recv_json_line()
            obs_list = msg.get("observation")
            if obs_list is not None:
                obs = np.array(obs_list, dtype=np.float32)
            else:
                obs = self._mock_observation()
            return obs, {}
        else:
            self._reset_mock_episode()
            return self._mock_observation(), {}

    def step(self, action: int):
        self.current_step_count += 1
        action = int(action)

        if self.use_godot and self._conn is not None:
            self._send_json({"type": "action", "action": action})
            msg = self._recv_json_line()
            obs = np.array(msg.get("observation", self._mock_observation()), dtype=np.float32)
            reward = float(msg.get("reward", 0.0))
            terminated = bool(msg.get("terminated", False))
            truncated = bool(msg.get("truncated", False))
            info = msg.get("info", {})
            return obs, reward, terminated, truncated, info
        else:
            return self._mock_step(action)

    def close(self):
        if self._conn is not None:
            try:
                self._conn.close()
            except Exception:
                pass
            self._conn = None
        if self._server_sock is not None:
            try:
                self._server_sock.close()
            except Exception:
                pass
            self._server_sock = None

    # ------------------------------------------------------------------
    # Mock mode
    # ------------------------------------------------------------------
    def _reset_mock_episode(self):
        self._mock_drink = str(self.np_random.choice(DRINKS))
        self._mock_recipe = self.recipes[self._mock_drink]
        self._mock_index = 0
        self._mock_patience = float(self.np_random.uniform(0.8, 1.0))
        self._mock_politeness = str(self.np_random.choice(POLITENESS_TYPES))
        self._mock_moody = float(self.np_random.choice([0.0, 1.0]))
        self._mock_is_regular = float(self.np_random.choice([0.0, 1.0]))
        self._mock_attitude = 50.0
        self._mock_feedback = "none"
        self._mock_queue = float(self.np_random.uniform(0.0, 0.8))
        self._mock_time = float(self.np_random.uniform(0.0, 1.0))

    def _mock_observation(self) -> np.ndarray:
        completed = [0] * 10
        for i in range(min(self._mock_index, 10)):
            completed[i] = 1
        return self.build_observation(
            drink_id=self._mock_drink,
            current_step=self._mock_index,
            completed_steps=completed,
            politeness=self._mock_politeness,
            is_moody=self._mock_moody,
            patience=self._mock_patience,
            is_regular=self._mock_is_regular,
            attitude=self._mock_attitude / 100.0,
            manager_feedback=self._mock_feedback,
            queue_len=self._mock_queue,
            time_of_day=self._mock_time,
        )

    def _mock_step(self, action: int):
        action_name = ACTIONS[action] if 0 <= action < NUM_ACTIONS else "wait"
        reward = 0.0
        terminated = False
        truncated = False
        customer_happy = False
        customer_angry = False

        # --- recipe step (automatic rewards only) ---
        if self._mock_index < len(self._mock_recipe):
            expected = self._mock_recipe[self._mock_index]
            if action_name == expected:
                self._mock_index += 1
                reward += 2.0
                if self._mock_index >= len(self._mock_recipe):
                    reward += 5.0          # correct drink
                    terminated = True
                    customer_happy = True
            else:
                reward -= 4.0
                self._mock_patience -= 0.05
        else:
            terminated = True
            customer_happy = True

        # --- low-attitude wait penalty ---
        if self._mock_attitude < 30.0 and action_name == "wait":
            reward -= 5.0

        # --- time / patience decay ---
        self._mock_patience = max(0.0, self._mock_patience - 0.01)
        self._mock_time = min(1.0, self._mock_time + 0.02)

        if self._mock_patience <= 0.0 and not terminated:
            reward -= 10.0
            terminated = True
            customer_angry = True

        # --- manager feedback is PER ORDER (only on termination) ---
        feedback_given = "none"
        if terminated:
            if self.feedback_mode == "never":
                if customer_happy:
                    self._mock_attitude -= 1.0  # ignored good work
            elif self.feedback_mode == "always":
                if customer_happy:
                    feedback_given = "praise"
                    reward += 15.0
                    self._mock_attitude += 5.0
                elif customer_angry:
                    feedback_given = "criticism"
                    reward -= 15.0
                    self._mock_attitude -= 10.0
            else:  # sparse_10
                if self.np_random.random() < 0.10:
                    if customer_happy:
                        feedback_given = "praise"
                        reward += 15.0
                        self._mock_attitude += 5.0
                    elif customer_angry:
                        feedback_given = "criticism"
                        reward -= 15.0
                        self._mock_attitude -= 10.0
                else:
                    if customer_happy:
                        self._mock_attitude -= 1.0

            # --- customer reaction attitude updates ---
            if customer_happy:
                self._mock_attitude += 2.0
            if customer_angry:
                self._mock_attitude -= 5.0

            self._mock_attitude = float(np.clip(self._mock_attitude, 0.0, 100.0))

            # --- loyalty bonus ---
            if self._mock_attitude > 70.0 and customer_happy:
                reward += 5.0

        self._mock_feedback = feedback_given
        self._mock_attitude = float(np.clip(self._mock_attitude, 0.0, 100.0))

        if self.current_step_count >= self.max_steps:
            truncated = True

        obs = self._mock_observation()
        info = {
            "action_name": action_name,
            "mock_index": self._mock_index,
            "drink": self._mock_drink,
            "feedback": self._mock_feedback,
            "attitude": self._mock_attitude,
            "drink_success": customer_happy,
            "customer_angry": customer_angry,
        }
        return obs, float(reward), bool(terminated), bool(truncated), info