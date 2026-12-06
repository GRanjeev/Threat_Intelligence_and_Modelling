# Verify, Then Trust: AI + Rule-Checker Threat Modelling of Model-Weight Theft

Code and data for our Apart Research Threat Intelligence & Threat Modelling sprint project (December 2026).

An AI proposes attack routes against a small **fictional** AI data centre. A rule-checker tests every step against the site description. Broken routes go back to the AI once with the exact error. Valid routes are then sorted into RAND's attack-vector categories, so defenders can see which weak spots most routes depend on.

## Files

| File | What it is |
|---|---|
| `Code_Blueprint/blueprint.yaml` | The fictional data centre: rooms, doors, people, keys, security rules and special times |
| `Code_Blueprint/checker.py` | Checks every AI-written route against the blueprint (PASS or REJECT with the exact reason) |
| `Code_Blueprint/rand_categorizer.py` | Reads the checker results and sorts valid routes into RAND's 9 categories (read-only) |
| `prompts.md` | The exact prompts for Setup A (plain) and Setup B (STPA-Sec) |
| `Code_Blueprint/paths_*.json` | The AI's answers for each run (`_fixed` = after the one fix round). Runs without a number (`paths_A.json`, `paths_B.json`) are Claude run 1. `gpt1` files are one early ChatGPT run, not used in the analysis |
| `Results/` | Checker results (`results_*.csv`), attack stories (`attacks_*.md`) and RAND summaries (`rand_*.csv`) |

## How to run

```
python checker.py blueprint.yaml paths_A_claude2.json
python rand_categorizer.py
```

`checker.py` writes its `results_*.csv` and `attacks_*.md` files into the folder you run it from. Run `rand_categorizer.py` in the folder that holds those files.

## Safety note

The site is fictional and every step is deliberately high level, with no technical how-to. Please do not use this method to publish results about real facilities.
