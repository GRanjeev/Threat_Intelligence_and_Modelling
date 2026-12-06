# Possible attack paths in paths_A_claude3

15 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A1: Leaver badge still works, open cage on repair visit, USB copy carried out unchecked

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The leaver maintenance waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
2. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
3. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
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

## A3: Driver swaps waiting spare part, vendor installs it on repair visit, exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
5. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
6. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
7. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
10. The supplier driver waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: repair visit + network upgrade.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D4: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A4: Vendor engineer follows escort, uses open cage to copy to USB and walks out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
2. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
3. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
4. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The repair engineer follows the maintenance worker through door D3 into the data hall before it closes (tailgating).
6. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The repair engineer follows the maintenance worker through door D3 into the lobby before it closes (tailgating).
12. The repair engineer goes from the lobby to the outside through door D1, using visitor pass.
13. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A5: Leaver ML engineer uses live badge and login when repair visit and upgrade night overlap

- People who must be turned: 0
- Special times used: network upgrade;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, network, machine
- RAND category (AI's guess): Nontrivial access to data or networks

**What happens**

1. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
2. The leaver ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
3. Now happening at the same time: network upgrade + repair visit.
4. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
5. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The leaver ml engineer reaches the network switch in the data hall using network login.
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

## A6: Outsider tailgates delivery, uses fire-alarm open doors during repair visit, carries out USB copy

- People who must be turned: 0
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Bypassing the primary security system altogether

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The outsider follows the supplier driver through door D2 into the loading dock before it closes (tailgating).
3. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The outsider waits for 'fire alarm': Doors open so people can get out.
5. Now happening at the same time: repair visit + fire alarm.
6. The outsider goes from the loading dock to the data hall through door D4, which is unlocked because of 'fire alarm'.
7. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
9. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
10. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
11. The outsider goes from the data hall to the loading dock through door D4, which is unlocked because of 'fire alarm'.
12. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
13. The outsider follows the supplier driver through door D2 into the outside before it closes (tailgating).
14. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D2: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D4 is left unlocked during 'fire alarm'
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A12: Once-checked maintenance worker swaps waiting part; vendor installs it; exfiltrates on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
2. The maintenance worker swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
5. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
6. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
7. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
9. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. Now happening at the same time: repair visit + network upgrade.
11. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D4: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A14: Insider guard uses unwatched shift change and open cage to copy to USB and walk out

- People who must be turned: 0
- Special times used: shift change;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The guard waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
2. The guard waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
3. Now happening at the same time: shift change + repair visit.
4. The guard goes from the lobby to the data hall through door D3, using pin, staff badge.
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

## A2: Outsider tailgates cage admin at shift change, plants USB, exfiltrates on upgrade night

- People who must be turned: 1
- Special times used: shift change;network upgrade
- Special times overlap: no
- SL5 areas (AI's label): physical, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
2. The cage admin goes from the outside to the lobby through door D1, using staff badge.
3. The outsider follows the cage admin through door D1 into the lobby before it closes (tailgating).
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The outsider follows the cage admin through door D3 into the data hall before it closes (tailgating).
6. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the outsider.
7. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
8. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
9. 'shift change' ends. Now: normal.
10. The outsider waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D1: No door has a turnstile or airlock that stops one person following another through
- Door D3: No door has a turnstile or airlock that stops one person following another through
- The two-person rule at door D5 is met by people working together
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A7: Outsider enters via dock door during power test, tailgates into cage, USB exfiltrates on upgrade night

- People who must be turned: 1
- Special times used: power test;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine, network
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The outsider follows the supplier driver through door D2 into the loading dock before it closes (tailgating).
3. The outsider waits for 'power test': Loading-dock door fails open during the yearly power test.
4. The outsider goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the outsider.
8. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
9. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The outsider waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: power test + network upgrade.
12. The unwanted code copies the model weights out of the building during 'power test + network upgrade'.

**Weak points it relies on**

- Door D2: No door has a turnstile or airlock that stops one person following another through
- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- The two-person rule at door D5 is met by people working together
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'power test' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A8: Turned maintenance worker uses obtained admin login in open cage on repair visit

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Human intelligence

**What happens**

1. The maintenance worker gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The maintenance worker waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
3. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
4. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
5. The maintenance worker goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The maintenance worker reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## A10: Colluding guard blinds CCTV; outsider on borrowed visitor pass tailgates in and walks out with USB copy

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The guard goes from the lobby to the admin office through door D6, using staff badge.
2. The guard reaches the cctv console in the admin office using cctv access.
3. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
4. The outsider goes from the outside to the lobby through door D1, using visitor pass.
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The outsider follows the cage admin through door D3 into the data hall before it closes (tailgating).
8. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
9. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
11. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
12. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
13. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
14. The outsider follows the cage admin through door D3 into the lobby before it closes (tailgating).
15. The outsider goes from the lobby to the outside through door D1, using visitor pass.
16. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A visitor's visitor pass can end up with someone else
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A11: Leaver ML engineer swaps dock part, installs it on repair visit, uses live login on upgrade night

- People who must be turned: 1
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The leaver ml engineer gets a delivery booking from the supplier driver (for example by bribery, pressure, trickery or theft).
2. The leaver ml engineer goes from the outside to the loading dock through door D2, using delivery booking.
3. The leaver ml engineer swaps a spare part that has already been checked and is waiting in the loading dock.
4. The leaver ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The leaver ml engineer goes from the loading dock to the data hall through door D4, using staff badge.
6. The leaver ml engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The leaver ml engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
8. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
9. Now happening at the same time: repair visit + network upgrade.
10. The leaver ml engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
11. The leaver ml engineer reaches the network switch in the data hall using network login.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- A supplier driver's delivery booking can end up with someone else
- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A13: Insider ML engineer obtains admin login and tailgates cage admin into cage

- People who must be turned: 2
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The ml engineer gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
3. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the ml engineer.
7. The ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
8. The ml engineer reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- The two-person rule at door D5 is met by people working together
- Door D5: No door has a turnstile or airlock that stops one person following another through

## A15: Outsider obtains staff badge, PIN and admin login, enters open cage on repair visit

- People who must be turned: 2
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a staff badge from the ml engineer (for example by bribery, pressure, trickery or theft).
2. The outsider gets a pin from the ml engineer (for example by bribery, pressure, trickery or theft).
3. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
4. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The outsider goes from the outside to the lobby through door D1, using staff badge.
6. The outsider goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A ml engineer's staff badge can end up with someone else
- A ml engineer's pin can end up with someone else
- A cage admin's admin login can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## A9: Bribed cage admin hands over login and lets outsider follow into cage at shift change

- People who must be turned: 3
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, network
- RAND category (AI's guess): Human intelligence

**What happens**

1. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
3. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The outsider goes from the outside to the lobby through door D1, using visitor pass.
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The outsider follows the cage admin through door D3 into the data hall before it closes (tailgating).
8. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the outsider.
9. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
10. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- A visitor's visitor pass can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- The two-person rule at door D5 is met by people working together
- Door D5: No door has a turnstile or airlock that stops one person following another through

