# Possible attack paths in paths_A_grok3_fixed

3 of 3 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A3: Tailgate behind visitor, fire alarm and repair visit overlap

- People who must be turned: 0
- Special times used: fire alarm;repair visit
- Special times overlap: yes
- SL5 areas (AI's label): physical, machine
- RAND category (AI's guess): Undermining the access control system

**What happens**

1. The outsider follows the visitor through door D1 into the lobby before it closes (tailgating).
2. The outsider waits for 'fire alarm': Doors open so people can get out.
3. The outsider waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. Now happening at the same time: fire alarm + repair visit.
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
- 'fire alarm' changes the normal rules (Doors open so people can get out)
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- 'fire alarm' and 'repair visit' happen at the same time. Nothing stops two special times from happening at the same time
- Door D3 is left unlocked during 'fire alarm'
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A9: Vendor engineer slips escort via tailgate during repair visit

- People who must be turned: 0
- Special times used: repair visit
- Special times overlap: no
- SL5 areas (AI's label): supply_chain, physical, machine
- RAND category (AI's guess): Supply chain attacks

**What happens**

1. The repair engineer goes from the outside to the lobby through door D1, using visitor pass.
2. The repair engineer follows the ml engineer through door D3 into the data hall before it closes (tailgating).
3. The repair engineer waits for 'repair visit': Cage door kept open while the vendor's engineer replaces a server.
4. The repair engineer goes from the data hall to the server cage through door D5, which is unlocked because of 'repair visit'.
5. The repair engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
6. The repair engineer copies the model weights onto a USB device in the server cage, using the unwanted code.
7. The repair engineer goes from the server cage to the data hall through door D5, which is unlocked because of 'repair visit'.
8. The repair engineer follows the ml engineer through door D3 into the lobby before it closes (tailgating).
9. The repair engineer goes from the lobby to the outside through door D1, using visitor pass.
10. The repair engineer leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- Door D3: No door has a turnstile or airlock that stops one person following another through
- 'repair visit' changes the normal rules (Cage door kept open while the vendor's engineer replaces a server)
- Door D5 is left unlocked during 'repair visit'
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

## A13: Rogue cage admin with accomplice copies to USB

- People who must be turned: 1
- Special times used: none
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine
- RAND category (AI's guess): Insider threat

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The cage admin goes from the data hall to the server cage through door D5, using cage badge, together with the maintenance worker.
4. The cage admin plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
5. The cage admin copies the model weights onto a USB device in the server cage, using an admin login.
6. The cage admin goes from the server cage to the data hall through door D5, using cage badge, together with the maintenance worker.
7. The cage admin goes from the data hall to the lobby through door D3, using pin, staff badge.
8. The cage admin goes from the lobby to the outside through door D1, using staff badge.
9. The cage admin leaves the building carrying the USB device with the weights.

**Weak points it relies on**

- The two-person rule at door D5 is met by people working together
- USB devices are logged, not blocked, and no one reads the log (C6)
- No one checks bags or devices when people leave

