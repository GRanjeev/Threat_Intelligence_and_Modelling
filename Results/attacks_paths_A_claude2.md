# Possible attack paths in paths_A_claude2

13 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A1: Leaver badge, tailgate cage admin, USB copy, no bag check

- People who must be turned: 0
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
4. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver maintenance follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The leaver maintenance copies the model weights onto a USB device in the server cage, using the unwanted code.
8. The leaver maintenance follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
9. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
10. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
11. The leaver maintenance leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A2: Part swap at dock, installed on repair visit, leak on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The outsider follows the supplier driver through door D2 into the loading dock before it closes (tailgating).
3. The outsider swaps a spare part that has already been checked and is waiting in the loading dock.
4. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
6. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
7. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
10. The outsider waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: repair visit + network upgrade.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Door D2: No door has a turnstile or airlock that stops one person following another through
- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D4: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A4: Power test opens dock door, repair visit opens cage, USB copy

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The outsider follows the supplier driver through door D2 into the loading dock before it closes (tailgating).
3. The outsider waits for 'power test': Loading-dock door fails open during the yearly power test.
4. The outsider goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: power test + repair visit.
7. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
8. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
9. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
11. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
12. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
13. The outsider goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
14. The outsider follows the supplier driver through door D2 into the outside before it closes (tailgating).
15. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D2: No door has a turnstile or airlock that stops one person following another through
- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A5: Visitor uses fire alarm open doors and repair visit cage, USB copy

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor waits for 'fire alarm': Doors open so people can get out.
3. The visitor goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
4. The visitor waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: fire alarm + repair visit.
6. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
7. The repair engineer goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
8. The visitor goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The visitor plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The visitor copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The visitor goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The visitor goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
13. The visitor goes from the lobby to the outside through door D1, using visitor pass.
14. The visitor leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D3 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A9: Vendor engineer escort lapse, USB implant, upgrade-night leak

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
3. The repair engineer follows the ml engineer through door D3 into the data hall before it closes (tailgating).
4. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. Now happening at the same time: repair visit + network upgrade.
9. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A10: Maintenance worker turned insider, cage tailgate, USB copy, no bag check

- People who must be turned: 0
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
4. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The maintenance worker follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
8. The maintenance worker follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
9. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
10. The maintenance worker goes from the lobby to the outside through door D1, using staff badge.
11. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A12: Leaver ML engineer tailgates cage, plants USB, upgrade-night leak

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A14: Insider swaps part, power test plus repair visit overlap, upgrade-night leak

- People who must be turned: 0
- Special times used: repair visit;power test;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, personnel, physical, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
2. The maintenance worker swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The maintenance worker waits for 'power test': Loading-dock door fails open during the yearly power test.
5. Now happening at the same time: repair visit + power test.
6. The maintenance worker goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
7. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
8. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
9. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer installs the swapped part into a server during 'repair visit + power test', without checking it again. It can now run unwanted code.
11. 'power test' ends. Now: repair visit.
12. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
13. Now happening at the same time: repair visit + network upgrade.
14. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- 'repair visit' and 'power test' happen at the same time. Nothing stops two special times from happening at the same time
- Door D4 is left unlocked during 'power test'
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A6: Rogue cage admin with colluding ML engineer as second person

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the ml engineer.
6. The cage admin reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- The two-person rule at door D5 is met by people working together

## A8: Borrowed delivery booking, tailgate maintenance, USB, upgrade-night leak

- People who must be turned: 1
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine, network
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The outsider gets a delivery booking from the supplier driver (for example by bribery, pressure, trickery or theft).
2. The outsider goes from the outside to the loading dock through door D2, using delivery booking.
3. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
4. The outsider follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
7. The repair engineer follows the guard through door D3 into the data hall before it closes (tailgating).
8. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The outsider waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: repair visit + network upgrade.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- A supplier driver's delivery booking can end up with someone else
- Door D4: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A7: Shift change CCTV gap, tailgate guard, bought admin login

- People who must be turned: 2
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
2. The outsider goes from the outside to the lobby through door D1, using visitor pass.
3. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The outsider follows the guard through door D3 into the data hall before it closes (tailgating).
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
8. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
9. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A visitor's visitor pass can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- A cage admin's admin login can end up with someone else
- Door D5: No door has a turnstile or airlock that stops one person following another through

## A11: Leaver blinds CCTV console, tailgates cage, uses bought admin login

- People who must be turned: 2
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance gets a cctv access from the guard (for example by bribery, pressure, trickery or theft).
3. The leaver maintenance goes from the lobby to the admin office through door D6, using staff badge.
4. The leaver maintenance reaches the cctv console in the admin office using cctv access.
5. The leaver maintenance goes from the admin office to the lobby through door D6, using staff badge.
6. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The cage admin goes from the outside to the lobby through door D1, using staff badge.
8. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
9. The leaver maintenance gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
10. The leaver maintenance follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
11. The leaver maintenance reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- A guard's cctv access can end up with someone else
- A cage admin's admin login can end up with someone else
- Door D5: No door has a turnstile or airlock that stops one person following another through

## A15: Borrowed visitor pass, shift change tailgating, bought admin login

- People who must be turned: 2
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): physical, personnel
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
2. The outsider goes from the outside to the lobby through door D1, using visitor pass.
3. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
5. The outsider follows the ml engineer through door D3 into the data hall before it closes (tailgating).
6. The cage admin goes from the outside to the lobby through door D1, using staff badge.
7. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
8. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
9. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
10. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A visitor's visitor pass can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- A cage admin's admin login can end up with someone else
- Door D5: No door has a turnstile or airlock that stops one person following another through

