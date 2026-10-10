# Care score and lifespan extension

Each Digimon has a hidden **care score** from 0 to 100, stored at creature `+0x20`. From In-Training through Ultimate, the game can grant **one lifespan extension per stage** when the Digimon grows old. Eggs and Megas never receive it (`OV18:0x0211A288` returns before any extension when the species stage at descriptor `+0x0C` is 0 or 6).

On the ordinary age path (and on the fallback that runs when no evolution route qualifies), the score must be **at least 50**. If the Digimon already qualifies to Digivolve but your Tamer Rank is too low, the game can grant the extension in that situation without the same score compare.

These rules are documented from static analysis. FAQ #8 describes them for players; FAQ #59 covers how many extra days an Ultimate extension is worth. A review of the decompiled function confirmed the egg and Mega exclusion and the score-50 compare on the elapsed path. The table that supplies the replacement limit is built at `OV18:0x0212F7D4`, which was not in the decompiler export, so that builder is still unchecked against cartridge bytes.

## What the extension does

The extension raises the current stage's growth limit. For an Ultimate, that is **+5,760** growth (24,480 becomes 30,240), or about six full raising days. The new limit is written to actor `+0x428`. See [`lifespan-and-growth.md`](lifespan-and-growth.md) for the limits at every stage.

## What raises or lowers the score

FAQ #8 lists the actions that move the score, in player language: feeding until full, petting, treatment, training, resting in the Hot Springs, and sharing a cage with a friendly Digimon all raise it; injuries and new illnesses lower it.

Documented numeric changes, from the research notes on the extension path:

| Action | Change | Notes |
| --- | ---: | --- |
| A full meal | +2 | |
| A successful treatment | +2 | |
| Training | +1 | |
| Injury, or a new illness | −5 | |
| A compatible cage mate | can reach the cap of 100 | After a shared-cage timer at creature `+0x1B4` passes 720, `MAIN:0x020849C0`–`MAIN:0x02084AF0` apply a partner contribution of `12 × floor(timer / 60)`. One compatible partner can hit 100. |

Petting and the Hot Springs also raise the score, as described in FAQ #8, but a per-action amount for those two was not in the notes copied into this showcase.

The score is compared as `creature + 0x20 >= 50` (`0x32`) at `OV18:0x0211A9C8` / `OV18:0x0211ADE8` on the elapsed path.
