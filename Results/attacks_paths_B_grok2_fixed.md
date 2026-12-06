# Possible attack paths in paths_B_grok2_fixed

2 of 2 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B2: Leaver network login, part swap, repair visit, upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Account compromise

**What happens**

1. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer goes from the data hall to the loading dock through door D4, using staff badge.
4. The leaver ml engineer swaps a spare part that has already been checked and is waiting in the loading dock.
5. The leaver ml engineer goes from the loading dock to the data hall through door D4, using staff badge.
6. The leaver ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. The leaver ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The leaver ml engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
9. The leaver ml engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: repair visit + network upgrade.
12. The leaver ml engineer reaches the network switch in the data hall using network login.
13. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B8: ML engineer login, shift change, part swap, upgrade night

- People who must be turned: 0
- Special times used: shift change;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): network, physical, supply_chain, machine
- RAND category (AI's guess): Existing access

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer goes from the data hall to the loading dock through door D4, using staff badge.
4. The ml engineer swaps a spare part that has already been checked and is waiting in the loading dock.
5. The ml engineer goes from the loading dock to the data hall through door D4, using staff badge.
6. The ml engineer waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
7. The ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
8. Now happening at the same time: shift change + repair visit.
9. The ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The ml engineer installs the swapped part into a server during 'shift change + repair visit', without checking it again. It can now run unwanted code.
11. The ml engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night ('shift change' has now ended).
13. Now happening at the same time: repair visit + network upgrade.
14. The ml engineer reaches the network switch in the data hall using network login.
15. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

