# 03 · Feeder unit drive gear (meshes with the active support shaft gear)

Logged 2026-11-27. Photos: mating-gear-1, mating-gear-2 (no IMG numbers).

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).

## What it is

The orange gear in the AMS 2 Pro feeder unit that meshes with the 30-tooth gear on the Active support shaft (part [02](02-active-support-shaft-assembly.md)). In the photos it is an orange curved arm carrying a toothed sector along its outer edge, with a dark metal block (likely a magnet) at the arm's base. More orange spur gears sit on a steel pin beside it. Which set of teeth meshes with the Active shaft gear is not yet confirmed.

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

**Assembled gearbox overview, IMG_0573 to IMG_0579 (2026-11-27):** the whole feeder gear train in its grey housing from several angles (published: 0574, 0575, 0577); 0578 shows a grey fork holding a steel shaft with a D-flat end at the front. 

**More feeder photos, IMG_0580 to 0582 and 0587 to 0593:** LED board pads, the lever assembly, the yellow drive shaft with its knurled wheel, a loose spring plunger (0587 to 0589), the white lever with a magnet, and the 32-tooth gear face-on (0593).

## Observations

- The feeder motor drives the train through a **worm** on its long shaft (photo motor-shaft-worm), then the 13 mm gear, then on toward the 15.29 gear and the Active shaft's 30-tooth gear. Exact order of the middle stages not yet confirmed.
- **Motor markings:** 'FG060J0000' / '20201' on a round can with two leads, red and black (photo feeder-motor-markings). A web search for FG060J0000 found nothing (2026-11-27). Two leads and a 10 to 12 Ω winding ([part 05](05-feeder-board-9pin-pinout.md)): a brushed DC motor. This is the feeder motor; it pulls filament in and, through this gear train and the active support shaft, rewinds the spool. The AMS 2 Pro's brushless motor is the internal hub motor (a 3520 motor in Bambu's parts list), not this one [Published: [Bambu wiki, disassembly](https://wiki.bambulab.com/en/ams-2-pro/maintenance/disassembly-and-assembly)].
- A small LED board sits at the base of the worm (photo worm-base-led-board): one surface-mount LED, three wires (one red), four pads on one edge. Its job is not confirmed (slot status light or a sensor are both possible).
- Worm drives usually can't be turned backward from the gear side. That may be why an idle feeder holds the filament (hypothesis, not tested). Part [05](05-feeder-board-9pin-pinout.md) also shows the driver holding both motor leads at the same voltage at idle, which brakes the motor electrically.

- Same module as the Active shaft gear, as it must be to mesh with it, so it is a direct reference for anyone sizing a replacement pinion.

## Still to capture

- Which teeth mesh with the Active shaft gear (sector or full spur), center distance measured directly, to check the 15.5 calc.
- Center distance between this gear's axis and the Active shaft axis in the AMS.
