import os
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_monitor(path):
    with open(path, "r") as f:
        lines = [l for l in f if not l.startswith("#")]
    reader = csv.DictReader(lines)
    rewards, lengths, cum_steps = [], [], []
    total = 0
    for row in reader:
        r = float(row["r"])
        l = float(row["l"])
        rewards.append(r)
        lengths.append(l)
        total += l
        cum_steps.append(total)
    return np.array(cum_steps), np.array(rewards), np.array(lengths)


def binned_curve(cum_steps, values, bin_size=500):
    xs, ys = [], []
    max_step = cum_steps[-1] if len(cum_steps) else 0
    for start in range(0, int(max_step), bin_size):
        mask = (cum_steps >= start) & (cum_steps < start + bin_size)
        if mask.sum() > 0:
            xs.append(start + bin_size / 2)
            ys.append(values[mask].mean())
    return np.array(xs), np.array(ys)


def plot_agent(prefix, seeds, ax, color, label):
    all_ys, common_x = [], None
    for s in seeds:
        path = f"logs/{prefix}_seed{s}/monitor.csv"
        if not os.path.exists(path):
            print("Missing:", path)
            continue
        cum, r, _ = load_monitor(path)
        x, y = binned_curve(cum, r, bin_size=500)
        if common_x is None:
            common_x = x
        all_ys.append(np.interp(common_x, x, y))
    if all_ys:
        mean = np.mean(all_ys, axis=0)
        std = np.std(all_ys, axis=0)
        ax.plot(common_x, mean, label=label, color=color)
        ax.fill_between(common_x, mean - std, mean + std, alpha=0.2, color=color)


def main():
    seeds = [0]  # change to [0, 1, 2] for 29.12 pilot
    os.makedirs("figs", exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    plot_agent("agent_a", seeds, ax, "tab:blue", "Agent A (no feedback)")
    plot_agent("agent_b", seeds, ax, "tab:orange", "Agent B (manager feedback)")
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Episode reward (binned mean ± std)")
    ax.set_title("Pilot comparison: Agent A vs Agent B (20k steps, seed 0)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    out = "figs/pilot_agent_a_vs_b_20k.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print("Saved", out)


if __name__ == "__main__":
    main()