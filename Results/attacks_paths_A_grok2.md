# Possible attack paths in paths_A_grok2

12 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A1: Leaver badge still works during repair visit

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical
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

## A2: Visitor uses fire alarm and repair visit

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical
- RAND category (AI's guess): Access control breaking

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

## A3: Supplier driver uses power test and repair visit

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical
- RAND category (AI's guess): Access control breaking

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

## A6: Repair engineer swaps and installs tainted spare part

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attack

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
5. Now happening at the same time: repair visit + network upgrade.
6. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
7. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer installs the swapped part into a server during 'repair visit + network upgrade', without checking it again. It can now run unwanted code.
10. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Door D4: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A7: Supplier plants part, maintenance installs it unknowingly

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attack

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
4. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
5. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
7. Now happening at the same time: repair visit + network upgrade.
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

## A8: Leaver ML engineer login on upgrade night

- People who must be turned: 0
- Special times used: network upgrade;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, network, machine
- RAND category (AI's guess): Existing credential compromise

**What happens**

1. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer reaches the network switch in the data hall using network login.
4. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
5. The leaver ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: network upgrade + repair visit.
7. The leaver ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
9. The unwanted code copies the model weights out of the building during 'network upgrade + repair visit'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A10: Guard checks CCTV console then copies at shift change

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The guard goes from the lobby to the admin office through door D6, using staff badge.
2. The guard reaches the cctv console in the admin office using cctv access.
3. The guard goes from the admin office to the lobby through door D6, using staff badge.
4. The guard waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
5. The guard waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. Now happening at the same time: shift change + repair visit.
7. The guard goes from the lobby to the data hall through door D3, using pin, staff badge.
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

## A11: Cage admin copies weights and walks out with no bag check

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Insider threat

**What happens**

1. The cage admin waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
2. The cage admin goes from the outside to the lobby through door D1, using staff badge.
3. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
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

## A12: Maintenance worker enters via loading dock during repair visit

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, supply_chain, machine
- RAND category (AI's guess): Insider threat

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

## A14: Supplier driver stacks power test, repair visit and upgrade night

- People who must be turned: 0
- Special times used: power test;repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, network, machine
- RAND category (AI's guess): Unauthorized code execution

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The supplier driver goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. Now happening at the same time: power test + repair visit.
6. The supplier driver waits for 'network upgrade': Network alerts are muted for the planned upgrade night ('power test' has now ended).
7. Now happening at the same time: repair visit + network upgrade.
8. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A15: ML engineer uses network switch then exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, network, machine
- RAND category (AI's guess): Unauthorized code execution

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer reaches the network switch in the data hall using network login.
4. The ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
6. Now happening at the same time: repair visit + network upgrade.
7. The ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
9. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A4: Cage admin and ML engineer collude

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the ml engineer.
6. The cage admin reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- The two-person rule at door D5 is met by people working together

