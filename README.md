# Verify, Then Trust: AI + Rule-Checker Threat Modelling of Model-Weight Theft

Code and data for our Apart Research Threat Intelligence & Threat Modelling sprint project (December 2026).

An AI proposes attack routes against a small **fictional** AI data centre. A rule-checker tests every step against the site description. Broken routes go back to the AI once with the exact error. Valid routes are then sorted into RAND's attack-vector categories, so defenders can see which weak spots most routes depend on.

## Files

| File | What it is |
|---|---|
| `blueprint.yaml` | The fictional data centre: rooms, doors, people, keys, security rules and special times |
| `checker.py` | Checks every AI-written route against the blueprint (PASS or REJECT with the exact reason) |
| `rand_categorizer.py` | Reads the checker results and sorts valid routes into RAND's 9 categories (read-only) |
| `prompts.md` | The exact prompts for Setup A (plain) and Setup B (STPA-Sec) |
| `results/` | Checker results (`results_*.csv`), attack stories (`attacks_*.md`) and RAND summaries (`rand_*.csv`) |

## How to run

```
python checker.py blueprint.yaml paths_A_claude2.json
python rand_categorizer.py
```

## Safety note

The site is fictional and every step is deliberately high level, with no technical how-to. Please do not use this method to publish results about real facilities.
