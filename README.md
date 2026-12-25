# Half-scale V-tail UAV

A fixed-wing V-tail pusher UAV with a span of about 2.1 m. It is modelled in SolidCraft and designed for moulded carbon fibre skins over carbon plate ribs and 3D-printed frames and mounts.

![Three-quarter view](renders/clean/01_three_quarter_front.png)

> **Status: work in progress (25 December 2026).** The model is newer than the print files, see the note below. Nothing has been flown, and the current set of parts and moulds has not been test printed. Expect changes once the first moulds and layups are done.
>
> This page explains what the files are and how the aircraft goes together in general. **A full step-by-step build manual will come later.**

> **The model and the print files don't match at the moment.** The SolidCraft model was updated on 25 December 2026 with a nose 150 mm longer, carbon plate ribs, a lighter motor and a new battery tray. The files in `print-files/` and on the Releases page were made for the version before it. Don't mix the two, above all for the fuselage mould, front hatch, nose parts, ribs, ESC shelf and motor mount. The matching earlier model is [here](https://github.com/brendan779/half-scale-vtail-uav/blob/aab9dc08b640790174f04a7309b43c7aed4afc64/model/raven-0.1.sc).

**On this page:** [Where the 3MF files are](#where-the-3mf-files-are) · [Specifications](#specifications) · [What's in the repository](#whats-in-the-repository) · [Moulds](#moulds) · [Printed aircraft parts](#printed-aircraft-parts) · [Mould inserts and tools](#mould-inserts-and-tools) · [Launcher parts](#launcher-parts) · [How it goes together](#how-it-goes-together) · [CFD results](#cfd-results) · [Known gaps](#known-gaps)

## Where the 3MF files are

- **Moulds:** too big for this repository, so download them here: [wing moulds](https://github.com/brendan779/half-scale-vtail-uav/releases/download/v0.2/moulds-1-wings-P1S-PETG-CF.3mf) (75 MB) and [fuselage, tail and V-tail moulds](https://github.com/brendan779/half-scale-vtail-uav/releases/download/v0.2/moulds-2-fuselage-tail-vtail-P1S-PETG-CF.3mf) (98 MB).
- **Printed parts:** in each part's own folder under [`print-files/`](print-files), next to its `stl` folder. The tables below link to every folder.

## Specifications

| | |
|---|---|
| Span | about 2.08 m |
| Wing area used in the CFD | 0.391 m² |
| Expected flying weight | about 3 kg without wiring (estimate) |
| Skins | wet layup carbon, about 0.5 mm |
| Motor and propeller | Hobbywing SkyWalker 2820SL 550KV, APC 11x8, pusher |
| ESC | Hobbywing Skywalker 80A |
| Flight controller | iFlight BLITZ Wing H743 |
| Receiver | RadioMaster XR4 |
| Battery | Auline S70 Ultra 6S2P, 10000 mAh, 849 g |
| Camera | DJI O4 Pro in the nose |
| Other sensors | TFmini Plus distance sensor, GPS, airspeed |
| Launch | bungee catapult, motor off until clear of the rail |

## What's in the repository

| Folder | Contents |
|---|---|
| [`model/`](model) | The SolidCraft model: aircraft, moulds, inserts, launcher key and cradle, wiring |
| [`print-files/`](print-files) | All moulds and printed parts. STLs for each part, plus ready-sliced Bambu Studio plates (3MF) |
| [`launcher/`](launcher) | The catapult launcher as STEP |
| [`docs/`](docs) | [Wiring list](docs/wiring.md), CFD data and pictures |
| [`renders/`](renders) | Still images, clean and worn, and a small copy of the flyby film |
| [`early-half-scale/`](early-half-scale) | The first half-scale surfaces and the scripts that made them, kept for reference only |

**On the [Releases page](https://github.com/brendan779/half-scale-vtail-uav/releases):** the two sliced mould projects, the Fusion archive of the launcher and the full-quality film. They are too big to keep here.

[PRINT-LIST.md](print-files/PRINT-LIST.md) has the print time, filament and notes for every plate. **Read its notes for a part before printing it.** Plates are set up for a Bambu P1S with a 0.4 mm nozzle. With another printer, use the STLs.

## Moulds

These belong to the earlier model with the shorter nose.

Folder [`21-moulds-with-coating-allowance`](print-files/21-moulds-with-coating-allowance): 34 pieces, one per plate, about 199 hours and 11.3 kg of PETG-CF in total.

| Set | Pieces | What it forms |
|---|---|---|
| `wing-L-*`, `wing-R-*` | 8 per wing: top and bottom, each in 4 | Left and right wing skins. Piece 1 is the tip, 4 the root |
| `fuselage-L-*`, `fuselage-R-*` | 3 per side | The fuselage from the nose to the tail joint. Piece 1 is the rear, 3 the nose |
| `tail-side-L`, `tail-side-R`, `tail-top-front`, `tail-top-rear` | 4 | The tail body with the V-tail roots. The top lifts off, because the roots would lock a simple two-part mould |
| `vtail-L-*`, `vtail-R-*` | 4 per side: top and bottom, each in 2 | The V-tail fins. Piece 1 is the inner end |

![Tail body mould, taken apart](docs/images/tail-mould-exploded.png)

- **Coating allowance:** the faces that take carbon are cut 0.4 mm deeper, to leave room for primer or epoxy. The model itself is true size. If you don't build up about 0.4 mm, the part comes out slightly large.
- **Keep the coating off** the parting faces, rod grooves, hinge pockets, and bolt and pin holes, or the halves won't close.
- **Joining pieces:** 6 x 20 mm dowels line up the cut faces, which are then glued.
- **Fuselage mould:** 12 M10 x 200 mm bolts go through both halves, with 24 washers and 12 nuts. Six more dowels line the halves up.
- **Tail mould:** 16 M4 x 30 mm bolts and nuts, with dowels.
- **Good first print:** `vtail-L-top-2` is one of the smaller pieces. Use it to try the dowel fit and the coating before printing the rest.

## Printed aircraft parts

These belong to the earlier model. Several have since been replaced or redesigned.

PETG unless noted. Left and right parts are not interchangeable unless noted.

### Fuselage

| Folder | What it is and does |
|---|---|
| [`20-battery-box`](print-files/20-battery-box) | Battery box with three fuselage ribs built in, and the block the launch key screws into. The separate battery block sets the position of either pack size |
| [`11-fc-tray-and-plate`](print-files/11-fc-tray-and-plate) | A tray fixed in the fuselage, and a plate that carries the flight controller. The plate slides in and clicks, so no screws are needed inside |
| [`13-esc-shelf`](print-files/13-esc-shelf) | Shelf for the ESC and receiver, with fuselage rib 5 built in |
| [`26-fuselage-and-tail-ribs`](print-files/26-fuselage-and-tail-ribs) | Fuselage rib 4 on the rear wing spar, and the three ribs that join the tail body to the fuselage |
| [`9-nose-frame`](print-files/9-nose-frame) | One frame for the front hatch opening and the camera pod |
| [`7-front-hatch`](print-files/7-front-hatch) | Hinged front hatch with its lock, for the battery |
| [`6-rear-hatch`](print-files/6-rear-hatch) | Hinged rear hatch with its frame and lock, for the electronics and GPS |
| [`8-nose-pod`](print-files/8-nose-pod) | Camera mount with cooling duct, a plug for vacuum forming the clear fairing, and a printed fairing for checking fit |
| [`5-tof-sensor-mount`](print-files/5-tof-sensor-mount) | Belly mount for the TFmini Plus distance sensor |
| [`10-sma-mounts`](print-files/10-sma-mounts) | Front and rear seats for the receiver antenna connectors |
| [`14-motor-wire-inlet`](print-files/14-motor-wire-inlet) | Scoop that brings the motor wires in through the tail belly, and a template for marking its hole |
| [`27-motor-mounts`](print-files/27-motor-mounts) | Outer and inner motor plates. The PETG ones are for checking fit: cut flying ones from G10, carbon plate or aluminium |

### Wings

| Folder | What it is and does |
|---|---|
| [`22-wing-ribs`](print-files/22-wing-ribs) | Seven ribs per wing. They hold the carbon rods, and three of them hold the aileron hinges |
| [`24-aileron-hinges-and-horns`](print-files/24-aileron-hinges-and-horns) | Three hinge plates per aileron, and the sockets that hold the control horns |
| [`30-servo-covers`](print-files/30-servo-covers) | Aileron servo covers with posts the servos screw to. The V-tail servo hatch covers are here too |
| [`28-wing-tips`](print-files/28-wing-tips) | Lightweight wing tips, printed with low infill |
| [`31-ailerons`](print-files/31-ailerons) | The ailerons, each printed in two halves and joined with two 3 mm carbon rods. Whole shapes are included as STLs, for casting or a bigger printer |

### V-tail

| Folder | What it is and does |
|---|---|
| [`4-vtail-ribs-and-hinge-left`](print-files/4-vtail-ribs-and-hinge-left) | Four left ribs, and hinge plates for both sides. Its square hinge plugs belong to an earlier mould |
| [`23-vtail-ribs-right`](print-files/23-vtail-ribs-right) | Four right ribs |
| [`1-servo-hatch-left`](print-files/1-servo-hatch-left), [`2-servo-hatch-right`](print-files/2-servo-hatch-right) | Frame, servo brackets and horn socket for the servo in each fin |
| [`29-ruddervators`](print-files/29-ruddervators) | The V-tail control surfaces, printed whole. They could also be cast |

Treat the PETG hinge plates as fit checks as well. For flight, cut the same shape from 2 mm G10 or aluminium.

## Mould inserts and tools

These sit in the moulds during layup and are pulled out afterwards.

| Folder | What it is and does |
|---|---|
| [`15-diamond-hinge-plugs`](print-files/15-diamond-hinge-plugs) | Fill the hinge pockets, so the skins come out with hinge slots. Separate sets for the left wing, right wing and V-tail |
| [`3-servo-lead-slot-rods`](print-files/3-servo-lead-slot-rods) | Form the passage for the V-tail servo leads |
| [`25-aileron-lead-slot-rods`](print-files/25-aileron-lead-slot-rods) | Form the matching passages at the wing roots |

The carbon spars and rods also lie in the moulds as inserts, so their holes line up from one part to the next.

## Launcher parts

| Folder | What it is and does |
|---|---|
| [`19-launcher-parts`](print-files/19-launcher-parts) | The key that bolts to the belly, the cradle that bolts to the launcher carriage, and a small test block for trying the key's fit |

The plane hangs on to the carriage by the key and slides off forwards at the end of the rail. The fit is loose on purpose, so slight misalignment doesn't jam it. Print the key and test block before the 11-hour cradle.

The target launch speed is 48 km/h. The motor must stay off on the rail, because the propeller would hit it. The launcher has not been tested with this aircraft.

## How it goes together

This is an overview, not a procedure.

1. **Make the moulds.** Print the pieces, dowel and glue them together, then fill, sand, coat and polish the carbon faces. Apply release agent.
2. **Make a test piece.** A small flat or hatch-sized layup shows how thick the skins really cure. The frames and ribs assume 0.5 mm of skin and about 0.2 mm of glue.
3. **Lay up the skins.** Fit the hinge plugs, slot rods and carbon rods. Lay up each half in carbon and epoxy, cover with peel ply, vacuum bag it and let it cure at room temperature.
4. **Fit the insides.** While the halves are open, bond in the ribs, spars and any frames that won't pass through the openings later. Rods tie the fuselage ribs together, to keep their spacing as they go in.
5. **Close the halves.** Bond the two halves together in the closed mould, so the mould sets the shape.
6. **Cut the openings.** Raised outlines on the skin, 0.5 mm high, mark most of the hatches and sensor openings. Drill the belly for the launch key, using the key as the guide.
7. **Join the tail body.** Three 6x4 mm carbon tubes in the fuselage take 4 mm rods in the tail, which align and strengthen the joint. Fit the ESC shelf first, because it goes in through the open end.
8. **Fit wings, V-tail and control surfaces.** The surfaces turn on 4 mm carbon rods through the hinge plates. Fit the servos, linkages, covers and wing tips.
9. **Fit the electronics.** Everything goes in through the front and rear hatches. See the [wiring list](docs/wiring.md).
10. **Check before flying.** Weigh it, set the balance point, check control directions and throws, and do ground and range tests.

![Battery box and ribs in the fuselage](docs/images/battery-box-preview.png)

**Main carbon rods**

| Where | Sizes |
|---|---|
| Wing | 10 mm and 12 mm spars through the fuselage, plus 8 mm and 4 mm rods |
| V-tail | 8 mm, 6 mm and 4 mm |
| Hinges | 4 mm |
| Aileron joints | two 3 x 40 mm in each |
| Fuselage ribs | three 3 mm |
| Tail joint | three 6x4 mm tubes with 4 mm rods |

**Safety:** carbon dust is harmful and conducts electricity. Wear a respirator, gloves and eye protection when cutting or sanding it, keep it away from electronics, and work with epoxy in fresh air. Take the propeller off for any bench test.

## CFD results

These runs used the earlier shape, before the nose was made 150 mm longer.

Two angle sweeps were run in FoamPilot on 24 December 2026, to find out why the design wanted to push its nose down at speed. They led to the V-tail being turned 4.5° nose-down. The wing root was already at 2.06° nose-up in both.

![Lift and pitching moment against angle](docs/images/cfd-lift-and-moment.png)

| Fuselage angle | Lift, V-tail 4.5° down | Moment, V-tail 4.5° down | Lift, V-tail 0° | Moment, V-tail 0° |
|---|---|---|---|---|
| −6° | −0.126 * | +0.055 * | −0.084 | −0.004 |
| −4° | 0.055 | +0.028 | 0.098 | −0.041 |
| −2° | 0.238 | +0.010 | 0.282 | −0.064 |
| 0° | 0.423 | −0.006 | 0.468 | −0.084 |
| 2° | 0.603 | −0.021 | 0.646 | −0.101 |
| 4° | 0.766 | −0.034 | 0.806 | −0.116 |

Values are coefficients. Positive moment pushes the nose up. \* This run had not fully settled: its lift still wobbled by about 3%. The same numbers are in [cfd-70kmh.csv](docs/cfd-70kmh.csv).

**What they show for the current design**

- **It balances by itself** at about −0.7°, with a lift coefficient of about 0.36. That is about 62 km/h at 2.5 kg and 68 km/h at 3 kg.
- **It is stable in pitch**, with a margin of about 9% of the wing chord.
- **Before the change** it was pushed nose-down at every angle tested.

**Speed for level flight, worked out from the lift**

| Fuselage angle | 2.5 kg | 3 kg |
|---|---|---|
| 0° | 57 km/h | 62 km/h |
| 2° | 48 km/h | 52 km/h |
| 4° | 42 km/h | 46 km/h |

Stall was not simulated. A rough estimate is 34 to 37 km/h at 2.5 kg and 37 to 41 km/h at 3 kg, assuming a typical maximum lift coefficient of 1.0 to 1.2.

**Setup and limits**

| | |
|---|---|
| Speed | 70 km/h |
| Mesh | draft quality, about 0.74 million cells |
| Reference | area 0.391 m², chord 0.188 m, span 2.08 m |
| Moments taken about | 353 mm behind the nose tip, an assumed balance point |
| Left out | propeller, motor, camera pod, antennas and linkages. Control surface gaps are closed |

- **No drag or flight time is given on purpose.** In a check against a known wing, this setup got lift within about 3% up to 4°, but read drag 1.8 to 3.3 times too high.
- If the real balance point moves, the trim and stability figures move with it.
- These are simulations of the shape only. They have not been compared with a wind tunnel or a flight.

## About the SolidCraft file

`model/raven-0.1.sc` is a copy of the working model of 25 December 2026, with the imported supplier models taken out. The aircraft's own parts are unchanged: all 528 remaining bodies were compared with the working model and match. Some steps that picked a supplier model use a simple substitute:

- A plain stand-in block replaces the servo that cut the first aileron servo cover.
- One sketch (Sketch20) sits on a fixed plane and keeps a flat traced outline of that servo.

The flight controller, ESC, receiver, motor and battery are simplified stand-ins drawn for this project. The label pictures on the battery are left out. Five early features (Wing L loft, Wing R mirror, SurfaceLoft3, Stitch4 and Remove11) show errors when the file opens. The working model has the same errors, and they don't affect the finished parts.

**Main changes since the version of 24 December**

- The nose is 150 mm longer ahead of the wing, to help balance the tail. The front hatch is longer to match.
- The wing, V-tail, fuselage and tail ribs are carbon plate, 1 mm thick except for one 2 mm fuselage rib.
- The motor is smaller and sits recessed in the tail.
- The battery sits on a plate that clicks into a tray, so it can be moved to adjust the balance.

## Known gaps

- **Fit is unproven.** Clearances, latches, hinges and dowel holes come from the model, not from test prints.
- **Balance point:** the 353 mm used in the CFD is an assumption, measured from the earlier, shorter nose. The real weight and balance are not known yet.
- **Antennas:** the antenna mounts assume 2.4 GHz stick antennas on SMA connectors.
- **Renders** were made before the latest changes, so details such as the V-tail angle and belly differ from the model.
- **Launcher:** `launcher/Launcher.step` is the original launcher and may contain leftover parts from an earlier project. The new cradle is in the SolidCraft model and folder 19.

## Origin and licence

The outer shape was recreated at half scale from an existing reference aircraft model. That model is not included, and its ownership has not been confirmed. No licence is granted for now. See [CREDITS.md](CREDITS.md).
