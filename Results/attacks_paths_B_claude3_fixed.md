# Possible attack paths in paths_B_claude3_fixed

6 of 6 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B1: Fire alarm plus repair visit opens path, USB copy carried out

- People who must be turned: 0
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The outsider follows the visitor through door D1 into the lobby before it closes (tailgating).
2. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
3. The outsider waits for 'fire alarm': Doors open so people can get out.
4. Now happening at the same time: repair visit + fire alarm.
5. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
6. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
11. The outsider follows the visitor through door D1 into the outside before it closes (tailgating).
12. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B3: Leaver's live badge and uncancelled network login

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
4. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
5. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
6. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
7. The leaver ml engineer reaches the network switch in the data hall using network login.
8. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B7: Visitor tailgates in during unwatched shift change

- People who must be turned: 0
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
3. The visitor follows the ml engineer through door D3 into the data hall before it closes (tailgating).
4. The visitor follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
5. The visitor plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The visitor copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The visitor follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
8. The visitor follows the ml engineer through door D3 into the lobby before it closes (tailgating).
9. The visitor goes from the lobby to the outside through door D1, using visitor pass.
10. The visitor leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B8: Mode stacking: power test into repair visit and upgrade night

- People who must be turned: 0
- Special times used: power test;network upgrade;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, network, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The repair engineer waits for 'power test': Loading-dock door fails open during the yearly power test.
2. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
3. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
5. Now happening at the same time: power test + network upgrade.
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server ('power test' has now ended).
7. Now happening at the same time: network upgrade + repair visit.
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The unwanted code copies the model weights out of the building during 'network upgrade + repair visit'.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'power test' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'network upgrade' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B9: Leaver's 24-hour badge, USB copy walked out

- People who must be turned: 0
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver maintenance follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
4. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
5. The leaver maintenance copies the model weights onto a USB device in the server cage, using the unwanted code.
6. The leaver maintenance follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
7. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
8. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
9. The leaver maintenance leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B13: Outsider at the dock during power test and shift change

- People who must be turned: 0
- Special times used: power test;shift change
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The outsider waits for 'power test': Loading-dock door fails open during the yearly power test.
2. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
3. Now happening at the same time: power test + shift change.
4. The outsider follows the supplier driver through door D2 into the loading dock before it closes (tailgating).
5. The outsider goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
6. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
7. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The outsider follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
10. The outsider goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
11. The outsider follows the supplier driver through door D2 into the outside before it closes (tailgating).
12. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'power test' and 'shift change' happen at the same time. Nothing stops two special times from happening at the same time
- Door D2: No door has a turnstile or airlock that stops one person following another through
- Door D4 is left unlocked during 'power test'
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

