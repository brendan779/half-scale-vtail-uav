# Alternative fuselage mould: top and bottom halves

An alternative to the left/right fuselage mould and the separate tail body mould. The current set in MOULDS-CURRENT is unchanged. Nothing here has been test printed.

- **Bottom:** one mould, nose to motor end.
- **Top:** one mould, nose to motor end. It lifts straight up past the V-tail roots, so it did not need to be two parts.
- Each half prints in 5 pieces to fit the P1S, then gets glued and bolted into one.

| | Current fuselage + tail moulds | This one |
|---|---|---|
| Plates | 12 | 10 |
| Print time | about 87 h | about 50.5 h |
| Filament | about 5.1 kg (PETG-CF) | about 2.2 kg (HT-PLA-GF) |

## Files
- fuselage-alt-mould-tubes-P1S-HT-PLA-GF.3mf: all 10 pieces, one per plate, sliced. Polymaker HT-PLA-GF (230 C nozzle, 60 C bed), 3 walls, 12% infill, 0.2 mm layers, 8 mm brim, no supports. Do not auto-arrange or re-orient.
- stl: the 10 pieces, already turned the way they print. 1 is the motor end, 5 is the nose.

## Shape
- Cavity: same as the current moulds, including the 0.4 mm coating allowance.
- Parting line: follows the widest point of the body, climbs along the edge of the wing fairing, drops back, then climbs again to the V-tail roots.
- Two small spots were filled so the mould can lift: under each V-tail root over the last 45 mm or so (up to about 5 mm deep), and a notch behind the pitot exit at the nose. The nose ends up with a small flat chin there, about 10 mm wide. Sand it round if you like.
- Walls 3.4 mm. The outside ribs slope at more than 45 degrees underneath, so they print upright without support. Bottom 2 and top 2, 3 and 4 print with their solid joint end on the bed, and their ribs slope to suit that direction.
- The rear hatch opening in the top is pointed at both ends, so it prints without support.
- The top is open over both hatches, 4 to 5 mm inside the hatch edges, for reaching in to tape the seam.

## Stiffening tubes
- The printed layers run across the mould, so it is weakest bending front to back. Four 16 mm carbon tubes, glued along the outside, carry that load.
- Bottom: two full 1 m tubes, side by side. Top: two 1 m tubes, each cut into two 500 mm lengths that meet on the wing piece.
- Seats are 16.5 mm wide and open to the outside, so the tubes drop in after the pieces are joined. They were made for a 16.0 mm tube: measure yours first.
- The wing piece of each half also has three shallow lengthwise ribs.

## Hardware
- 16 mm outside diameter roll wrapped carbon tube, 1 m long: 4.
- M4 x 16 bolts with nuts and washers: 31 round the flange, 27 at the piece joints.
- 6 mm carbon rod or dowel, 6.2 mm holes: 8 pins 20 mm long for the flange, 16 pins 12 mm long for the piece joints. Dry fit them and trim to suit.

## Order of work
1. Print bottom 5 (nose) first as a trial, then the rest.
2. Join the bottom half, using the straight tubes as a guide. Then join the top half while it is bolted to the finished bottom. The flange is not flat, so don't rely on a flat bench. Full steps are in [01-fuselage.md](../../build-manual/01-fuselage.md).
3. Fill the joints, then seal, sand and apply release agent ([00-common-steps.md](../../build-manual/00-common-steps.md), section C).
4. Lay up each half on its own. Use a full envelope bag round the whole half, because the flange is too narrow to seal a bag to and the pieces have joints.
5. Trim both skins flush with the flange. Leave the top skin out of the hatch openings.
6. Bond the fuselage ribs into the bottom skin while it is still in the mould.
7. Lay wet carbon tape along the inside edge of the bottom skin, half its width standing up. Tape 25 to 30 mm wide is a sensible start.
8. Close the top, fit pins then bolts. Press the tape onto the top skin through the hatch openings and the open motor end. The nose is about 200 mm from the front opening, so use a brush on a stick or a small inflated bladder there.
9. After cure: pull out any V-tail rods BEFORE lifting the top, since they run through it at an angle. Take out the bolts, then pry at the six notches in the bottom flange.

## Before you rely on it
- The grooves at the wing root line up with the 12 mm and 10 mm spars and the servo lead slot.
- The pitot and receiver aerial holes are not in the mould. Drill them by hand.
- The fuselage is now one skin from nose to tail, so the joint at the back of the fuselage body, and its joining tubes, are not needed to hold it together.
- Biggest unsupported spots when printing: about 3 mm ledges at the bolt seats and window ends, one small 4 mm ledge where the top tubes meet, and a 10 mm bridge inside the nose piece. Expect to sand the one in the nose.
