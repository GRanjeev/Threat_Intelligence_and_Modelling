# Possible attack paths in paths_A

15 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A1: Insider cage admin copies weights to USB during repair visit and walks out unchecked

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The cage admin goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The cage admin plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The cage admin copies the model weights onto a USB device in the server cage, using an admin login.
7. The cage admin goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
9. The cage admin goes from the lobby to the outside through door D1, using staff badge.
10. The cage admin leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A2: Leaver maintenance badge still works, enters open cage during repair visit, USB copy carried out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Compromising existing credentials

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

## A3: Supplier driver swaps waiting part, repair engineer installs it, exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network, physical
- RAND category (AI's guess): Supply chain attack

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
8. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
9. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
11. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
12. Now happening at the same time: repair visit + network upgrade.
13. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A4: Once-vetted maintenance worker turns, copies via USB in repair visit, leaves through loading dock

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
2. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The maintenance worker goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The maintenance worker goes from the data hall to the loading dock through door D4, using staff badge.
9. The maintenance worker goes from the loading dock to the outside through door D2, using delivery booking.
10. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A6: Supplier driver enters data hall through dock door opened by fire alarm, USB copy in repair visit

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver waits for 'fire alarm': Doors open so people can get out.
3. The supplier driver goes from the loading dock to the data hall through door D4, which is unlocked because of 'fire alarm'.
4. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: fire alarm + repair visit.
6. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The supplier driver copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The supplier driver goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The supplier driver goes from the data hall to the loading dock through door D4, which is unlocked because of 'fire alarm'.
11. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
12. The supplier driver leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D4 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A7: Repair engineer skips escort via dock door failing open in power test, USB copy in repair visit

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Undermining the access control system itself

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

## A8: Guard acts during shift change when CCTV is unwatched, USB copy in repair visit

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The guard waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
2. The guard goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The guard waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. Now happening at the same time: shift change + repair visit.
5. The guard goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The guard plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The guard copies the model weights onto a USB device in the server cage, using the unwanted code.
8. The guard goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
9. The guard goes from the data hall to the lobby through door D3, using pin, staff badge.
10. The guard goes from the lobby to the outside through door D1, using staff badge.
11. The guard leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A10: Maintenance worker plants USB code, leaver ML engineer's live network login opens switch on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, machine, network, physical
- RAND category (AI's guess): Nontrivial access to data or networks

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. 'repair visit' ends. Now: normal.
7. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
8. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
9. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. The leaver ml engineer reaches the network switch in the data hall using network login.
11. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- A leaver's network login is never cancelled; only the badge is (C8)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A11: Escorted repair engineer copies weights to USB while cage is open, tailgates escort out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Supply chain attack

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
3. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
5. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The repair engineer follows the cage admin through door D3 into the lobby before it closes (tailgating).
12. The repair engineer goes from the lobby to the outside through door D1, using visitor pass.
13. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A12: Repair engineer swaps own part at dock, installs it in repair visit, exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network, physical
- RAND category (AI's guess): Supply chain attack

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer goes from the loading dock to the outside through door D2, using delivery booking.
4. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
5. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
6. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The repair engineer follows the maintenance worker through door D3 into the data hall before it closes (tailgating).
8. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
9. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
11. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
12. Now happening at the same time: repair visit + network upgrade.
13. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A13: Visitor tailgates ML engineer during shift change, USB copy in repair visit, tailgates out

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The visitor goes from the outside to the lobby through door D1, using visitor pass.
3. The visitor waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The visitor follows the ml engineer through door D3 into the data hall before it closes (tailgating).
6. The visitor waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: shift change + repair visit.
8. The visitor goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The visitor plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The visitor copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The visitor goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The ml engineer goes from the data hall to the lobby through door D3, using pin, staff badge.
13. The visitor follows the ml engineer through door D3 into the lobby before it closes (tailgating).
14. The visitor goes from the lobby to the outside through door D1, using visitor pass.
15. The visitor leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A14: ML engineer plants unlogged-in-practice USB code in repair visit, exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, machine, network, physical
- RAND category (AI's guess): Running unauthorized code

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

## A5: Outsider with borrowed visitor pass tailgates staff, copies in repair visit, exits in fire alarm

- People who must be turned: 1
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, personnel, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
2. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
3. The outsider goes from the outside to the lobby through door D1, using visitor pass.
4. The outsider follows the ml engineer through door D3 into the data hall before it closes (tailgating).
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The outsider waits for 'fire alarm': Doors open so people can get out.
10. Now happening at the same time: repair visit + fire alarm.
11. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
13. The outsider goes from the lobby to the outside through door D1, using visitor pass.
14. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A visitor's visitor pass can end up with someone else
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- No one checks bags or devices when people leave

## A9: Outsider steals cage admin's badge, PIN and admin login, reads weights during repair visit

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a staff badge from the cage admin (for example by bribery, pressure, trickery or theft).
2. The outsider gets a pin from the cage admin (for example by bribery, pressure, trickery or theft).
3. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
4. The outsider goes from the outside to the lobby through door D1, using staff badge.
5. The outsider goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's staff badge can end up with someone else
- A cage admin's pin can end up with someone else
- A cage admin's admin login can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## A15: Outsider phishes admin login, uses visitor pass, enters in fire alarm, copies in repair visit

- People who must be turned: 2
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
3. The outsider goes from the outside to the lobby through door D1, using visitor pass.
4. The outsider waits for 'fire alarm': Doors open so people can get out.
5. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
6. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: fire alarm + repair visit.
8. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The outsider copies the model weights onto a USB device in the server cage, using an admin login.
10. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
11. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
12. The outsider goes from the lobby to the outside through door D1, using visitor pass.
13. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- A visitor's visitor pass can end up with someone else
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D3 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

