import os
import csv
import json
import argparse
import numpy as np

try:
    from scipy import stats
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


def permutation_test(a, b, n_perm=10000, seed=42):
    """Two-sided permutation test on difference of means. Uses only numpy."""
    rng = np.random.default_rng(seed)
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    observed = abs(a.mean() - b.mean())
    combined = np.concatenate([a, b])
    n_a = len(a)
    count = 0
    for _ in range(n_perm):
        perm = rng.permutation(combined)
        if abs(perm[:n_a].mean() - perm[n_a:].mean()) >= observed:
            count += 1
    p = (count + 1) / (n_perm + 1)
    return {"observed_diff": float(a.mean() - b.mean()), "p_value": float(p), "n_permutations": n_perm}


def load_eval_summaries(pattern, seed_range):
    out = []
    for s in seed_range:
        path = pattern.format(seed=s)
        if os.path.exists(path):
            with open(path) as f:
                out.append(json.load(f))
    return out


def compute_final_stats(evals):
    if not evals:
        return {}
    keys = ["avg_episode_reward", "avg_step_reward", "avg_episode_length",
            "drink_success_rate", "customer_angry_rate"]
    out = {"n_seeds": len(evals)}
    for k in keys:
        vals = [e[k] for e in evals if k in e]
        if vals:
            arr = np.array(vals, dtype=float)
            out[k] = {
                "mean": float(arr.mean()),
                "std": float(arr.std()),
                "min": float(arr.min()),
                "max": float(arr.max()),
                "values": [float(v) for v in vals],
            }
    return out


def compute_convergence_speed(agent_prefix, seeds, threshold=0.5, log_dir="logs", bin_episodes=200):
    per_seed = []
    for s in seeds:
        path = os.path.join(log_dir, f"{agent_prefix}_seed{s}", "monitor.csv")
        if not os.path.exists(path):
            continue
        with open(path) as f:
            lines = [l for l in f if not l.startswith("#")]
        rows = list(csv.DictReader(lines))
        if not rows:
            continue

        success = np.array([
            1.0 if str(r.get("drink_success", "False")).lower() in ("true", "1") else 0.0
            for r in rows
        ])

        xs, ys = [], []
        for start in range(0, len(rows), bin_episodes):
            end = min(start + bin_episodes, len(rows))
            if end > start:
                xs.append(end)
                ys.append(success[start:end].mean())

        xs = np.array(xs)
        ys = np.array(ys)
        reached = np.where(ys >= threshold)[0]
        if len(reached) > 0:
            per_seed.append(int(xs[reached[0]]))
        else:
            per_seed.append(None)

    reached = [t for t in per_seed if t is not None]
    return {
        "threshold": threshold,
        "per_seed_episodes_to_threshold": per_seed,
        "n_reached": len(reached),
        "n_seeds": len(per_seed),
        "mean_episodes_to_threshold": float(np.mean(reached)) if reached else None,
        "std_episodes_to_threshold": float(np.std(reached)) if reached else None,
    }


def welch_t_test(a_vals, b_vals):
    if len(a_vals) < 2 or len(b_vals) < 2:
        return None
    if HAS_SCIPY:
        t, p = stats.ttest_ind(a_vals, b_vals, equal_var=False)
        return {"method": "welch_t_test", "t_statistic": float(t), "p_value": float(p)}
    res = permutation_test(a_vals, b_vals)
    res["method"] = "permutation_test"
    res["t_statistic"] = None
    return res


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, default=list(range(10)))
    parser.add_argument("--eval-a-pattern", default="figs/eval_agent_a_seed{seed}.json")
    parser.add_argument("--eval-b-pattern", default="figs/eval_agent_b_seed{seed}.json")
    parser.add_argument("--log-dir", default="logs")
    parser.add_argument("--out-dir", default="figs")
    parser.add_argument("--convergence-threshold", type=float, default=0.5)
    parser.add_argument("--bin-episodes", type=int, default=200)
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    evals_a = load_eval_summaries(args.eval_a_pattern, args.seeds)
    evals_b = load_eval_summaries(args.eval_b_pattern, args.seeds)
    print(f"Loaded {len(evals_a)} Agent A evals, {len(evals_b)} Agent B evals")

    stats_a = compute_final_stats(evals_a)
    stats_b = compute_final_stats(evals_b)

    conv_a = compute_convergence_speed(
        "agent_a", args.seeds, args.convergence_threshold, args.log_dir, args.bin_episodes
    )
    conv_b = compute_convergence_speed(
        "agent_b", args.seeds, args.convergence_threshold, args.log_dir, args.bin_episodes
    )

    tests = {}
    for metric in ["avg_episode_reward", "drink_success_rate", "customer_angry_rate", "avg_episode_length"]:
        if metric in stats_a and metric in stats_b:
            test = welch_t_test(stats_a[metric]["values"], stats_b[metric]["values"])
            if test:
                tests[metric] = test

    summary = {
        "seeds": args.seeds,
        "agent_a": stats_a,
        "agent_b": stats_b,
        "convergence_speed": {"agent_a": conv_a, "agent_b": conv_b},
        "statistical_tests": tests,
        "has_scipy": HAS_SCIPY,
    }

    json_path = os.path.join(args.out_dir, "analysis_summary.json")
    with open(json_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"Saved {json_path}")

    md = ["# Analysis Summary\n"]
    md.append(f"Seeds: {args.seeds}\n")
    md.append(f"Agent A evals loaded: {len(evals_a)}")
    md.append(f"Agent B evals loaded: {len(evals_b)}\n")

    md.append("## Final Evaluation Metrics (mean ± std across seeds)\n")
    md.append("| Metric | Agent A (no feedback) | Agent B (manager feedback) |")
    md.append("|---|---:|---:|")
    for metric in ["avg_episode_reward", "avg_step_reward", "avg_episode_length",
                   "drink_success_rate", "customer_angry_rate"]:
        if metric in stats_a and metric in stats_b:
            a = stats_a[metric]
            b = stats_b[metric]
            md.append(f"| {metric} | {a['mean']:.4f} ± {a['std']:.4f} | {b['mean']:.4f} ± {b['std']:.4f} |")
    md.append("")

    md.append("## Convergence Speed\n")
    md.append(f"Threshold: drink success rate ≥ {args.convergence_threshold * 100:.0f}%\n")
    md.append("| Agent | Seeds reached threshold | Mean episodes to threshold | Std |")
    md.append("|---|---:|---:|---:|")
    md.append(f"| Agent A | {conv_a['n_reached']}/{conv_a['n_seeds']} | "
              f"{conv_a['mean_episodes_to_threshold'] if conv_a['mean_episodes_to_threshold'] is not None else 'N/A'} | "
              f"{conv_a['std_episodes_to_threshold'] if conv_a['std_episodes_to_threshold'] is not None else 'N/A'} |")
    md.append(f"| Agent B | {conv_b['n_reached']}/{conv_b['n_seeds']} | "
              f"{conv_b['mean_episodes_to_threshold'] if conv_b['mean_episodes_to_threshold'] is not None else 'N/A'} | "
              f"{conv_b['std_episodes_to_threshold'] if conv_b['std_episodes_to_threshold'] is not None else 'N/A'} |")
    md.append("")

    if tests:
        md.append("## Statistical Tests (Agent A vs Agent B)\n")
        md.append("| Metric | Method | t-statistic | p-value | Significant (p<0.05)? |")
        md.append("|---|---|---:|---:|---|")
        for metric, t in tests.items():
            sig = "Yes" if t["p_value"] < 0.05 else "No"
            t_str = f"{t['t_statistic']:.4f}" if t.get("t_statistic") is not None else "N/A"
            md.append(f"| {metric} | {t['method']} | {t_str} | {t['p_value']:.4f} | {sig} |")
    else:
        md.append("## Statistical Tests\n")
        md.append("scipy not available or insufficient data — install scipy for t-tests.\n")

    md_path = os.path.join(args.out_dir, "analysis_summary.md")
    with open(md_path, "w") as f:
        f.write("\n".join(md))
    print(f"Saved {md_path}")


if __name__ == "__main__":
    main()