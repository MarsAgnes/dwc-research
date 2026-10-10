# Lifespan and growth

Every Digimon has a hidden age counter called **growth**. The game does not age the roster from the calendar date alone. Growth rises while you raise, hunt, and battle, and a Digimon reverts to an egg at the first age check after its growth passes the current limit.

These figures come from static analysis of the USA program (YDIE). A later review of the decompiled code agreed that growth is compared strictly against the cached limit, that eggs and Megas never receive a lifespan extension, and that the writers below add growth at the stated rates. The decompiler export did not include the raw compare instruction at `OV18:0x0211F4E8`, the two stage-limit halfwords as immediate values, or the extension-table builder at `OV18:0x0212F7D4`, so those three details remain unchecked against the cartridge bytes. See the [FAQ answers](faq-answers.md) for questions #8, #9, #10, #12, #59, and #60.

## How growth rises

| Activity | Rate | Evidence |
| --- | --- | --- |
| Raising on the farm, 07:00–22:00 | 1 growth per 2 in-game minutes, about 450 over a full 15-hour day | `OV18:0x02125CE8`, `OV18:0x02125D4C`, `OV18:0x0211C560` |
| Overnight, when the next day starts at 07:00 | +540, if growth is already above 0 | `MAIN:0x02082A7C`, `MAIN:0x020843CC` (immediate `0x21C` = 540) |
| Hunting or battling | 1 growth per in-game minute | `MAIN:0x02084B74` |

A quiet Mega that stays in its cage through full raising days therefore gains about **990** growth a day (450 + 540). Time spent hunting or battling adds still more.

## Base growth limits

Each species descriptor stores a base limit at `MAIN:0x020C1978` + (species ID × `0x84`) + `0x28`. Before any extension, the elapsed (age) check uses these thresholds, which are shared by every Digimon of that stage:

| Stage | Species in the USA chart | Base limit (growth must exceed this) |
| --- | ---: | ---: |
| In-Training I | 12 | 1,440 |
| In-Training II | 14 | 5,760 |
| Rookie | 38 | 11,520 |
| Champion | 64 | 17,280 |
| Ultimate | 51 | 24,480 |
| Mega | 37 | 30,240 |

Source: the stage sections of [`evolution-chart.md`](evolution-chart.md), plus FAQ #10 for the Mega limit. The 216 named species are IDs 8 through 223. Eight egg descriptors (IDs 0–7) use a separate hatch path.

A Mega on the 990-a-day raising schedule crosses 30,240 on about the morning of **day 31**. An older 21-day figure is the same 30,240 limit divided by 1,440 (one growth per minute all day, which is not how raising works). It is not a second limit.

## When the game checks age

The age check lives in `OV18:0x0211F080`. It reverts or evolves once the cached limit at actor `+0x428` is **strictly less than** growth at creature `+0x194`, and only when the clock is running and the raising scene is in a state that allows the check (`MAIN:0x0207B3A0`, `OV18:0x0211E698`). The helper that times the check rejects 21:30 through 21:59.

Forward Digivolution resets growth to zero, clears the used-extension flag, and installs the new stage's base limit (`MAIN:0x02063388`, `MAIN:0x020635F4`, `OV18:0x0211EB5C`). Waiting can still trigger an age-based evolution first.


## When Digivolution is checked

The game does not watch the raising screen continuously. It checks whether a Digimon can Digivolve when that Digimon finishes a session in a training cage, and when you come back to the raising screen (for example after a hunt or a battle). Battles count toward routes that need a number of battles or wins. Getting old enough triggers its own age check, even if you do nothing.

If a Digimon meets a route's requirements after the last check, waiting on the raising screen will not be enough. Put it in a training cage and let it finish a session, or leave the raising screen and come back. Evidence: `OV18:0x02121AC4`, `OV18:0x0211F5CC`, `OV18:0x0211F560`, `OV18:0x021192BC`, `OV19:0x02116048`.

## Lifespan extensions

In-Training I through Ultimate can receive **one** extension per stage. Eggs and Megas cannot. After a successful extension the limits become:

| Stage | Extended limit |
| --- | ---: |
| In-Training I | 5,760 |
| In-Training II | 11,520 |
| Rookie | 17,280 |
| Champion | 24,480 |
| Ultimate | 30,240 |

For an Ultimate, that is **5,760** extra growth: about six days on the full raising schedule, or five if you end every day at 15:10 or noon. The five-day case works because ending a day early credits the skipped minutes at one growth per minute, which is twice the normal raising rate, and the 540 overnight bonus still applies (`OV18:0x021176B8`, `OV18:0x0211764C`, `MAIN:0x02084B74`). A Mega that evolves from an extended Ultimate starts a fresh lifespan at growth zero, with no further extension.

The care score that often gates the extension is described in [`care-score.md`](care-score.md).
