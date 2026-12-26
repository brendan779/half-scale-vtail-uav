# ⚠️ DO NOT OPEN THE MODEL IN SOLIDCRAFT ABOVE VERSION 0.68

> **Use SolidCraft 0.68.0.** Newer versions rebuild this model wrongly: in 0.72.0, 103 features failed instead of the 6 known ones. If you do open it in a newer version, **don't save it**.

# Half-scale V-tail UAV

A fixed-wing V-tail pusher UAV with a span of about 2.1 m. It is modelled in SolidCraft, with moulded carbon fibre skins over carbon plate ribs and light 3D-printed parts. It launches from a bungee catapult and carries a nose camera.

![The current model](docs/images/current-model.png)

*The model on 25 December 2026. The ribs and trays inside have changed since: see [Carbon plate parts](#carbon-plate-parts). Some skins are drawn see-through or left out, to show the inside.*

> **Status: work in progress.** Nothing has been flown. A few earlier parts have been printed, but this set of parts and moulds has not been built or tested together. Expect changes once the first moulds and layups are done.
>
> The model, print files and carbon cutting files here all match each other. This page explains what the files are and how the aircraft goes together in general. A step-by-step [build manual](build-manual) has been started and is **a work in progress**.

**On this page:** [Start here](#start-here) · [Specifications](#specifications) · [What's in the repository](#whats-in-the-repository) · [Moulds](#moulds) · [Carbon plate parts](#carbon-plate-parts) · [Printed parts](#printed-parts) · [Mould inserts](#mould-inserts) · [Launcher and practice dummy](#launcher-and-practice-dummy) · [How it goes together](#how-it-goes-together) · [Build manual](build-manual) · [CFD results](#cfd-results) · [Known gaps](#known-gaps)

## Start here

| You want to | Go to |
|---|---|
| Look at or change the design | [`model/raven-0.1.sc`](model), in **SolidCraft 0.68.0, not newer** |
| Print the moulds | [`MOULDS-CURRENT`](print-files/MOULDS-CURRENT), and see the [two fuselage options](#moulds) first |
| Cut the carbon cloth | [`44-carbon-cloth-patterns`](print-files/44-carbon-cloth-patterns): full-size PDF and DXF patterns |
| Print the aircraft parts | [`print-files/`](print-files), and read [PRINT-LIST.md](print-files/PRINT-LIST.md) first |
| Have the carbon plate cut | [`40-carbon-cutting-by-thickness`](print-files/40-carbon-cutting-by-thickness): one DXF for 1 mm plate and one for 2 mm |
| Try the plate parts in plastic first | [`printed prototypes`](print-files/40-carbon-cutting-by-thickness/printed%20prototypes) |
| Build it | [`build-manual/`](build-manual) (**work in progress**) |
| Wire it up | [Wiring list](docs/wiring.md) |

**Skip [`deprecated/`](deprecated).** It holds out-of-date models and print files, kept for reference only.

Each print folder holds a ready-sliced Bambu Studio project (3MF) and an `stl` folder with the single parts.

## Specifications

| | |
|---|---|
| Span | about 2.08 m |
| Wing area used in the CFD | 0.391 m² |
| Expected flying weight | about 3 kg without wiring (estimate, nothing weighed yet) |
| Skins | wet layup carbon, about 0.5 mm |
| Ribs | carbon plate, 1 mm, with one fuselage rib in 2 mm |
| Motor and propeller | Hobbywing SkyWalker 2820SL 550KV, APC 11x8 pusher |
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
| [`model/`](model) | The SolidCraft model: aircraft, moulds, inserts, launch key and cradle, wiring. **SolidCraft 0.68.0 only** |
| [`build-manual/`](build-manual) | **Work in progress:** one document per moulded part, plus final assembly |
| [`print-files/`](print-files) | Current moulds, printed parts, carbon cutting files and cloth patterns |
| [`launcher/`](launcher) | The catapult launcher as STEP |
| [`docs/`](docs) | [Wiring list](docs/wiring.md), CFD data and pictures |
| [`renders/`](renders) | Still images and a small copy of the flyby film, made before the latest changes |
| [`deprecated/`](deprecated) | **Out of date, don't build from it:** earlier models, replaced moulds and print files |

The [Releases page](https://github.com/brendan779/half-scale-vtail-uav/releases) has the Fusion archive of the launcher and the full-quality film. **The mould projects in release v0.2 are for an earlier, shorter nose.** Use the ones in `print-files/` instead.

Plates are set up for a Bambu P1S with a 0.4 mm nozzle. With another printer, use the STLs. Folder numbers have gaps because replaced parts are in [`deprecated/`](deprecated).

## Moulds

The wing and V-tail moulds are the same either way. **For the fuselage, print one option, not both:**

| Fuselage option | Pieces | Print time | Filament |
|---|---|---|---|
| **Top and bottom halves**, nose to motor end in one, with seats for stiffening tubes: [`43`](print-files/43-fuselage-alt-mould-top-bottom). The build manual follows this one | 10 | about 50.5 h | about 2.2 kg HT-PLA-GF |
| **Left and right halves**, plus a separate tail body mould: [`MOULDS-CURRENT`](print-files/MOULDS-CURRENT) | 12 | about 87 h | about 5.1 kg PETG-CF |

Neither has been test printed as a set. The top and bottom mould was made as meshes, so it isn't in the SolidCraft model.

### In MOULDS-CURRENT

36 pieces, one per plate: about 211 hours and 12 kg of PETG-CF if you print them all.

| Project | Pieces | What it forms |
|---|---|---|
| `wing-mould-L`, `wing-mould-R` | 8 per wing | Wing skins, top and bottom, each in 4. Piece 1 is the tip, 4 the root |
| `vtail-moulds-L-and-R` | 4 per fin | V-tail skins, top and bottom, each in 2. Piece 1 is the inner end |
| `tail-mould` | 4 | Tail body with the V-tail roots. The top lifts off, because the roots would lock a simple two-part mould |
| `fuselage-mould-L`, `fuselage-mould-R` | 4 per side | Fuselage from the nose to the tail joint. Piece 1 is the rear, 4 the nose |

![Tail body mould, taken apart](docs/images/tail-mould-exploded.png)

- **Coating allowance** (both options): the faces that take carbon are cut 0.4 mm deeper, to leave room for primer or epoxy. If you don't build up about 0.4 mm, the part comes out slightly large.
- **Keep the coating off** the parting faces, rod grooves, hinge pockets, and bolt and pin holes, or the halves won't close.
- **Joining pieces:** 6 x 20 mm dowels line up the cut faces, which are then glued.
- **Left/right fuselage mould:** 16 M10 x 200 mm bolts and nuts with 32 washers, and 8 dowels to line the halves up.
- **Tail mould:** 16 M4 x 30 mm bolts and nuts, with 6 mm pins.
- **Good first print:** `vtail-L-top-2` is one of the smaller pieces. Use it to try the dowel fit and the coating.

## Carbon plate parts

![Carbon plate parts nested on two sheets](docs/images/carbon-plate-parts.png)

| File | Parts | Sheet area used |
|---|---|---|
| [`carbon-1mm-all-parts.dxf`](print-files/40-carbon-cutting-by-thickness) | 34: all wing and V-tail ribs, fuselage ribs 1, 2, 4 and 5, the joint rib and rib C, and the battery and FC trays | 489 x 331 mm |
| [`carbon-2mm-all-parts.dxf`](print-files/40-carbon-cutting-by-thickness) | 12: fuselage rib 3, the motor plate and 10 hinge plates | 137 x 93 mm |

- The drawings are 1:1 in millimetres and include every quantity. The outlines have no allowance for the cutter's width.
- Some rod holes are oval on purpose, because those spars cross the ribs at an angle.
- Single files are in folders [`37`](print-files/37-motor-mount-2820sl), [`38`](print-files/38-carbon-ribs) and [`39`](print-files/39-carbon-wing-and-vtail-ribs), and the trays in [`45`](print-files/45-carbon-battery-and-fc-trays), under `cut`.
- **Before ordering,** measure your motor, and test the fit with the [printed prototypes](print-files/40-carbon-cutting-by-thickness/printed%20prototypes): all 46 parts at their real thickness, set up in both PET-CF and PETG-CF. They are for checking fit, not for flying.

### One-piece rib frame

All seven fuselage ribs hang on five 3 mm solid carbon rods and go into the skin as one frame. It carries on into the tail, so the earlier joining tubes and third joint rib are gone. **All the fuselage ribs changed on 26 December:** don't mix them with older ones.

![Rib frame from above and from the side](build-manual/images/rib-frame-layout.png)

### Carbon battery and FC trays

These are now the standard trays. The printed ones in folders 11 and 33 still fit the same ribs, but don't mix parts of the two.

![Carbon battery and FC trays](build-manual/images/carbon-trays.png)

## Printed parts

Parts that fly are printed with 1 wall and 8% infill to save weight. They are PETG unless noted. Left and right parts are not interchangeable unless noted.

### Fuselage

| Folder | What it is and does |
|---|---|
| [`45-carbon-battery-and-fc-trays`](print-files/45-carbon-battery-and-fc-trays) | **Standard.** Hooks, latches, standoffs, rails and shims for the carbon battery and FC trays |
| [`33-battery-tray-and-plate`](print-files/33-battery-tray-and-plate) | *Printed alternative to 45.* A tray glued into the ribs, and a light plate that carries the battery. The plate clicks in at several positions to set the balance, and two finger tabs release it |
| [`38-carbon-ribs`](print-files/38-carbon-ribs) | Small blocks and collars that join the ribs to the spars and the five rods, the airspeed board mount, and the block the launch key screws into |
| [`11-fc-tray-and-plate`](print-files/11-fc-tray-and-plate) | *Printed alternative to 45.* A fixed tray, and a plate that carries the flight controller. The plate slides in and clicks, so no screws are needed inside |
| [`13-esc-shelf`](print-files/13-esc-shelf) | Tray for the ESC and receiver, in foamed ASA |
| [`35-front-hatch-stretched`](print-files/35-front-hatch-stretched) | Front hatch for the battery: foamed ASA cover, with PETG frame, hinge and lock |
| [`6-rear-hatch`](print-files/6-rear-hatch) | Rear hatch for the electronics and GPS, made the same way |
| [`36-nose-pod-stretched`](print-files/36-nose-pod-stretched) | Camera mount with cooling duct and backing ring, a plug for vacuum forming the clear fairing, and a printed fairing for checking fit |
| [`5-tof-sensor-mount`](print-files/5-tof-sensor-mount) | Belly mount for the TFmini Plus, in foamed ASA. Friction holds the sensor |
| [`10-sma-mounts`](print-files/10-sma-mounts) | Front and rear seats for the receiver antenna connectors |
| [`41-aerial-fairings`](print-files/41-aerial-fairings) | Streamlined sleeves for the two upright receiver aerials, in foamed ASA. The bore is a guess until the real aerials are measured |
| [`37-motor-mount-2820sl`](print-files/37-motor-mount-2820sl) | ASA ring glued inside the tail, which takes the carbon motor plate, and end blocks for the ruddervator hinge rods |

### Wings and V-tail

| Folder | What it is and does |
|---|---|
| [`39-carbon-wing-and-vtail-ribs`](print-files/39-carbon-wing-and-vtail-ribs) | Ten housings, glued to the ribs, that hold the carbon hinge plates |
| [`31-ailerons`](print-files/31-ailerons) | The ailerons, each in two halves joined with two 3 mm carbon rods. Whole shapes are included as STLs, for casting or a bigger printer |
| [`29-ruddervators`](print-files/29-ruddervators) | The V-tail control surfaces, printed whole. They could also be cast |
| [`28-wing-tips`](print-files/28-wing-tips) | Wing tips |
| [`42-tail-fins`](print-files/42-tail-fins) | *Optional.* Two fins glued under the V-tail for more yaw stability, in foamed PLA or ASA. Not test flown |
| [`30-servo-covers`](print-files/30-servo-covers) | Aileron servo covers with posts the servos screw to, and the V-tail servo hatch covers |
| [`24-aileron-hinges-and-horns`](print-files/24-aileron-hinges-and-horns) | Sockets for the aileron control horns |
| [`1-servo-hatch-left`](print-files/1-servo-hatch-left), [`2-servo-hatch-right`](print-files/2-servo-hatch-right) | Frame, servo brackets and horn socket for the servo in each fin |

## Mould inserts

These sit in the moulds during layup and are pulled out afterwards.

| Folder | What it is and does |
|---|---|
| [`15-diamond-hinge-plugs`](print-files/15-diamond-hinge-plugs) | Fill the hinge pockets, so the skins come out with hinge slots. Separate sets for the left wing, right wing and V-tail |
| [`3-servo-lead-slot-rods`](print-files/3-servo-lead-slot-rods) | Form the passage for the V-tail servo leads |
| [`25-aileron-lead-slot-rods`](print-files/25-aileron-lead-slot-rods) | Form the matching passages at the wing roots |

The carbon spars and rods also lie in the moulds as inserts, so their holes line up from one part to the next.

## Launcher and practice dummy

| Folder | What it is and does |
|---|---|
| [`19-launcher-parts`](print-files/19-launcher-parts) | The key that bolts to the belly, the cradle that bolts to the launcher carriage, and a small test block for trying the key's fit |
| [`32-practice-dummy`](print-files/32-practice-dummy) | A heavy stand-in for the fuselage, for practising launches before risking the aircraft |

The plane hangs on to the carriage by the key and slides off forwards at the end of the rail. The fit is loose on purpose, so slight misalignment doesn't jam it. Print the key and test block before the 11-hour cradle.

**The motor must stay off on the rail,** because the propeller would hit it. The launcher was planned around 48 km/h. The newer CFD suggests about 49 to 51 km/h at 3 kg, so it still needs resizing. It has not been tested with this aircraft, and the 1-wall key and launch block need a pull test first.

## How it goes together

This is an overview, not a procedure. The [build manual](build-manual) has the steps written so far.

1. **Make the moulds.** Print the pieces, dowel and glue them together, then fill, sand, coat and polish the carbon faces. Apply release agent.
2. **Make a test piece.** A small layup shows how thick the skins really cure. The frames and ribs assume 0.5 mm of skin and about 0.2 mm of glue.
3. **Lay up the skins.** Fit the hinge plugs, slot rods and carbon rods. Lay up each half in carbon and epoxy, cover with peel ply, vacuum bag it and let it cure at room temperature.
4. **Fit the insides.** While the halves are open, bond in the rib frame, battery tray, FC tray and any frames that won't pass through the openings later. Try it all dry first.
5. **Close the halves.** Bond the two halves together in the closed mould, so the mould sets the shape.
6. **Cut the openings.** Raised outlines on the skin, 0.5 mm high, mark most of the hatches and sensor openings. Drill the belly for the launch key, using the key as the guide.
7. **Fit the motor ring.** Glue it in from the front of the tail body, before the V-tail rods and ribs. Cut an 8 x 32 mm cooling slot in the tail belly by hand, 40 to 72 mm in from the rear end.
8. **Join the tail body,** only if you used the separate tail body mould. The rib frame carries on into the tail and ties the two together.
9. **Fit wings, V-tail and control surfaces.** The wings are bonded on for good: glue the two 965.5 mm spars into the fuselage, using both wings dry to line them up, then bond both wings at once. The surfaces turn on 4 mm carbon rods through the hinge plates. Fit the servos, linkages, covers and wing tips.
10. **Fit the electronics.** Everything goes in through the front and rear hatches, and the motor from the open tail end. See the [wiring list](docs/wiring.md).
11. **Check before flying.** Weigh it, slide the battery to set the balance point, check control directions and throws, and do ground and range tests.

**Main carbon rods and tubes**

The spars are drawn as tubes with 1 mm walls.

| Where | Sizes |
|---|---|
| Wing | 12 mm and 10 mm spars through the fuselage, plus 8 mm and 4 mm |
| V-tail | 8 mm, 6 mm and 4 mm |
| Control surface hinges | 4 mm |
| Aileron joints | two 3 x 40 mm rods in each |
| Fuselage rib frame | 3 mm solid rods: two 755 mm, two 308 mm and one 382 mm. Four 1 m lengths are enough |
| Top/bottom fuselage mould | four 16 mm tubes, 1 m long, glued to the mould |

**Safety:** carbon dust is harmful and conducts electricity. Wear a respirator, gloves and eye protection when cutting or sanding it, keep it away from electronics, and work with epoxy in fresh air. Take the propeller off for any bench test.

## CFD results

These runs are for the current shape with the longer nose, made in FoamPilot on 25 December 2026.

![Lift and pitching moment against angle](docs/images/cfd-long-nose.png)

| Fuselage angle | Lift | Moment | Level flight at 3 kg |
|---|---|---|---|
| −4° | 0.055 | +0.020 | |
| −2° | 0.238 | +0.006 | |
| 0° | 0.422 | −0.006 | 61 km/h |
| 2° | 0.601 | −0.016 | 51 km/h |
| 4° | 0.766 | −0.025 | 46 km/h |
| 6° | 0.901 | −0.032 | 42 km/h |
| 8° | 0.957 | −0.040 | |
| 10° * | 0.979 | −0.076 | |
| 12° * | 1.005 | −0.110 | |
| 14° | 1.026 | −0.144 | |

Lift and moment are coefficients. Positive moment pushes the nose up. \* These runs had not fully settled. All the numbers are in [cfd-long-nose-70kmh.csv](docs/cfd-long-nose-70kmh.csv).

**What they show**

- **Stall:** lift starts to flatten at about 8°, without a sudden drop. That puts the stall at about 40 to 41 km/h at 3 kg.
- **Balance:** it settles by itself at about −1°, or roughly 69 km/h at 3 kg.
- **Pitch:** stable, with a margin of about 6% of the wing chord at the balance point used.
- **Yaw:** stable, but weakly. Expect some tail wagging.
- **Balance point to aim for:** about 496 to 505 mm behind the nose tip.

**Setup and limits**

| | |
|---|---|
| Speed | 70 km/h |
| Mesh | draft quality |
| Reference | area 0.391 m², chord 0.188 m, span 2.08 m |
| Moments taken about | 503 mm behind the nose tip |
| Left out | propeller, motor, camera pod, antennas and linkages. Control surface gaps are closed |

- **No drag or flight time is given on purpose.** In a check against a known wing, this setup got lift within about 3% up to 4°, but read drag 1.8 to 3.3 times too high.
- These are simulations of the shape only. They have not been compared with a wind tunnel or a flight.

**Why the V-tail is turned 4.5° nose-down:** an [earlier pair of sweeps](docs/images/cfd-lift-and-moment.png) with the shorter nose showed the original tail angle pushing the nose down at every angle tested. Those numbers are in [cfd-70kmh.csv](docs/cfd-70kmh.csv).

## Known gaps

- **Fit is unproven.** Clearances, latches, hinges and dowel holes come from the model, not from a finished build.
- **Weight and balance** are estimates until the parts are weighed.
- **Motor cooling** through the hand-cut slot is untested.
- **Launch speed:** the catapult has to be resized, see above.
- **Antennas:** the mounts assume 2.4 GHz stick antennas on SMA connectors.
- **Renders and film** show the earlier, shorter nose.
- **Launcher:** `launcher/Launcher.step` is the original launcher and may contain leftover parts from an earlier project. The new cradle is in the model and folder 19.

## About the SolidCraft file

**Open it in SolidCraft 0.68.0, not a newer version.** It takes several minutes to rebuild.

`model/raven-0.1.sc` is a copy of the working model of 26 December 2026, with other people's models of bought parts taken out. [CREDITS.md](CREDITS.md) says where to find them. The remaining 546 bodies were compared with the working model and match.

- **Browser tree:** the bodies are grouped by part (fuselage, wings, V-tail, moulds). Bodies that only helped make other parts are hidden in "Construction helpers".
- **Both tray sets are in the model:** the carbon ones show, and the printed ones are hidden.
- **Stand-ins:** the flight controller, ESC, receiver, motor and battery are simplified shapes drawn for this project. A plain block replaces the servo that cut the first aileron servo cover, and Sketch20 keeps a flat outline of that servo.
- **Errors on opening:** five early features (Wing L loft, Wing R mirror, SurfaceLoft3, Stitch4 and Remove11) show errors. The working model has the same ones, and they don't affect the finished parts.
- **Earlier versions** are in [`deprecated/model`](deprecated/model).

## Origin and licence

The outer shape was recreated at half scale from an existing reference aircraft model. That model is not included, and its ownership has not been confirmed. No licence is granted for now. See [CREDITS.md](CREDITS.md).
