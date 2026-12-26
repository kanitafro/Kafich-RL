import os
import sys
import json
import argparse
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from stable_baselines3 import DQN
from python.envs.kafana_env import KafanaEnv


FEEDBACK_MAP = {
    "a": "never",
    "b": "always",
    "sparse": "sparse_10",
    "never": "never",
    "always": "always",
    "sparse_10": "sparse_10",
}


def evaluate_model(
    model_path: str,
    agent_label: str,
    feedback_mode: str,
    seed: int = 0,
    episodes: int = 1000,
    use_godot: bool = False,
    out_dir: str = "logs",
):
    env = KafanaEnv(use_godot=use_godot, feedback_mode=feedback_mode)
    model = DQN.load(model_path, device="auto")

    ep_rewards = []
    ep_lengths = []
    ep_success = []
    ep_angry = []
    ep_terminated = []
    ep_truncated = []
    total_steps = 0

    for ep in range(episodes):
        obs, _ = env.reset(seed=seed + ep)
        ep_reward = 0.0
        ep_len = 0
        done = False
        last_info = {}

        while not done:
            action, _states = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(int(action))
            ep_reward += float(reward)
            ep_len += 1
            total_steps += 1
            last_info = info
            done = bool(terminated or truncated)
            was_term = bool(terminated)
            was_trunc = bool(truncated)

        ep_rewards.append(ep_reward)
        ep_lengths.append(ep_len)
        ep_success.append(bool(last_info.get("drink_success", False)))
        ep_angry.append(bool(last_info.get("customer_angry", False)))
        ep_terminated.append(was_term)
        ep_truncated.append(was_trunc)

    env.close()

    ep_rewards_arr = np.array(ep_rewards, dtype=np.float64)
    ep_lengths_arr = np.array(ep_lengths, dtype=np.float64)
    total_reward = float(ep_rewards_arr.sum())

    summary = {
        "agent": agent_label,
        "feedback_mode": feedback_mode,
        "model_path": model_path,
        "seed_base": seed,
        "episodes": episodes,
        "total_steps": int(total_steps),
        "avg_episode_reward": float(ep_rewards_arr.mean()),
        "std_episode_reward": float(ep_rewards_arr.std()),
        "avg_step_reward": float(total_reward / max(1, total_steps)),
        "avg_episode_length": float(ep_lengths_arr.mean()),
        "std_episode_length": float(ep_lengths_arr.std()),
        "drink_success_rate": float(np.mean(ep_success)),
        "customer_angry_rate": float(np.mean(ep_angry)),
        "terminated_rate": float(np.mean(ep_terminated)),
        "truncated_rate": float(np.mean(ep_truncated)),
    }

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"eval_{agent_label}_seed{seed}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"[EVAL] {out_path}")
    for k, v in summary.items():
        print(f"  {k}: {v}")

    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, required=True, help="Path to SB3 model .zip")
    parser.add_argument("--agent", type=str, default="a", help="a | b | sparse | never | always | sparse_10")
    parser.add_argument("--seed", type=int, default=0, help="Seed base (episode i uses seed+i)")
    parser.add_argument("--episodes", type=int, default=1000)
    parser.add_argument("--use-godot", action="store_true")
    args = parser.parse_args()

    feedback_mode = FEEDBACK_MAP.get(args.agent.lower(), args.agent)
    agent_label = f"agent_{args.agent.lower()}" if args.agent.lower() in ("a", "b", "sparse") else args.agent.lower()

    evaluate_model(
        model_path=args.model,
        agent_label=agent_label,
        feedback_mode=feedback_mode,
        seed=args.seed,
        episodes=args.episodes,
        use_godot=args.use_godot,
    )


if __name__ == "__main__":
    main()