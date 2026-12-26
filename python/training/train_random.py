import os
import sys
import json
import time
import argparse
import numpy as np

# Allow running as: python python/training/train_random.py
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from python.envs.kafana_env import KafanaEnv


def run_random_policy(
    use_godot: bool = False,
    minutes: float = 60.0,
    max_episodes: int = 0,
    print_every_sec: float = 5.0,
    seed: int | None = None,
    timeseries_path: str = "logs/random_policy_timeseries.json",
    timeseries_jsonl_path: str = "logs/random_policy_timeseries.jsonl",
):
    env = KafanaEnv(use_godot=use_godot)
    if seed is not None:
        env.action_space.seed(seed)
        env.observation_space.seed(seed)

    duration_sec = minutes * 60.0
    start_time = time.time()
    last_print_time = start_time

    episodes_done = 0
    steps_done = 0
    terminated_count = 0
    truncated_count = 0
    total_reward = 0.0
    min_reward = float("inf")
    max_reward = float("-inf")

    reward_history = []
    max_history_points = 2000
    timeseries = []  # list of dict records, one per print tick

    current_ep_reward = 0.0
    current_ep_steps = 0
    obs = None
    info = {}

    os.makedirs("logs", exist_ok=True)
    # Start fresh files for this run
    with open(timeseries_jsonl_path, "w", encoding="utf-8") as f:
        f.write("")
    with open(timeseries_path, "w", encoding="utf-8") as f:
        json.dump([], f, indent=2)

    def write_timeseries_record(elapsed: float):
        """Append one record to JSONL and rewrite the full JSON array."""
        avg_step_reward = total_reward / max(1, steps_done)
        avg_ep_reward = (
            float(np.mean(reward_history)) if reward_history else 0.0
        )
        record = {
            "elapsed_sec": round(elapsed, 3),
            "episodes_done": episodes_done,
            "steps_done": steps_done,
            "terminated_count": terminated_count,
            "truncated_count": truncated_count,
            "total_reward": round(total_reward, 4),
            "avg_step_reward": round(avg_step_reward, 4),
            "avg_episode_reward": round(avg_ep_reward, 4),
            "min_episode_reward": (
                round(min_reward, 4) if episodes_done > 0 else None
            ),
            "max_episode_reward": (
                round(max_reward, 4) if episodes_done > 0 else None
            ),
        }

        # Append to JSONL (one line per record)
        with open(timeseries_jsonl_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

        # Rewrite the full JSON array
        timeseries.append(record)
        with open(timeseries_path, "w", encoding="utf-8") as f:
            json.dump(timeseries, f, indent=2)

        return record

    try:
        obs, info = env.reset(seed=seed)

        while True:
            elapsed = time.time() - start_time
            if elapsed >= duration_sec:
                break
            if max_episodes > 0 and episodes_done >= max_episodes:
                break

            action = env.action_space.sample()
            next_obs, reward, terminated, truncated, info = env.step(action)

            if not np.isfinite(obs).all():
                raise RuntimeError(f"Non-finite observation detected: {obs}")
            if not np.isfinite(reward):
                raise RuntimeError(f"Non-finite reward detected: {reward}")

            steps_done += 1
            current_ep_steps += 1
            current_ep_reward += float(reward)
            total_reward += float(reward)

            obs = next_obs

            if terminated or truncated:
                episodes_done += 1
                if terminated:
                    terminated_count += 1
                if truncated:
                    truncated_count += 1

                min_reward = min(min_reward, current_ep_reward)
                max_reward = max(max_reward, current_ep_reward)
                reward_history.append(current_ep_reward)

                if len(reward_history) > max_history_points:
                    reward_history = reward_history[::2]

                current_ep_reward = 0.0
                current_ep_steps = 0

                obs, info = env.reset()

            now = time.time()
            if now - last_print_time >= print_every_sec:
                elapsed_now = now - start_time
                record = write_timeseries_record(elapsed_now)
                print(
                    f"[RANDOM] t={elapsed_now:6.1f}s | "
                    f"episodes={record['episodes_done']} | "
                    f"steps={record['steps_done']} | "
                    f"avg_step_reward={record['avg_step_reward']:.3f} | "
                    f"avg_ep_reward={record['avg_episode_reward']:.3f} | "
                    f"last_obs_shape={obs.shape}"
                )
                last_print_time = now

    except KeyboardInterrupt:
        print("\n[RANDOM] Interrupted by user. Saving partial summary...")
    finally:
        env.close()

    elapsed_total = time.time() - start_time
    avg_ep_reward = float(np.mean(reward_history)) if reward_history else 0.0

    summary = {
        "use_godot": use_godot,
        "duration_sec_target": duration_sec,
        "duration_sec_actual": elapsed_total,
        "episodes_done": episodes_done,
        "steps_done": steps_done,
        "terminated_count": terminated_count,
        "truncated_count": truncated_count,
        "total_reward": total_reward,
        "avg_step_reward": total_reward / max(1, steps_done),
        "avg_episode_reward": avg_ep_reward,
        "min_episode_reward": min_reward if episodes_done > 0 else None,
        "max_episode_reward": max_reward if episodes_done > 0 else None,
        "final_info_keys": list(info.keys()) if isinstance(info, dict) else [],
    }

    summary_path = os.path.join("logs", "random_policy_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # Write one final timeseries record at the end (in case duration ended between ticks)
    write_timeseries_record(elapsed_total)

    print("\n[RANDOM] Done.")
    print(json.dumps(summary, indent=2))
    print(f"[RANDOM] Summary saved to {summary_path}")
    print(f"[RANDOM] Timeseries saved to {timeseries_path} and {timeseries_jsonl_path}")

    if reward_history:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt

            os.makedirs("figs", exist_ok=True)
            fig_path = os.path.join("figs", "random_policy_rewards.png")
            plt.figure(figsize=(8, 4))
            plt.plot(reward_history, linewidth=1.2)
            plt.xlabel("Episode (sampled / downsampled)")
            plt.ylabel("Episode reward")
            plt.title("Random Policy Episode Rewards (Sanity Check)")
            plt.tight_layout()
            plt.savefig(fig_path, dpi=150)
            plt.close()
            print(f"[RANDOM] Plot saved to {fig_path}")
        except Exception as e:
            print(f"[RANDOM] Could not create plot: {e}")

    return summary


def main():
    parser = argparse.ArgumentParser(description="Run random policy sanity check.")
    parser.add_argument(
        "--use-godot",
        action="store_true",
        help="Connect to live Godot bridge instead of fast mock mode.",
    )
    parser.add_argument(
        "--minutes",
        type=float,
        default=60.0,
        help="Duration in wall-clock minutes (default: 60).",
    )
    parser.add_argument(
        "--max-episodes",
        type=int,
        default=0,
        help="Stop after N episodes (0 = no cap, run for full duration).",
    )
    parser.add_argument(
        "--print-every-sec",
        type=float,
        default=5.0,
        help="Print + log progress every N seconds (default: 5).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducibility.",
    )
    args = parser.parse_args()

    run_random_policy(
        use_godot=args.use_godot,
        minutes=args.minutes,
        max_episodes=args.max_episodes,
        print_every_sec=args.print_every_sec,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()