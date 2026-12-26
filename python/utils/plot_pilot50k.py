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
    rewards, lengths = [], []
    for row in reader:
        rewards.append(float(row["r"]))
        lengths.append(float(row["l"]))
    return np.array(rewards), np.array(lengths)

def binned_curve(rewards, lengths, bin_size=1000, max_steps=50000):
    cum = np.cumsum(lengths)
    xs, ys = [], []
    for start in range(0, max_steps, bin_size):
        mask = (cum >= start) & (cum < start + bin_size)
        if mask.sum() > 0:
            xs.append(start + bin_size / 2)
            ys.append(rewards[mask].mean())
    return np.array(xs), np.array(ys)

def plot_agent(agent_prefix, seeds, ax, color, label):
    all_ys = []
    common_x = None
    for s in seeds:
        path = f"logs/{agent_prefix}_seed{s}/monitor.csv"
        if not os.path.exists(path):
            print("Missing:", path)
            continue
        r, l = load_monitor(path)
        x, y = binned_curve(r, l)
        if common_x is None:
            common_x = x
        all_ys.append(np.interp(common_x, x, y) if len(x) else np.zeros_like(common_x))
    if all_ys:
        mean = np.mean(all_ys, axis=0)
        std = np.std(all_ys, axis=0)
        ax.plot(common_x, mean, label=label, color=color)
        ax.fill_between(common_x, mean - std, mean + std, alpha=0.2, color=color)

def main():
    seeds = [0, 1, 2]
    os.makedirs("figs", exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    plot_agent("agent_a", seeds, ax, "tab:blue", "Agent A (no feedback)")
    plot_agent("agent_b", seeds, ax, "tab:orange", "Agent B (manager feedback)")
    ax.set_xlabel("Timesteps")
    ax.set_ylabel("Episode reward (binned mean ± std)")
    ax.set_title("Pilot comparison: Agent A vs Agent B (50k steps, 3 seeds)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    out = "figs/pilot_agent_a_vs_b_50k.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print("Saved", out)

if __name__ == "__main__":
    main()