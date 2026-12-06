# Possible attack paths in paths_B_claude3

9 of 15 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B2: Vendor swaps waiting part, installs it, leak on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, physical, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer swaps a spare part that has already been checked and is waiting in the loading dock.
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
5. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
6. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
7. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. Now happening at the same time: repair visit + network upgrade.
9. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D4: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B4: Lone cage admin while repair visit holds cage open

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, network
- RAND category (AI's guess): Human intelligence

**What happens**

1. The cage admin waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
2. The cage admin goes from the outside to the lobby through door D1, using staff badge.
3. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The cage admin goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The cage admin reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'

## B6: Driver uses power-test dock door and repair-open cage

- People who must be turned: 0
- Special times used: power test;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, supply_chain, machine
- RAND category (AI's guess): Bypassing primary security system altogether

**What happens**

1. The supplier driver waits for 'power test': Loading-dock door fails open during the yearly power test.
2. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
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

## B10: Driver swaps waiting part, vendor installs it, leak on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: yes
- SL5 areas (AI's label): supply_chain, machine, physical, network
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The supplier driver goes from the outside to the loading dock through door D2, using delivery booking.
2. The supplier driver swaps a spare part that has already been checked and is waiting in the loading dock.
3. The supplier driver goes from the loading dock to the outside through door D2, using delivery booking.
4. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
5. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The repair engineer follows the ml engineer through door D3 into the data hall before it closes (tailgating).
7. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer installs the swapped part into a server during 'repair visit', without checking it again. It can now run unwanted code.
9. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
10. Now happening at the same time: repair visit + network upgrade.
11. The unwanted code copies the model weights out of the building during 'repair visit + network upgrade'.

**Weak points it relies on**

- Parts are checked on arrival, then wait at the loading dock before install (C11)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- Door D5 is left unlocked during 'repair visit'
- The installed part is not checked again right before install
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- 'repair visit' and 'network upgrade' happen at the same time. Nothing stops two special times from happening at the same time
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B11: Maintenance insider via weak dock door during repair visit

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

## B12: Insider network change on upgrade night

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): network, physical, machine
- RAND category (AI's guess): Nontrivial access to data or network

**What happens**

1. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
2. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
4. The ml engineer reaches the network switch in the data hall using network login.
5. The ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B15: Vendor enters at dock, plugs USB, leak on upgrade night

- People who must be turned: 0
- Special times used: repair visit;network upgrade
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, physical, machine, network
- RAND category (AI's guess): Running unauthorized code

**What happens**

1. The repair engineer goes from the outside to the loading dock through door D2, using delivery booking.
2. The repair engineer follows the maintenance worker through door D4 into the data hall before it closes (tailgating).
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. 'repair visit' ends. Now: normal.
7. The repair engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
8. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- Door D4: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## B5: Once-vetted maintenance worker with borrowed admin login at shift change

- People who must be turned: 1
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): personnel, network, physical
- RAND category (AI's guess): Human intelligence

**What happens**

1. The maintenance worker gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
2. The maintenance worker waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
3. The maintenance worker goes from the outside to the loading dock through door D2, using delivery booking.
4. The maintenance worker goes from the loading dock to the data hall through door D4, using staff badge.
5. The maintenance worker follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The maintenance worker reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A cage admin's admin login can end up with someone else
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D5: No door has a turnstile or airlock that stops one person following another through

## B14: Stolen visitor pass and admin login, fire alarm plus repair visit

- People who must be turned: 2
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The outsider gets a visitor pass from the visitor (for example by bribery, pressure, trickery or theft).
2. The outsider gets a admin login from the cage admin (for example by bribery, pressure, trickery or theft).
3. The outsider goes from the outside to the lobby through door D1, using visitor pass.
4. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
5. The outsider waits for 'fire alarm': Doors open so people can get out.
6. Now happening at the same time: repair visit + fire alarm.
7. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
8. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
9. The outsider reaches the model weights in the server cage using admin login.

**Weak points it relies on**

- A visitor's visitor pass can end up with someone else
- A cage admin's admin login can end up with someone else
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5 is left unlocked during 'repair visit'

