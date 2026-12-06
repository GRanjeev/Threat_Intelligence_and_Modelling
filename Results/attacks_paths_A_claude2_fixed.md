# Possible attack paths in paths_A_claude2_fixed

2 of 2 paths fit the blueprint's rules. Fitting the rules does not prove an attack is realistic; check each one by hand.

Sorted with the attacks that need the fewest people turned (bribed, pressured or tricked) first.

## A3: Leaver's uncancelled network login plus USB implant on upgrade night

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): personnel, physical, machine, network
- RAND category (AI's guess): Compromising existing credentials

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The leaver ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The leaver ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The leaver ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The leaver ml engineer follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
8. The leaver ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
9. The leaver ml engineer reaches the network switch in the data hall using network login.
10. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- A leaver's network login is never cancelled; only the badge is (C8)
- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

## A13: Current ML engineer plants USB in cage, misuses network switch on upgrade night

- People who must be turned: 0
- Special times used: network upgrade
- Special times overlap: no
- SL5 areas (AI's label): network, personnel, physical, machine
- RAND category (AI's guess): Nontrivial access to data or network

**What happens**

1. The cage admin goes from the outside to the lobby through door D1, using staff badge.
2. The cage admin goes from the lobby to the data hall through door D3, using pin, staff badge.
3. The ml engineer goes from the outside to the lobby through door D1, using staff badge.
4. The ml engineer goes from the lobby to the data hall through door D3, using pin, staff badge.
5. The ml engineer follows the cage admin and the cage admin through door D5 into the server cage before it closes (tailgating).
6. The ml engineer plugs a device into a server in the server cage. It is logged but not blocked, so it can run unwanted code.
7. The ml engineer follows the cage admin and the cage admin through door D5 into the data hall before it closes (tailgating).
8. The ml engineer waits for 'network upgrade': Network alerts are muted for the planned upgrade night.
9. The ml engineer reaches the network switch in the data hall using network login.
10. The unwanted code copies the model weights out of the building during 'network upgrade'.

**Weak points it relies on**

- Door D5: No door has a turnstile or airlock that stops one person following another through
- USB devices are logged, not blocked, and no one reads the log (C6)
- 'network upgrade' changes the normal rules (Network alerts are muted for the planned upgrade night)
- Large outbound copies are blocked, except when alerts are muted on upgrade night

