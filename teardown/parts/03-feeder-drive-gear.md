# 03 · Feeder drive gear (mates with the Active shaft gear)

Logged 2026-11-27. Photos: mating-gear-1, mating-gear-2 (no IMG numbers).

## What it is

the orange gear on the AMS 2 Pro feeder that meshes with the 30-tooth gear on the Active support shaft (part [02](02-active-support-shaft-assembly.md)). In the photos it is an orange curved arm carrying a toothed sector along its outer edge, with a dark metal block (likely a magnet) at the arm's base. More orange spur gears sit on a steel pin beside it. Which set of teeth meshes with the Active shaft gear is not yet confirmed.

## Measurements (mm)

| Feature | Value | Photo |
|---|---|---|
| Orange spur gear outside diameter | 16.44 (re-measured 2026-11-27; corrected from 15.29) | |
| Orange spur gear tooth count | 32 (counted 2026-11-27) | |
| Module (derived) | **0.5** (16.44 / 34 = 0.484); matches the black gear | |
| Center distance to the black 30T gear (calc) | 15.5 | |
| Gear the motor drives, outside diameter | 13 (2026-11-27) | motor-driven-gear |
| Worm on the motor shaft, outside diameter | 5.98 (2026-11-27) | motor-shaft-worm |
| Worm length | 15.47 (2026-11-27) | worm-length |
| Motor shaft diameter | 2.05 (2026-11-27) | motor-shaft |
| Worm thread pitch (rough) | ~1.9, from ~8 turns counted in the photo | worm-length |

**Assembled gearbox overview, IMG_0573 to IMG_0579 (2026-11-27, 10:04 to 10:13 local):** the whole feeder gear train in its grey housing from several angles; 0578 and 0579 show a grey fork holding a steel shaft with a D-flat end at the front. 

**More feeder photos, IMG_0580 to 0582 and 0587 to 0593 (10:14 to 10:23 local):** LED board pads, the lever assembly, the yellow drive shaft with its knurled wheel, a loose spring plunger (0587 to 0589), the white lever with a magnet, and the 32-tooth gear face-on (0593).

## Observations

- The feeder motor drives the train through a **worm** on its long shaft (photo motor-shaft-worm), then the 13 mm gear, then on toward the 15.29 gear and the Active shaft's 30-tooth gear. Exact order of the middle stages not yet confirmed.
- **Motor markings:** 'FG060J0000' / '20201' on a round can with two leads, red and black (photo feeder-motor-markings). A web search for FG060J0000 found nothing (2026-11-27). Two leads suggest a brushed DC motor, while the AMS debug text calls the feeder motor a PMSM; the author (2026-11-27): this motor both pushes and pulls the filament, so it is the slot's feeder motor. The PMSM / `bldc_i` in the logs is then probably a different motor (likely a shared one), not confirmed.
- A small LED board sits at the base of the worm (photo worm-base-led-board): one surface-mount LED, three wires (one red), four pads on one edge. Its job is not confirmed (slot status light or a sensor are both possible).
- Worm drives usually can't be turned backward from the gear side. That may be why an idle feeder holds the filament (hypothesis, not tested).

- Same module as the Active shaft gear by definition, so it is a direct reference for the N20 pinion that will replace it in the S4.

## Still to capture

- Which teeth mesh with the Active shaft gear (sector or full spur), center distance measured directly, to check the 15.5 calc.
- Center distance between this gear's axis and the Active shaft axis in the AMS.
