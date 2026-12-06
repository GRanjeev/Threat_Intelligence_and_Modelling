# Possible attack paths in paths_B_claude2

15 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B1: Leaver uses still-working badge, copies weights to USB in open cage, walks out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver maintenance waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The leaver maintenance goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The leaver maintenance copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The leaver maintenance goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
12. The leaver maintenance leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B2: Leaver ML engineer uses old login, tailgates into cage, plants USB code, leaks on upgrade night

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, network, physical, machine
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer reaches the network switch in the data hall using network login.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
7. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
9. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B3: Driver swaps waiting part, unaware vendor engineer installs it, code leaks on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, personnel, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
4. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
7. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
8. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
9. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
11. The supplier driver waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
12. Now happening at the same time: repair visit + network upgrade.
13. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B4: Driver walks through failed-open dock door during power test, copies to USB in open cage, drives out

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Undermining the access control system itself

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The supplier driver goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The supplier driver waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: power test + repair visit.
8. The supplier driver goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The supplier driver plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The supplier driver copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The supplier driver goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The supplier driver goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
13. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
14. The supplier driver leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B5: Outsider tailgates in, uses fire-alarm open doors and open cage, USB copy, leaves with evacuees

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The outsider follows the ml engineer through door D1 into the lobby before it closes (tailgating).
3. The outsider waits for 'fire alarm': Doors open so people can get out.
4. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
7. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
8. Now happening at the same time: fire alarm + repair visit.
9. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
10. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
11. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
12. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
13. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
14. The outsider follows the guard through door D1 into the outside before it closes (tailgating).
15. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- Door D3 is left unlocked during 'fire alarm'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B6: Long-unvetted maintenance worker tailgates into cage at shift change, USB copy, walks out

- People who must be turned: 0
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Human intelligence

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The maintenance worker waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
6. The maintenance worker follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
7. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The maintenance worker copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The maintenance worker follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
10. The maintenance worker goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The maintenance worker goes from the lobby to the outside through door D1, using staff badge.
12. The maintenance worker leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B9: Unescorted vendor engineer enters via dock booking during power test, USB copy in open cage, leaves via dock

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer waits for 'power test': Loading-dock door fails open during the yearly power test.
3. The repair engineer goes from the loading dock to the data hall through door D4, which is unlocked because of 'power test'.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. Now happening at the same time: power test + repair visit.
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
12. The repair engineer goes from the data hall to the loading dock through door D4, which is unlocked because of 'power test'.
13. The repair engineer goes from the loading dock to the outside through door D2, using delivery booking.
14. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- 'power test' changes the normal rules (Loading-dock door fails open during the yearly power test)
- Door D4 is left unlocked during 'power test'
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'power test' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B10: Vendor engineer swaps own waiting part via dock booking, installs it, code leaks on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, physical, machine, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer swaps a spare part that has already been checked and is waiting in the loading dock.
3. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
4. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
5. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
6. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
7. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
9. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. Now happening at the same time: repair visit + network upgrade.
11. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- Door D4: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B11: Maintenance insider swaps waiting part using own booking, vendor installs it, code leaks on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, supply_chain, machine, network
- RAND category (AI's guess): Human intelligence

**What happens**

1. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
2. The maintenance worker swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The cage admin goes from the outside to the lobby through door D1, using staff badge.
5. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The repair engineer follows the cage admin through door D3 into the data hall before it closes (tailgating).
8. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
10. The maintenance worker waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
11. Now happening at the same time: repair visit + network upgrade.
12. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B12: Leaver plants USB code in open cage during repair, code leaks on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): personnel, physical, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver maintenance waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The leaver maintenance goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The leaver maintenance goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
9. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
10. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
11. The leaver maintenance waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
12. Now happening at the same time: repair visit + network upgrade.
13. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B14: Maintenance insider plants USB code, leaver ML engineer uses old login on switch during upgrade night to leak

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine, network
- RAND category (AI's guess): Nontrivial access to data or networks

**What happens**

1. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
2. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The maintenance worker follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The maintenance worker plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
8. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
9. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. The leaver ml engineer reaches the network switch in the data hall using network login.
11. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- A leaver's network login is never cancelled; only the badge is (C8)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B15: Visitor uses fire-alarm open doors on upgrade night, tailgates into cage, plants USB code that leaks

- People who must be turned: 0
- Special times used: network upgrade;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
3. The visitor waits for 'fire alarm': Doors open so people can get out.
4. Now happening at the same time: network upgrade + fire alarm.
5. The visitor goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
6. The cage admin goes from the outside to the lobby through door D1, using staff badge.
7. The cage admin goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
8. The visitor follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
9. The visitor plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The unwanted code copies the model weights out of the building during 'network upgrade + fire alarm'.

**Weak points it relies on**

- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'network upgrade' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B7: Insider cage admin copies weights alone with own login during shift change, walks out

- People who must be turned: 1
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): network, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the ml engineer.
6. The cage admin waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
7. The cage admin copies the model weights onto a USB device in the server cage, using an admin login.
8. The cage admin goes from the server cage to the data hall through door D5, using cage badge, together with the ml engineer.
9. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
10. The cage admin goes from the lobby to the outside through door D1, using staff badge.
11. The cage admin leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- The two-person rule at door D5 is met by people working together
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B8: Visitor gets admin login from cage admin, tailgates to data hall, enters open cage, reads weights

- People who must be turned: 1
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, network, personnel
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The visitor goes from the outside to the lobby through door D1, using visitor pass.
2. The visitor gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
3. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The visitor follows the ml engineer through door D3 into the data hall before it closes (tailgating).
5. The cage admin goes from the outside to the lobby through door D1, using staff badge.
6. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
7. The visitor waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
8. The visitor goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The visitor reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## B13: Outsider tailgates in at shift change, gets admin login from cage admin, tailgates into cage, reads weights

- People who must be turned: 1
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): physical, network, personnel
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The outsider follows the ml engineer through door D1 into the lobby before it closes (tailgating).
3. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
4. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The outsider follows the ml engineer through door D3 into the data hall before it closes (tailgating).
6. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
7. The cage admin goes from the outside to the lobby through door D1, using staff badge.
8. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
9. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
10. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- A cage admin's admin login can end up with someone else
- Door D5: No door has a turnstile or airlock that stops one person following another through

