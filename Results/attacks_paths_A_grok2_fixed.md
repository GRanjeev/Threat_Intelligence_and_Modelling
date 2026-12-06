# Possible attack paths in paths_A_grok2_fixed

3 of 3 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A5: Repair engineer tailgates into data hall

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, physical
- RAND category (AI's guess): Access control breaking

**What happens**

1. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
2. The maintenance worker goes from the outside to the lobby through door D1, using staff badge.
3. The repair engineer follows the maintenance worker through door D3 into the data hall before it closes (tailgating).
4. The maintenance worker goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
6. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
7. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The repair engineer follows the maintenance worker through door D3 into the lobby before it closes (tailgating).
11. The repair engineer goes from the lobby to the outside through door D1, using visitor pass.
12. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A9: ML engineer tailgates into cage behind cage admin

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, personnel
- RAND category (AI's guess): Access control breaking

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The ml engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
8. The ml engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
9. The ml engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
10. The ml engineer goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The ml engineer goes from the lobby to the outside through door D1, using staff badge.
12. The ml engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- No one checks bags or devices when people leave

## A13: Outsider chains tailgating behind visitor and guard

- People who must be turned: 0
- Special times used: repair visit;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical
- RAND category (AI's guess): Access control breaking

**What happens**

1. The outsider follows the visitor through door D1 into the lobby before it closes (tailgating).
2. The outsider follows the guard through door D3 into the data hall before it closes (tailgating).
3. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The outsider waits for 'fire alarm': Doors open so people can get out.
9. Now happening at the same time: repair visit + fire alarm.
10. The outsider goes from the data hall to the lobby through door D3, which is unlocked because of 'fire alarm'.
11. The visitor goes from the outside to the lobby through door D1, using visitor pass.
12. The outsider follows the visitor through door D1 into the outside before it closes (tailgating).
13. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- No one checks bags or devices when people leave

