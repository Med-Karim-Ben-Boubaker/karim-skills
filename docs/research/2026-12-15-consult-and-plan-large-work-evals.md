# Evals: consult and plan-large-work vs grill and the old plan-large-work

One Opus run per configuration per case, iteration 2. Cases live in `skills/consult/evals/` and `skills/plan-large-work/evals/`.

## Summary

| Metric | With Skill | Old Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 97% ± 8% | 71% ± 31% | +0.26 |
| Time | 50.8s ± 26.5s | 47.5s ± 29.0s | +3.2s |
| Tokens | 65230 ± 4251 | 67056 ± 5732 | -1826 |
## Notes
- Iteration 2 reran plays-back-contract and charts-new-map with the new skill and added leaves-details-to-agent; the other with_skill runs and all old_skill runs of the first 5 cases are copied from iteration 1.
- By-definition assertions: 'no wayfinder/grilling vocabulary' (2) and the works-one-ticket fixture's Type: consultation favour the new skill regardless of behaviour.
- leaves-details-to-agent: both versions ask 3 outcome-level questions and decide the mechanics (4/5 each); the 'asks less detail' complaint is not separated by this case. Neither plays back a contract because real outcome gaps remained.
- Clear behavioural win: plays-back-contract, old grill 1/9 vs consult 9/9 (old opens another round instead of a contract).
- small-work-needs-no-map passes on both: a guard, not a discriminator. One run per configuration; grader saw config names.
