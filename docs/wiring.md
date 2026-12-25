# Raven-0.1 wiring list

Updated 25 Dec 2026 for the longer nose and the 2820SL motor. In SolidCraft the wires are in the component "Wiring and receiver antennas". This is a plan: nothing has been wired or powered up yet.

![Wiring layout](images/wiring-layout.png)

The picture shows the earlier, shorter nose and motor. The routes behind the wing are the same.

"Run" is the length along the modelled wire. "Cut" adds slack for soldering and for sliding the FC plate out. Check each one with string before cutting. Pin order comes from the iFlight diagram, so check it against the real board.

## Power

| Wire | From | To | Size | Run | Cut |
|---|---|---|---|---|---|
| Battery + and - | XT60 at the battery | FC power board, front pads VBAT+ and VBAT- | 12 AWG | 49 mm | measure: the battery slides to set the balance |
| ESC power + and - | ESC battery wires | FC power board, rear pads ESC+ (x 9) and ESC- (x -9) | ESC's own wires | 12 mm past the ESC wires | trim to fit |
| Motor, 3 wires | ESC motor wires | Motor, inside the tail and over the motor ring | 14 AWG, up to 3.5 mm outside | about 310 mm | measure: the motor's own leads are 110 mm, so extend them |

- Fit a capacitor of at least 50 V, 470 uF across the battery pads, as iFlight asks.
- iFlight rates the FC power board at 100 A continuous, so the 80 A ESC can feed through it.
- Disconnect the red wire in the ESC throttle lead. The FC already powers the servo rail, and two supplies should not be joined.
- Swap any two motor wires if the motor turns the wrong way.

## Servo rail

| Output | Lead | Run inside the fuselage | Notes |
|---|---|---|---|
| S1 | ESC throttle (signal and ground only) | 64 mm | |
| S3 | Left aileron | 118 mm | plus about 505 mm out to the servo |
| S5 | Left ruddervator | 486 mm | |
| S7 | Right ruddervator | 482 mm | |
| S9 | Right aileron | 116 mm | plus about 505 mm out to the servo |

- Outputs 1-2 share one timer, so the motor signal stays separate from the servos (3-6 and 7-10).
- Put the aileron connectors at the wing root so the wings can come off.
- Set the servo voltage jumper to suit the servos before plugging them in.

## Signal

| Lead | FC port | Pins | Run | Cut |
|---|---|---|---|---|
| RadioMaster XR4 | 4-pin receiver plug, UART2 | T2 to RX, R2 to TX, 5V, GND | 139 mm | 180 mm |
| GPS and compass | 6-pin plug, UART4 | T4 to RX, R4 to TX, CL1, DA1, 5V, GND | 288 mm | 350 mm |
| TFmini Plus | UART6 pads | T6 to RX, R6 to TX, 5V, GND | 279 mm | 330 mm |
| Airspeed board | 4-pin airspeed plug | CL2, DA2, 5V, GND | about 450 mm | 500 mm |
| DJI O4 Pro | 9-pin VTX plug, UART1 | BAT or 9 V, GND, T1, R1 (check DJI's voltage range) | about 495 mm | 550 mm |

## Receiver antennas

| Lead | Run | Buy |
|---|---|---|
| Rear | 105 mm | IPEX to SMA pigtail, 150 mm |
| Front | 170 mm | IPEX to SMA pigtail, 200 to 250 mm |

- The stick antennas are 2.4 GHz, so they do not cover the XR4's 900 MHz band.
- Match SMA with SMA, or RP-SMA with RP-SMA. Check that the IPEX size fits the receiver.
- Tilt one stick well away from the other, so they do not both point the same way.
- Never power the receiver without its antennas, because it transmits telemetry.

## Routing rules

- Left side: GPS, airspeed, left ruddervator. Right side: DJI, TFmini, receiver, right ruddervator.
- Tie the wires to the rib edges and rods. Nothing is held by the model itself.
- Leave a loop in the GPS lead beside the rear hatch hinge, so the hatch can open.
- Keep the airspeed lead low where it crosses in front of the battery. It must stay below the battery as it lifts out.
- Keep the motor wires clear of the hand-cut cooling slot, because cut carbon is sharp and conducts.
- Fix the motor wires so they cannot reach the spinning part of the motor or the propeller.
