# Possible attack paths in paths_B_grok2

13 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B1: Leaver badge, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Existing access

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver maintenance waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The leaver maintenance goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The leaver maintenance copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The leaver maintenance goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
9. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
10. The leaver maintenance leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B3: Swapped part at dock, power test, repair visit, upgrade night

- People who must be turned: 0
- Special times used: power test;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, physical, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
4. The repair engineer waits for 'power test': Loading-dock door fails open during the yearly power test.
5. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: power test + repair visit.
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer installs the swapped part into a server during 'power test + repair visit', without checking it again. It can now run unwanted code.
10. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night ('power test' has now ended).
11. Now happening at the same time: repair visit + network upgrade.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B4: Visitor pass, fire alarm, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Bypass of physical security

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor waits for 'fire alarm': Doors open so people can get out.
3. The visitor goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
4. The visitor waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: fire alarm + repair visit.
6. The visitor goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The visitor plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The visitor copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The visitor goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The visitor goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
11. The visitor goes from the lobby to the outside through door D1, using visitor pass.
12. The visitor leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D3 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B5: Maintenance insider, shift change, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Existing access

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The maintenance worker waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: shift change + repair visit.
6. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The maintenance worker goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The maintenance worker goes from the lobby to the outside through door D1, using staff badge.
12. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B7: Dock door power test, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Bypass of physical security

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: power test + repair visit.
6. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
11. The repair engineer goes from the loading dock to the outside through door D2, using delivery booking.
12. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B10: Guard uses CCTV console, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Existing access

**What happens**

1. The guard goes from the lobby to the admin office through door D6, using staff badge.
2. The guard reaches the cctv console in the admin office using cctv access.
3. The guard goes from the admin office to the lobby through door D6, using staff badge.
4. The guard goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The guard waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The guard goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The guard plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The guard copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The guard goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The guard goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The guard goes from the lobby to the outside through door D1, using staff badge.
12. The guard leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B11: Swapped part, fire alarm, repair visit, upgrade night

- People who must be turned: 0
- Special times used: fire alarm;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, physical, network
- RAND category (AI's guess): Unauthorized code execution

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer waits for 'fire alarm': Doors open so people can get out.
4. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'fire alarm'.
5. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: fire alarm + repair visit.
7. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer installs the swapped part into a server during 'fire alarm + repair visit', without checking it again. It can now run unwanted code.
9. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night ('fire alarm' has now ended).
10. Now happening at the same time: repair visit + network upgrade.
11. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D4 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B13: Tailgating behind visitor, fire alarm, repair visit, USB carry-out

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Bypass of physical security

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The outsider follows the visitor through door D1 into the lobby before it closes (tailgating).
3. The outsider waits for 'fire alarm': Doors open so people can get out.
4. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: fire alarm + repair visit.
7. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
9. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
10. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
11. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
12. The visitor goes from the lobby to the outside through door D1, using visitor pass.
13. The outsider follows the visitor through door D1 into the outside before it closes (tailgating).
14. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D3 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B14: Maintenance insider swaps part, repair visit, upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Unauthorized code execution

**What happens**

1. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
2. The maintenance worker swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
4. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The maintenance worker installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
7. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. Now happening at the same time: repair visit + network upgrade.
9. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B9: Leaver asks cage admin for login, repair visit

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, network, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
4. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver maintenance gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
6. The leaver maintenance waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. The leaver maintenance goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The leaver maintenance reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- A cage admin's admin login can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## B12: Driver borrows staff badge, repair visit, USB carry-out

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, personnel, physical, machine
- RAND category (AI's guess): Account compromise

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver gets a staff badge from the maintenance worker (for example by bribery, pressure, trickery or theft).
3. The supplier driver goes from the loading dock to the data hall through door D4, using staff badge.
4. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The supplier driver copies the model weights onto a USB device in the server cage, using the unwanted code.
8. The supplier driver goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
9. The supplier driver goes from the data hall to the loading dock through door D4, using staff badge.
10. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
11. The supplier driver leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A maintenance worker's staff badge can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B15: Borrowed badge and PIN, shift change, repair visit, USB carry-out

- People who must be turned: 1
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, supply_chain, machine
- RAND category (AI's guess): Coercion

**What happens**

1. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
2. The repair engineer gets a staff badge from the maintenance worker (for example by bribery, pressure, trickery or theft).
3. The repair engineer gets a pin from the maintenance worker (for example by bribery, pressure, trickery or theft).
4. The repair engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The repair engineer waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: shift change + repair visit.
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The repair engineer goes from the data hall to the lobby through door D3, using pin, staff badge.
13. The repair engineer goes from the lobby to the outside through door D1, using staff badge, visitor pass.
14. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A maintenance worker's staff badge can end up with someone else
- A maintenance worker's pin can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B6: Tailgating into cage, borrowed admin login

- People who must be turned: 2
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): physical, network
- RAND category (AI's guess): Access control vulnerabilities

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The visitor goes from the outside to the lobby through door D1, using visitor pass.
3. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The visitor follows the cage admin through door D3 into the data hall before it closes (tailgating).
5. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
6. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the maintenance worker.
8. The visitor follows the cage admin and the maintenance worker through door D5 into the server cage before it closes (tailgating).
9. The visitor gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
10. The visitor reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- The two-person rule at door D5 is met by people working together
- Door D5: No door has a turnstile or airlock that stops one person following another through
- A cage admin's admin login can end up with someone else

