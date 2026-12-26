import os
import sys
import argparse
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from stable_baselines3 import DQN
from stable_baselines3.common.vec_env import DummyVecEnv, VecMonitor
from python.envs.kafana_env import KafanaEnv


def make_env(seed: int, feedback_mode: str):
    def _init():
        env = KafanaEnv(use_godot=False, feedback_mode=feedback_mode)
        env.reset(seed=seed)
        env.action_space.seed(seed)
        env.observation_space.seed(seed)
        return env
    return _init


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--timesteps", type=int, default=200000)
    parser.add_argument("--device", type=str, default="auto")
    args = parser.parse_args()

    os.makedirs("models", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    with open(os.path.join(ROOT, "python/configs/hyperparams.yaml"), "r") as f:
        params = yaml.safe_load(f)["dqn"]

    log_dir = f"logs/agent_a_seed{args.seed}" if "a" else f"logs/agent_b_seed{args.seed}"
    os.makedirs(log_dir, exist_ok=True)

    vec_env = DummyVecEnv([make_env(args.seed, "never")])  # or "always" for B
    vec_env = VecMonitor(
        vec_env,
        filename=os.path.join(log_dir, "monitor.csv"),
        info_keywords=("drink_success", "customer_angry"),
    )
    vec_env.seed(args.seed)

    model = DQN(
        "MlpPolicy",
        vec_env,
        seed=args.seed,
        device=args.device,
        tensorboard_log=log_dir,
        **params,
    )

    model.learn(total_timesteps=args.timesteps, progress_bar=False)
    out_path = f"models/agent_a_seed{args.seed}.zip"
    model.save(out_path)
    print(f"[TRAIN] Saved {out_path}")


if __name__ == "__main__":
    main()