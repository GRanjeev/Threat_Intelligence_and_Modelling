# Possible attack paths in paths_B

12 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B2: Leaver badge still works, cage open for repair, USB copy out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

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

## B3: Vendor engineer uses fire alarm during repair visit to USB copy

- People who must be turned: 0
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
2. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
3. The repair engineer waits for 'fire alarm': Doors open so people can get out.
4. Now happening at the same time: repair visit + fire alarm.
5. The repair engineer goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
6. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
11. The repair engineer goes from the lobby to the outside through door D1, using visitor pass.
12. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B4: Driver swaps waiting part, vendor installs it, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
5. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
9. The supplier driver waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. Now happening at the same time: repair visit + network upgrade.
11. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B5: Leaver ML engineer: live badge and login, USB code during repair, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, network, physical, machine
- RAND category (AI's guess): Nontrivial access to data or networks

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

## B6: Lone cage admin during repair copies weights and walks out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, network, personnel
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The cage admin goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The cage admin copies the model weights onto a USB device in the server cage, using an admin login.
6. The cage admin goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
7. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
8. The cage admin goes from the lobby to the outside through door D1, using staff badge.
9. The cage admin leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B8: Insider maintenance worker swaps and installs part, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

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

## B9: Driver walks through dock door in power test, open cage at repair, USB copy out

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Bypassing primary security system altogether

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

## B12: Vendor plugs USB code during repair, exfiltrate on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
3. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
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

## B13: Chain three special times: dock door, open cage, muted network

- People who must be turned: 0
- Special times used: power test;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine, network
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The supplier driver goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: power test + repair visit.
6. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The supplier driver waits for 'network upgrade': Network alerts are muted for the planned upgrade night ('power test' has now ended).
9. Now happening at the same time: repair visit + network upgrade.
10. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B7: Stolen admin login, tailgate in at shift change, open cage at repair

- People who must be turned: 1
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
3. The outsider follows the ml engineer through door D1 into the lobby before it closes (tailgating).
4. The outsider follows the ml engineer through door D3 into the data hall before it closes (tailgating).
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: shift change + repair visit.
7. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D1: No door has a turnstile or airlock that stops one person following another through
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'shift change' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'

## B10: Stolen badge and booking open dock door, cage at repair, USB copy out

- People who must be turned: 2
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a staff badge from the maintenance worker (for example by bribery, pressure, trickery or theft).
2. The outsider gets a delivery booking from the supplier driver (for example by bribery, pressure, trickery or theft).
3. The outsider goes from the outside to the loading dock through door D2, using delivery booking.
4. The outsider goes from the loading dock to the data hall through door D4, using staff badge.
5. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The outsider goes from the data hall to the loading dock through door D4, using staff badge.
11. The outsider goes from the loading dock to the outside through door D2, using delivery booking.
12. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A maintenance worker's staff badge can end up with someone else
- A supplier driver's delivery booking can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B15: Outsider uses leaver's badge and PIN plus guard's CCTV access, cage at repair, USB copy out

- People who must be turned: 2
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The outsider gets a staff badge from the leaver maintenance (for example by bribery, pressure, trickery or theft).
2. The outsider gets a pin from the leaver maintenance (for example by bribery, pressure, trickery or theft).
3. The outsider gets a cctv access from the guard (for example by bribery, pressure, trickery or theft).
4. The outsider goes from the outside to the lobby through door D1, using staff badge.
5. The outsider goes from the lobby to the admin office through door D6, using staff badge.
6. The outsider reaches the cctv console in the admin office using cctv access.
7. The outsider goes from the admin office to the lobby through door D6, using staff badge.
8. The outsider goes from the lobby to the data hall through door D3, using pin, staff badge.
9. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
10. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
11. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
12. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
13. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
14. The outsider goes from the data hall to the lobby through door D3, using pin, staff badge.
15. The outsider goes from the lobby to the outside through door D1, using staff badge.
16. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver maintenance's staff badge can end up with someone else
- A leaver maintenance's pin can end up with someone else
- A guard's cctv access can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

