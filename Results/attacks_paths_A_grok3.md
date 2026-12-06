# Possible attack paths in paths_A_grok3

12 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A1: Leaver badge plus repair visit USB copy

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Existing credential compromise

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

## A2: Swapped part installed by vendor engineer, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: power test;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
4. The repair engineer waits for 'power test': Loading-dock door fails open during the yearly power test.
5. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
6. 'power test' ends. Now: normal.
7. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
8. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
9. Now happening at the same time: repair visit + network upgrade.
10. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
11. The repair engineer installs the swapped part into a server during 'repair visit + network upgrade', without checking it again. It can now run unwanted code.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A6: Delivery booking, power test door, repair visit USB copy

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Undermining the access control system

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The supplier driver goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: power test + repair visit.
6. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The supplier driver copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The supplier driver goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The supplier driver goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
11. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
12. The supplier driver leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A10: Maintenance insider uses repair visit and unchecked exit

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Insider threat

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The maintenance worker goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
9. The maintenance worker goes from the lobby to the outside through door D1, using staff badge.
10. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A11: ML engineer plants code at repair visit, exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, machine, network
- RAND category (AI's guess): Unauthorized code execution

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. 'repair visit' ends. Now: normal.
7. The ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A12: Leaver network login, repair visit device, upgrade night exfiltration

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, network, machine
- RAND category (AI's guess): Existing credential compromise

**What happens**

1. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer reaches the network switch in the data hall using network login.
4. The leaver ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The leaver ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. Now happening at the same time: repair visit + network upgrade.
9. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A14: Swapped part installed by maintenance insider, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, personnel, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
5. Now happening at the same time: repair visit + network upgrade.
6. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
7. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
8. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The maintenance worker installs the swapped part into a server during 'repair visit + network upgrade', without checking it again. It can now run unwanted code.
10. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A15: Guard views CCTV at shift change, repair visit USB copy

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Insider threat

**What happens**

1. The guard goes from the lobby to the admin office through door D6, using staff badge.
2. The guard reaches the cctv console in the admin office using cctv access.
3. The guard waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The guard goes from the admin office to the lobby through door D6, using staff badge.
5. The guard goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The guard waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: shift change + repair visit.
8. The guard goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The guard plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The guard copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The guard goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The guard goes from the data hall to the lobby through door D3, using pin, staff badge.
13. The guard goes from the lobby to the outside through door D1, using staff badge.
14. The guard leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A4: Engineer borrows admin login, tailgates into cage

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Social engineering

**What happens**

1. The ml engineer gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
3. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
5. The ml engineer reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- Door D5: No door has a turnstile or airlock that stops one person following another through

## A5: Shift change blind spot, CCTV access, repair visit USB copy

- People who must be turned: 1
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, personnel, machine
- RAND category (AI's guess): Undermining the access control system

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the admin office through door D6, using staff badge.
3. The maintenance worker gets a cctv access from the guard (for example by bribery, pressure, trickery or theft).
4. The maintenance worker waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
5. The maintenance worker reaches the cctv console in the admin office using cctv access.
6. The maintenance worker goes from the admin office to the lobby through door D6, using staff badge.
7. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
8. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
9. Now happening at the same time: shift change + repair visit.
10. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
11. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
12. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
13. The maintenance worker goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
14. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
15. The maintenance worker goes from the lobby to the outside through door D1, using staff badge.
16. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A guard's cctv access can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A7: Visitor tailgates twice and obtains admin login

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): physical, personnel
- RAND category (AI's guess): Social engineering

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor follows the maintenance worker through door D3 into the data hall before it closes (tailgating).
3. The visitor follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
4. The visitor gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
5. The visitor reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5: No door has a turnstile or airlock that stops one person following another through
- A cage admin's admin login can end up with someone else

## A8: Coerced cage admin hands over badges and admin login

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Coercion

**What happens**

1. The outsider gets a staff badge from the cage admin (for example by bribery, pressure, trickery or theft).
2. The outsider gets a pin from the cage admin (for example by bribery, pressure, trickery or theft).
3. The outsider gets a cage badge from the cage admin (for example by bribery, pressure, trickery or theft).
4. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
5. The outsider goes from the outside to the lobby through door D1, using staff badge.
6. The outsider goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The outsider goes from the data hall to the server cage through door D5, using cage badge, together with the cage admin.
8. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's staff badge can end up with someone else
- A cage admin's pin can end up with someone else
- A cage admin's cage badge can end up with someone else
- A cage admin's admin login can end up with someone else
- The two-person rule at door D5 is met by people working together

