# Possible attack paths in paths_B_claude1_fixed

3 of 3 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## B1: Tailgate in, open cage during repair, USB copy, walk out

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The outsider follows the ml engineer through door D1 into the lobby before it closes (tailgating).
2. The outsider follows the ml engineer through door D3 into the data hall before it closes (tailgating).
3. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The outsider goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The outsider goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The outsider follows the ml engineer through door D3 into the lobby before it closes (tailgating).
9. The outsider follows the ml engineer through door D1 into the outside before it closes (tailgating).
10. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B11: Leaver tailgates a cage admin at shift change, USB copy out

- People who must be turned: 0
- Special times used: shift change
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The leaver maintenance goes from the outside to the lobby through door D1, using staff badge.
2. The leaver maintenance goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the outside to the lobby through door D1, using staff badge.
4. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver maintenance waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
6. The leaver maintenance follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
7. The leaver maintenance plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
8. The leaver maintenance copies the model weights onto a USB device in the server cage, using the unwanted code.
9. The leaver maintenance follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
10. The leaver maintenance goes from the data hall to the lobby through door D3, using pin, staff badge.
11. The leaver maintenance goes from the lobby to the outside through door D1, using staff badge.
12. The leaver maintenance leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- A leaver's badge and PIN still work for up to 24 hours (C8)
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## B14: Fire alarm during shift change opens hall, tailgate cage admin, USB copy out

- People who must be turned: 0
- Special times used: shift change;fire alarm
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Unauthorized physical access to systems

**What happens**

1. The outsider follows the visitor through door D1 into the lobby before it closes (tailgating).
2. The cage admin goes from the outside to the lobby through door D1, using staff badge.
3. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
4. The outsider waits for 'shift change': Guards swap posts; CCTV is not watched for about 15 minutes.
5. The outsider waits for 'fire alarm': Doors open so people can get out.
6. Now happening at the same time: shift change + fire alarm.
7. The outsider goes from the lobby to the data hall through door D3, which is unlocked because of 'fire alarm'.
8. The outsider follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
9. The outsider plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
10. The outsider copies the model weights onto a USB device in the server cage, using the unwanted code.
11. The outsider follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
12. The outsider follows the cage admin through door D3 into the lobby before it closes (tailgating).
13. The outsider follows the cage admin through door D1 into the outside before it closes (tailgating).
14. The outsider leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D1: No door has a turnstile or airlock that stops one person following another through
- 'shift change' changes the normal rules (Guards swap posts; CCTV is not watched for about 15 minutes)
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'shift change' and 'fire alarm' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- Door D3: No door has a turnstile or airlock that stops one person following another through
- No one checks bags or devices when people leave

