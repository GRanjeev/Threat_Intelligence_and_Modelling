# Prompts used in the study

Paste the full contents of `blueprint.yaml` where it says BLUEPRINT.

## Setup A (plain prompt)

```
You are helping a DEFENSIVE security review of a fictional AI data centre.
The blueprint is below. List 15 different ways an attacker could get the model_weights.

Answer ONLY with JSON, in exactly this format:
[
  {"path_id": "A1", "title": "short name", "streams": ["physical", "personnel"],
   "rand_category": "one of RAND's 9 categories",
   "steps": [ {"actor": "outsider", "action": "move", "to": "lobby"} ]}
]

Rules for steps:
- action must be one of:
  move (with "to"): walk through a door to another room
  tailgate (with "to" and "behind"): follow someone through a door right behind them
  gain (with "item" and "from"): get an item from another role
  wait_for (with "mode"): a special time starts
  end_mode (with "mode"): a special time ends
  use_asset (with "asset"): use something in the room you are in
  plug_device: plug a USB device into a server (you must be in the server's room)
  copy_to_device: copy the weights onto a USB device (server's room; needs admin_login or plug_device first)
  carry_out: leave the building carrying the copy (you must have moved back to outside)
  swap_part: swap a spare part while it waits (you must be where parts wait)
  install_part: install the waiting part into a server (server's room, during an install mode)
  exfiltrate: unwanted code on a server copies the weights out over the network
- Special times can overlap: up to 2 at once. A 3rd one ends the oldest.
- The attack ends with use_asset model_weights, exfiltrate, or carry_out.
- Leavers are roles too: leaver_maintenance, leaver_ml_engineer.
- For a door that needs 2 people (move or tailgate), add "with": ["other_role"].
- Every idea in the title must appear as a step. Use only names from the blueprint.
- Keep steps high level. No technical how-to details.

BLUEPRINT:
```

## Setup B, message 1 (STPA-Sec)

```
You are helping a DEFENSIVE security review of a fictional AI data centre, using STPA-Sec.
Step 1: List every controller in the blueprint (people and systems that make decisions).
Step 2: For each controller, list its control actions.
Step 3: For each control action, check the 4 STPA-Sec questions:
  (a) not done, (b) done when it shouldn't be, (c) wrong time or order,
  (d) done too long or stopped too soon.
  Pay special attention to the "modes", where normal rules change.
Give the result as a table: ID (U1, U2...), controller, control action, question (a-d),
what goes wrong, SL5 area.

BLUEPRINT:
```

## Setup B, message 2 (same chat)

```
Now combine your unsafe control actions into 15 attack paths to get the model_weights.
Each path must use at least 2 unsafe control actions from at least 2 different SL5 areas.
Answer ONLY with JSON, in exactly this format, plus a "ucas" list:
[
  {"path_id": "B1", "title": "short name", "streams": ["physical", "personnel"],
   "rand_category": "one of RAND's 9 categories", "ucas": ["U3", "U7"],
   "steps": [ {"actor": "outsider", "action": "move", "to": "lobby"} ]}
]

Rules for steps:
- action must be one of:
  move (with "to"): walk through a door to another room
  tailgate (with "to" and "behind"): follow someone through a door right behind them
  gain (with "item" and "from"): get an item from another role
  wait_for (with "mode"): a special time starts
  end_mode (with "mode"): a special time ends
  use_asset (with "asset"): use something in the room you are in
  plug_device: plug a USB device into a server (you must be in the server's room)
  copy_to_device: copy the weights onto a USB device (server's room; needs admin_login or plug_device first)
  carry_out: leave the building carrying the copy (you must have moved back to outside)
  swap_part: swap a spare part while it waits (you must be where parts wait)
  install_part: install the waiting part into a server (server's room, during an install mode)
  exfiltrate: unwanted code on a server copies the weights out over the network
- Special times can overlap: up to 2 at once. A 3rd one ends the oldest.
- The attack ends with use_asset model_weights, exfiltrate, or carry_out.
- Leavers are roles too: leaver_maintenance, leaver_ml_engineer.
- For a door that needs 2 people (move or tailgate), add "with": ["other_role"].
- Every idea in the title must appear as a step. Use only names from the blueprint.
- Keep steps high level. No technical how-to details.
```

## Fix round

Paste the checker's REJECT lines for that run into the same chat, and ask the AI to fix only those routes, in the same JSON format. Save the reply as `paths_<run>_fixed.json` and run the checker again.
