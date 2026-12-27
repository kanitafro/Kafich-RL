import os
import csv
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


DEFAULT_SEEDS = list(range(10))
DEFAULT_BIN_STEPS = 5000
DEFAULT_BIN_EPISODES = 200


def load_monitor(path):
    """Load a monitor.csv. Returns dict of numpy arrays."""
    with open(path, "r") as f:
        lines = [l for l in f if not l.startswith("#")]
    reader = csv.DictReader(lines)
    rows = list(reader)

    rewards, lengths, cum_steps, success, angry = [], [], [], [], []
    total = 0
    for row in rows:
        r = float(row["r"])
        l = float(row["l"])
        rewards.append(r)
        lengths.append(l)
        total += l
        cum_steps.append(total)
        success.append(1.0 if str(row.get("drink_success", "False")).lower() in ("true", "1") else 0.0)
        angry.append(1.0 if str(row.get("customer_angry", "False")).lower() in ("true", "1") else 0.0)

    return {
        "cum_steps": np.array(cum_steps),
        "rewards": np.array(rewards),
        "lengths": np.array(lengths),
        "drink_success": np.array(success),
        "customer_angry": np.array(angry),
        "episodes": np.arange(1, len(rows) + 1),
    }


def bin_by_steps(cum_steps, values, bin_size, max_step):
    xs, ys = [], []
    for start in range(0, max_step, bin_size):
        mask = (cum_steps >= start) & (cum_steps < start + bin_size)
        if mask.sum() > 0:
            xs.append(start + bin_size / 2)
            ys.append(values[mask].mean())
    return np.array(xs), np.array(ys)


def bin_by_episodes(episodes, values, bin_size, max_ep):
    xs, ys = [], []
    for start in range(0, max_ep, bin_size):
        mask = (episodes > start) & (episodes <= start + bin_size)
        if mask.sum() > 0:
            xs.append(start + bin_size / 2)
            ys.append(values[mask].mean())
    return np.array(xs), np.array(ys)


def aggregate_curves(agent_prefix, seeds, log_dir="logs", bin_steps=DEFAULT_BIN_STEPS, bin_episodes=DEFAULT_BIN_EPISODES):
    data = []
    for s in seeds:
        path = os.path.join(log_dir, f"{agent_prefix}_seed{s}", "monitor.csv")
        if not os.path.exists(path):
            print(f"Missing: {path}")
            continue
        data.append((s, load_monitor(path)))

    if not data:
        print(f"[plot] No data found for {agent_prefix}")
        return None

    min_max_step = min(int(d["cum_steps"][-1]) for _, d in data)
    min_max_ep = min(int(d["episodes"][-1]) for _, d in data)

    all_rewards, all_success, all_angry, all_lengths = [], [], [], []
    common_x_reward = None
    common_x_success = None

    for s, d in data:
        x_r, y_r = bin_by_steps(d["cum_steps"], d["rewards"], bin_steps, min_max_step)
        x_s, y_s = bin_by_episodes(d["episodes"], d["drink_success"], bin_episodes, min_max_ep)
        x_a, y_a = bin_by_episodes(d["episodes"], d["customer_angry"], bin_episodes, min_max_ep)
        x_l, y_l = bin_by_steps(d["cum_steps"], d["lengths"], bin_steps, min_max_step)

        if common_x_reward is None:
            common_x_reward = x_r
            common_x_success = x_s

        all_rewards.append(np.interp(common_x_reward, x_r, y_r))
        all_success.append(np.interp(common_x_success, x_s, y_s))
        all_angry.append(np.interp(common_x_success, x_a, y_a))
        all_lengths.append(np.interp(common_x_reward, x_l, y_l))

    return {
        "x_reward": common_x_reward,
        "reward_mean": np.mean(all_rewards, axis=0),
        "reward_std": np.std(all_rewards, axis=0),
        "x_success": common_x_success,
        "success_mean": np.mean(all_success, axis=0),
        "success_std": np.std(all_success, axis=0),
        "angry_mean": np.mean(all_angry, axis=0),
        "angry_std": np.std(all_angry, axis=0),
        "length_mean": np.mean(all_lengths, axis=0),
        "length_std": np.std(all_lengths, axis=0),
        "n_seeds_loaded": len(data),
        "max_step_used": min_max_step,
        "max_ep_used": min_max_ep,
    }


def plot_single_agent(agg, title, out_path, color="tab:blue"):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    ax = axes[0, 0]
    ax.plot(agg["x_reward"], agg["reward_mean"], color=color, label="mean")
    ax.fill_between(agg["x_reward"],
                    agg["reward_mean"] - agg["reward_std"],
                    agg["reward_mean"] + agg["reward_std"],
                    alpha=0.2, color=color)
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Episode reward")
    ax.set_title("Episode reward")
    ax.grid(True, alpha=0.3)
    ax.legend()

    ax = axes[0, 1]
    ax.plot(agg["x_success"], agg["success_mean"] * 100, color=color)
    ax.fill_between(agg["x_success"],
                    (agg["success_mean"] - agg["success_std"]) * 100,
                    (agg["success_mean"] + agg["success_std"]) * 100,
                    alpha=0.2, color=color)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Drink success rate (%)")
    ax.set_title("Drink success rate")
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, 100)

    ax = axes[1, 0]
    ax.plot(agg["x_success"], agg["angry_mean"] * 100, color=color)
    ax.fill_between(agg["x_success"],
                    (agg["angry_mean"] - agg["angry_std"]) * 100,
                    (agg["angry_mean"] + agg["angry_std"]) * 100,
                    alpha=0.2, color=color)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Angry customer rate (%)")
    ax.set_title("Angry customer rate")
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, 100)

    ax = axes[1, 1]
    ax.plot(agg["x_reward"], agg["length_mean"], color=color)
    ax.fill_between(agg["x_reward"],
                    agg["length_mean"] - agg["length_std"],
                    agg["length_mean"] + agg["length_std"],
                    alpha=0.2, color=color)
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Steps per episode")
    ax.set_title("Episode length")
    ax.grid(True, alpha=0.3)

    fig.suptitle(f"{title}  (n_seeds={agg['n_seeds_loaded']})")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved {out_path}")


def plot_comparison(agg_a, agg_b, title, out_path):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    ax = axes[0, 0]
    for agg, label, color in [(agg_a, "Agent A (no feedback)", "tab:blue"),
                              (agg_b, "Agent B (manager feedback)", "tab:orange")]:
        ax.plot(agg["x_reward"], agg["reward_mean"], label=label, color=color)
        ax.fill_between(agg["x_reward"],
                        agg["reward_mean"] - agg["reward_std"],
                        agg["reward_mean"] + agg["reward_std"],
                        alpha=0.15, color=color)
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Episode reward")
    ax.set_title("Episode reward")
    ax.grid(True, alpha=0.3)
    ax.legend()

    ax = axes[0, 1]
    for agg, label, color in [(agg_a, "Agent A", "tab:blue"),
                              (agg_b, "Agent B", "tab:orange")]:
        ax.plot(agg["x_success"], agg["success_mean"] * 100, label=label, color=color)
        ax.fill_between(agg["x_success"],
                        (agg["success_mean"] - agg["success_std"]) * 100,
                        (agg["success_mean"] + agg["success_std"]) * 100,
                        alpha=0.15, color=color)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Drink success rate (%)")
    ax.set_title("Drink success rate")
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.set_ylim(0, 100)

    ax = axes[1, 0]
    for agg, label, color in [(agg_a, "Agent A", "tab:blue"),
                              (agg_b, "Agent B", "tab:orange")]:
        ax.plot(agg["x_success"], agg["angry_mean"] * 100, label=label, color=color)
        ax.fill_between(agg["x_success"],
                        (agg["angry_mean"] - agg["angry_std"]) * 100,
                        (agg["angry_mean"] + agg["angry_std"]) * 100,
                        alpha=0.15, color=color)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Angry customer rate (%)")
    ax.set_title("Angry customer rate")
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.set_ylim(0, 100)

    ax = axes[1, 1]
    for agg, label, color in [(agg_a, "Agent A", "tab:blue"),
                              (agg_b, "Agent B", "tab:orange")]:
        ax.plot(agg["x_reward"], agg["length_mean"], label=label, color=color)
        ax.fill_between(agg["x_reward"],
                        agg["length_mean"] - agg["length_std"],
                        agg["length_mean"] + agg["length_std"],
                        alpha=0.15, color=color)
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Steps per episode")
    ax.set_title("Episode length")
    ax.grid(True, alpha=0.3)
    ax.legend()

    fig.suptitle(f"{title}  (A n={agg_a['n_seeds_loaded']}, B n={agg_b['n_seeds_loaded']})")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved {out_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, default=DEFAULT_SEEDS)
    parser.add_argument("--log-dir", default="logs")
    parser.add_argument("--out-dir", default="figs")
    parser.add_argument("--bin-steps", type=int, default=DEFAULT_BIN_STEPS)
    parser.add_argument("--bin-episodes", type=int, default=DEFAULT_BIN_EPISODES)
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    print("Loading Agent A...")
    agg_a = aggregate_curves("agent_a", args.seeds, args.log_dir, args.bin_steps, args.bin_episodes)
    print("Loading Agent B...")
    agg_b = aggregate_curves("agent_b", args.seeds, args.log_dir, args.bin_steps, args.bin_episodes)

    if agg_a:
        plot_single_agent(
            agg_a,
            "Agent A (no manager feedback)",
            os.path.join(args.out_dir, "convergence_agent_a.png"),
            color="tab:blue",
        )
    if agg_b:
        plot_single_agent(
            agg_b,
            "Agent B (manager feedback / RLHF)",
            os.path.join(args.out_dir, "convergence_agent_b.png"),
            color="tab:orange",
        )
    if agg_a and agg_b:
        plot_comparison(
            agg_a, agg_b,
            "Agent A vs Agent B (full experiment)",
            os.path.join(args.out_dir, "convergence_agent_a_vs_b.png"),
        )


if __name__ == "__main__":
    main()