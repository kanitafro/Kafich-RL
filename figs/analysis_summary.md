# Analysis Summary

Seeds: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

Agent A evals loaded: 10
Agent B evals loaded: 10

## Final Evaluation Metrics (mean ± std across seeds)

| Metric | Agent A (no feedback) | Agent B (manager feedback) |
|---|---:|---:|
| avg_episode_reward | 15.3540 ± 1.5953 | 30.1372 ± 1.9814 |
| avg_step_reward | 2.7828 ± 0.4074 | 5.4124 ± 0.6753 |
| avg_episode_length | 5.5757 ± 0.3984 | 5.6299 ± 0.4951 |
| drink_success_rate | 1.0000 ± 0.0000 | 1.0000 ± 0.0000 |
| customer_angry_rate | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 |

## Convergence Speed

Threshold: drink success rate ≥ 50%

| Agent | Seeds reached threshold | Mean episodes to threshold | Std |
|---|---:|---:|---:|
| Agent A | 10/10 | 3220.0 | 1429.5453822806746 |
| Agent B | 10/10 | 3280.0 | 1233.531515608742 |

## Statistical Tests (Agent A vs Agent B)

| Metric | Method | t-statistic | p-value | Significant (p<0.05)? |
|---|---|---:|---:|---|
| avg_episode_reward | welch_t_test | -17.4344 | 0.0000 | Yes |
| drink_success_rate | welch_t_test | nan | nan | No |
| customer_angry_rate | welch_t_test | nan | nan | No |
| avg_episode_length | welch_t_test | -0.2558 | 0.8011 | No |