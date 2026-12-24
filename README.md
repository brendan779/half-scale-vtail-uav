# Half-scale V-tail UAV

A fixed-wing V-tail pusher UAV with a span of about 2.1 m, modelled in SolidCraft for moulded carbon fibre skins and 3D-printed parts.

![Three-quarter view](renders/clean/01_three_quarter_front.png)

**Status:** work in progress. Nothing has been flown, and the print plates have not been test printed as a set.

## What's here

| Folder | Contents |
|---|---|
| `model/` | The SolidCraft model: aircraft, hatches, servo linkages, nose pod, ribs and moulds. Bought parts (motor, propeller, servos, camera, sensors) are left out |
| `print-files/` | Bambu Studio plates (3MF) and STLs, listed in [PRINT-LIST.md](print-files/PRINT-LIST.md) |
| `launcher/` | Catapult launcher as STEP. Not yet adapted to this aircraft, and may contain leftover parts from an earlier project |
| `renders/` | Still images, clean and worn, and a small copy of the flyby film |
| `early-half-scale/` | First half-scale surfaces and the scripts that made them, kept for reference |

Files too big for the repository are on the Releases page: the Fusion archive of the launcher and the full-quality film.

## How it is meant to be built

- **Skins:** wet layup carbon, vacuum bagged, about 0.5 mm thick. Halves are cured separately, then bonded with ribs and spars inside.
- **Moulds:** 3D printed first, CNC machined later.
- **Printed parts:** hatches, frames, wingtips, ruddervators and mounts.
- **Raised outlines** on the skins, 0.5 mm high, mark where openings are cut in the finished carbon.

## About the SolidCraft file

`model/raven-0.1.sc` is a copy of the working model with the imported supplier models taken out. The aircraft's own parts are unchanged. Where a feature used to pick a supplier model, it now uses a simple substitute:

- A plain stand-in block replaces the servo that cut the first aileron servo cover.
- One sketch (Sketch20) sits on a fixed plane and keeps a flat traced outline of that servo.
- The circle plane behind the pitot tube is a fixed offset plane.

Five early features (Wing L loft, Wing R mirror, SurfaceLoft3, Stitch4 and Remove11) show errors when the file opens. The working model has the same errors.

## Known gaps

- The right fuselage mould has to be mirrored again from the left.
- The hinge pockets in the moulds are due to change to a diamond shape, except the left V-tail.
- Still to do: battery and flight controller trays, electronics and wiring, the tail body mould, and the catapult hook.

## Origin and licence

The outer shape was recreated at half scale from an existing reference aircraft model. That model is not included, and its ownership has not been confirmed. No licence is granted for now. See [CREDITS.md](CREDITS.md).
