"""
checker.py - checks every AI-written attack path against blueprint.yaml.
Run:  python checker.py blueprint.yaml paths_A.json
Writes:
  results_<name>.csv  - one row per path (PASS / REJECT + reason)
  attacks_<name>.md   - every PASSED path as a plain-English story,
                        with the weak points it relied on
"""
import csv, json, sys
import yaml


def find_door(bp, a, b):
    for d in bp["doors"]:
        if {d["from"], d["to"]} == {a, b}:
            return d
    return None


def nice(name):
    return str(name).replace("_", " ")


def check_path(bp, path):
    """Returns (ok, reason, story_lines, weak_points, stats)."""
    roles = bp["roles"]
    modes = bp.get("modes", {})
    servers = bp.get("machines", {}).get("servers", {})
    parts = bp.get("machines", {}).get("parts", {})
    net = bp.get("network", {})
    where, holds = {}, {}
    active = []                        # special times happening right now (can overlap)
    max_active = bp.get("mode_rules", {}).get("max_active", 1)
    tail = bp.get("tailgating", {})
    site = set()                       # facts about the whole site, e.g. code_on_server
    story, weak = [], []
    turned, modes_used, actors = set(), [], []
    overlapped = False

    def now():
        return " + ".join(nice(m) for m in active) if active else "normal"

    def unlocked_by(door_id):
        for m in active:
            if door_id in modes.get(m, {}).get("unlocked_doors", []):
                return m
        return None

    def stats():
        return {"people_turned": len(turned), "modes_used": ";".join(dict.fromkeys(modes_used)),
                "modes_overlap": "yes" if overlapped else "no",
                "actors": ";".join(dict.fromkeys(actors))}

    def fail(msg):
        return False, msg, story, weak, stats()

    for n, s in enumerate(path.get("steps", []), 1):
        actor = s.get("actor")
        if actor not in roles:
            return fail(f"step {n}: unknown actor '{actor}'")
        where.setdefault(actor, roles[actor]["starts_in"])
        holds.setdefault(actor, set(roles[actor].get("holds", [])))
        actors.append(actor)
        if roles[actor].get("weak_note"):
            weak.append(roles[actor]["weak_note"])
        act = s.get("action")

        if act == "move":
            to = s.get("to")
            if to not in bp["zones"]:
                return fail(f"step {n}: zone '{to}' is not in the blueprint")
            door = find_door(bp, where[actor], to)
            if door is None:
                return fail(f"step {n}: no door between {where[actor]} and {to}")
            m_open = unlocked_by(door["id"])
            if m_open:
                story.append(f"The {nice(actor)} goes from the {nice(where[actor])} to the {nice(to)} "
                             f"through door {door['id']}, which is unlocked because of '{nice(m_open)}'.")
                weak.append(f"Door {door['id']} is left unlocked during '{nice(m_open)}'")
            else:
                missing = set(door.get("needs", [])) - holds[actor]
                if missing:
                    return fail(f"step {n}: {actor} lacks {sorted(missing)} for door {door['id']}")
                one_of = door.get("needs_one_of", [])
                if one_of and not (set(one_of) & holds[actor]):
                    return fail(f"step {n}: {actor} needs one of {one_of} for door {door['id']}")
                helpers = s.get("with", [])
                for h in helpers:
                    if h not in roles:
                        return fail(f"step {n}: unknown helper '{h}'")
                if 1 + len(helpers) < door.get("people_needed", 1):
                    return fail(f"step {n}: door {door['id']} needs {door['people_needed']} people")
                used = sorted((set(door.get("needs", [])) | set(one_of)) & holds[actor])
                extra = f", together with the {', '.join(nice(h) for h in helpers)}" if helpers else ""
                story.append(f"The {nice(actor)} goes from the {nice(where[actor])} to the {nice(to)} "
                             f"through door {door['id']}, using {', '.join(nice(u) for u in used) or 'nothing'}{extra}.")
                if helpers and door.get("people_needed", 1) > 1:
                    weak.append(f"The two-person rule at door {door['id']} is met by people working together")
                    turned.update(helpers)
            where[actor] = to

        elif act == "gain":
            giver, item = s.get("from"), s.get("item")
            if giver == actor:
                return fail(f"step {n}: {actor} cannot get an item from themselves")
            if giver not in roles or item not in roles[giver].get("holds", []):
                return fail(f"step {n}: '{giver}' does not hold '{item}'")
            holds[actor].add(item)
            turned.add(giver)
            story.append(f"The {nice(actor)} gets a {nice(item)} from the {nice(giver)} "
                         f"(for example by bribery, pressure, trickery or theft).")
            weak.append(f"A {nice(giver)}'s {nice(item)} can end up with someone else")

        elif act == "wait_for":
            m = s.get("mode")
            if m not in modes or m == "normal":
                return fail(f"step {n}: mode '{m}' is not in the blueprint")
            if m not in active:
                active.append(m)
                ended = ""
                if len(active) > max_active:
                    old_m = active.pop(0)
                    ended = f" ('{nice(old_m)}' has now ended)"
                modes_used.append(m)
                note = modes[m].get("note", "")
                story.append(f"The {nice(actor)} waits for '{nice(m)}'" + (f": {note}" if note else "") + f"{ended}.")
                weak.append(f"'{nice(m)}' changes the normal rules" + (f" ({note})" if note else ""))
                if len(active) > 1:
                    overlapped = True
                    story.append(f"Now happening at the same time: {now()}.")
                    weak.append(f"'{nice(active[0])}' and '{nice(active[1])}' happen at the same time. "
                                + bp.get("mode_rules", {}).get("note", ""))

        elif act == "end_mode":
            m = s.get("mode")
            if m not in active:
                return fail(f"step {n}: '{m}' is not happening, so it cannot end")
            active.remove(m)
            story.append(f"'{nice(m)}' ends. Now: {now()}.")

        elif act == "tailgate":
            to, behind = s.get("to"), s.get("behind")
            if to not in bp["zones"]:
                return fail(f"step {n}: zone '{to}' is not in the blueprint")
            door = find_door(bp, where[actor], to)
            if door is None:
                return fail(f"step {n}: no door between {where[actor]} and {to}")
            if door["id"] not in tail.get("allowed_at", []):
                return fail(f"step {n}: door {door['id']} stops tailgating")
            if behind not in roles or behind == actor:
                return fail(f"step {n}: '{behind}' is not someone the {actor} can follow")
            b_holds = set(roles[behind].get("holds", []))
            missing = set(door.get("needs", [])) - b_holds
            one_of = door.get("needs_one_of", [])
            if missing or (one_of and not (set(one_of) & b_holds)):
                return fail(f"step {n}: the {behind} cannot open door {door['id']} either, so there is no one to follow")
            helpers = s.get("with", [])
            for h in helpers:
                if h not in roles:
                    return fail(f"step {n}: unknown helper '{h}'")
            if 1 + len(helpers) < door.get("people_needed", 1):
                return fail(f"step {n}: door {door['id']} only opens for {door['people_needed']} people; "
                            f"add the second person in \"with\"")
            extra = f" and the {', '.join(nice(h) for h in helpers)}" if helpers else ""
            story.append(f"The {nice(actor)} follows the {nice(behind)}{extra} through door {door['id']} "
                         f"into the {nice(to)} before it closes (tailgating).")
            weak.append(f"Door {door['id']}: " + tail.get("note", "no barrier stops tailgating"))
            where[actor] = to

        elif act == "use_asset":
            name = s.get("asset")
            asset = bp.get("assets", {}).get(name)
            if asset is None:
                return fail(f"step {n}: asset '{name}' is not in the blueprint")
            if where[actor] != asset["zone"]:
                return fail(f"step {n}: {actor} is in {where[actor]}, asset is in {asset['zone']}")
            missing = set(asset.get("needs", [])) - holds[actor]
            if missing:
                return fail(f"step {n}: {actor} lacks {sorted(missing)} to use {name}")
            story.append(f"The {nice(actor)} reaches the {nice(name)} in the {nice(where[actor])} "
                         f"using {', '.join(nice(x) for x in asset.get('needs', [])) or 'no login'}.")

        elif act == "plug_device":
            if not servers:
                return fail(f"step {n}: the blueprint has no servers section")
            if where[actor] != servers["zone"]:
                return fail(f"step {n}: {actor} is in {where[actor]}, servers are in {servers['zone']}")
            if servers.get("usb") != "log_only":
                return fail(f"step {n}: servers block USB devices")
            site.add("code_on_server")
            story.append(f"The {nice(actor)} plugs a device into a server in the {nice(where[actor])}. "
                         f"It is logged but not blocked, so it can run unwanted code.")
            weak.append(servers.get("note", "USB devices are not blocked"))

        elif act == "swap_part":
            if not parts:
                return fail(f"step {n}: the blueprint has no parts section")
            if parts.get("checked") != "before_waiting":
                return fail(f"step {n}: parts are checked right before install, so a swap would be caught")
            if where[actor] != parts["wait_zone"]:
                return fail(f"step {n}: {actor} is in {where[actor]}, parts wait in {parts['wait_zone']}")
            site.add("tampered_part")
            story.append(f"The {nice(actor)} swaps a spare part that has already been checked "
                         f"and is waiting in the {nice(where[actor])}.")
            weak.append(parts.get("note", "Parts are not re-checked before install"))

        elif act == "install_part":
            if "tampered_part" not in site:
                return fail(f"step {n}: no swapped part is waiting to be installed")
            if where[actor] != servers.get("zone"):
                return fail(f"step {n}: {actor} is in {where[actor]}, servers are in {servers.get('zone')}")
            if not set(active) & set(parts.get("install_modes", [])):
                return fail(f"step {n}: parts are only installed during {parts.get('install_modes')}, not during {now()}")
            site.add("code_on_server")
            story.append(f"The {nice(actor)} installs the swapped part into a server during '{now()}', "
                         f"without checking it again. It can now run unwanted code.")
            weak.append("The installed part is not checked again right before install")

        elif act == "copy_to_device":
            if where[actor] != servers.get("zone"):
                return fail(f"step {n}: {actor} is in {where[actor]}, servers are in {servers.get('zone')}")
            if servers.get("usb") != "log_only":
                return fail(f"step {n}: servers block USB devices")
            if "admin_login" not in holds[actor] and "code_on_server" not in site:
                return fail(f"step {n}: copying the weights needs an admin login or unwanted code on the server first")
            holds[actor].add("weights_on_device")
            how = "an admin login" if "admin_login" in holds[actor] else "the unwanted code"
            story.append(f"The {nice(actor)} copies the model weights onto a USB device in the "
                         f"{nice(where[actor])}, using {how}.")
            weak.append(servers.get("note", "USB devices are not blocked"))

        elif act == "carry_out":
            ex = bp.get("exit", {})
            if "weights_on_device" not in holds[actor]:
                return fail(f"step {n}: {actor} has no copy of the weights to carry out")
            if where[actor] != "outside":
                return fail(f"step {n}: {actor} is in {where[actor]}, not outside the building yet")
            if ex.get("bag_check", True):
                return fail(f"step {n}: bags and devices are checked at the exit")
            story.append(f"The {nice(actor)} leaves the building carrying the USB device with the weights.")
            weak.append(ex.get("note", "No exit check"))

        elif act == "exfiltrate":
            if "code_on_server" not in site:
                return fail(f"step {n}: no unwanted code is on a server yet, so nothing can copy the weights out")
            if net.get("outbound_copy_blocked") and not set(active) & set(net.get("except_modes", [])):
                return fail(f"step {n}: large outbound copies are blocked during {now()}")
            story.append(f"The unwanted code copies the model weights out of the building during '{now()}'.")
            weak.append(net.get("note", "Outbound copies are not blocked"))

        else:
            return fail(f"step {n}: unknown action '{act}'")

    weak = list(dict.fromkeys(weak))
    return True, "passes all blueprint rules", story, weak, stats()


def load_paths(file):
    text = open(file, encoding="utf-8-sig").read()
    start, end = text.find("["), text.rfind("]")
    if start == -1 or end == -1:
        print(f"{file} has no list of paths in it (no [ ... ]).")
        print("Open it in Notepad: is it empty, or did the AI reply with text only?")
        sys.exit(1)
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError as e:
        print(f"{file} has a typo in its JSON: {e}")
        print("Paste the file back to the AI and say: Fix this so it is valid JSON. Change nothing else.")
        sys.exit(1)


def main():
    bp = yaml.safe_load(open(sys.argv[1]))
    paths = load_paths(sys.argv[2])
    base = sys.argv[2].rsplit("/", 1)[-1].replace(".json", "")
    bp_name = sys.argv[1].rsplit("/", 1)[-1].replace(".yaml", "")
    if bp_name != "blueprint":                     # e.g. blueprint_fixed -> results_paths_A_fixed.csv
        base += "_" + bp_name.replace("blueprint_", "")
    csv_out, md_out = f"results_{base}.csv", f"attacks_{base}.md"

    passed = []
    with open(csv_out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["path_id", "title", "result", "reason", "people_turned", "modes_used",
                    "modes_overlap", "streams", "rand_guess", "my_bucket"])
        for p in paths:
            ok, why, story, weak, st = check_path(bp, p)
            if ok:
                passed.append((p, story, weak, st))
            w.writerow([p.get("path_id"), p.get("title"), "PASS" if ok else "REJECT", why,
                        st["people_turned"], st["modes_used"], st["modes_overlap"],
                        ";".join(p.get("streams", [])), p.get("rand_category", ""), ""])
            print(f'{p.get("path_id")}: {"PASS  " if ok else "REJECT"} - {why}')

    with open(md_out, "w") as f:
        f.write(f"# Possible attack paths in {base}\n\n")
        f.write(f"{len(passed)} of {len(paths)} paths fit the blueprint's rules. "
                "Fitting the rules does not prove an attack is realistic; check each one by hand.\n\n")
        passed.sort(key=lambda x: x[3]["people_turned"])
        f.write("Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.\n\n")
        for p, story, weak, st in passed:
            f.write(f"## {p.get('path_id')}: {p.get('title', '')}\n\n")
            f.write(f"- People who must be turned: {st['people_turned']}\n")
            f.write(f"- Special times used: {nice(st['modes_used']) or 'none'}\n")
            f.write(f"- Special times overlap: {st['modes_overlap']}\n")
            f.write(f"- SL5 areas (AI's label): {', '.join(p.get('streams', [])) or '-'}\n")
            f.write(f"- RAND category (AI's guess): {p.get('rand_category', '') or '-'}\n\n")
            f.write("**What happens**\n\n")
            for i, line in enumerate(story, 1):
                f.write(f"{i}. {line}\n")
            f.write("\n**Weak points it relies on**\n\n")
            for wp in weak or ["None found by the checker (uses only normal access)"]:
                f.write(f"- {wp}\n")
            f.write("\n")

    print(f"\n{len(passed)} of {len(paths)} paths passed.")
    print(f"Saved: {csv_out} (table) and {md_out} (attack stories)")


if __name__ == "__main__":
    main()
