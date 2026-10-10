# Decompiler excerpts

The private research archive holds Ghidra decompiler output for the USA program, not a separate assembly listing. The “before” column below is therefore that decompiler C, copied from the functions at the cited addresses and trimmed to the relevant lines. The “after” column is a cleaned rewrite of the same rule, checked against those listings and the notes in this repository.

None of these excerpts is a full function, and they are not a substitute for a matching decompilation. Addresses are written as `MODULE:0xADDR`.

## 1. Ordinary hit damage

`OV19:0x0211C674`, inside `FUN_overlay_19__0211c468` at `OV19:0x0211C468`. After the Attack and guard tiers (`uVar6` and `uVar7`) have already been looked up, the routine builds base damage from move power at descriptor `+0x4A`, applies signed division by 100, optionally multiplies by 1.20 for arena affinity, then rolls a critical and a small variance draw from battle stream `0xD8`.

Documented in [`battle-system.md`](battle-system.md).

**Ghidra decompiler output**

```c
iVar8 = ((uVar6 * 5) / 2 - uVar7) * (uint)*(ushort *)(iVar8 + 0x4a);
iVar8 = ((int)((longlong)DAT_overlay_19__0211d144 * (longlong)iVar8 >> 0x25)
         - (iVar8 >> 0x1f))
        * *(int *)(*DAT_overlay_19__0211d140 + 0x4846c);
iVar11 = (int)((longlong)DAT_overlay_19__0211d144 * (longlong)iVar8 >> 0x25)
         - (iVar8 >> 0x1f);
iVar8 = *(int *)(*DAT_overlay_19__0211d140 + 0x1f14c);
if ('\0' < *(char *)(iVar8 + *(int *)(*(int *)(iVar4 + 0x14) + 0x44) * 0xb
                     + DAT_overlay_19__0211d148)) {
  iVar11 = (int)((longlong)DAT_overlay_19__0211d144 * (longlong)(iVar11 * 0x78)
                 >> 0x25) - (iVar11 * 0x78 >> 0x1f);
}
if (*(char *)(iVar8 + *(int *)(*(int *)(param_1 + 0x14) + 0x44) * 0xb
              + DAT_overlay_19__0211d148) < '\0') {
  iVar11 = (int)((longlong)DAT_overlay_19__0211d144 * (longlong)(iVar11 * 0x78)
                 >> 0x25) - (iVar11 * 0x78 >> 0x1f);
}
```

The multiply-shift by `DAT_overlay_19__0211d144` and `>> 0x25` is a signed divide by 100. `* 0x78` is a multiply by 120, which becomes ×1.20 after that same divide. A later block (not repeated here) draws from stream `0xD8`, compares against a cutoff of 2, 3, 5, or 7 indexed by the defender's species byte `+0x3B`, multiplies by 1.5 on a critical, and adds `floor(damage × (draw % 100) / 1000)`.

**Cleaned-up C**

```c
/* OV19:0x0211C674 */
int base = (int)((5 * attack_tier / 2) - guard_tier) * move_power;
base /= 100;
int damage = base * battle_scale / 100;   /* ordinary battles use 100 */

int affinity_index = species_byte_0x44 * 11 + arena_id;
if (attacker_affinity[affinity_index] > 0)
    damage = damage * 120 / 100;
if (defender_affinity[affinity_index] < 0)
    damage = damage * 120 / 100;

if (damage > 0) {
    int crit_index = defender_species[0x3B];
    if (defender_has_sense_buff)
        crit_index = min(crit_index + 1, 3);
    if (rand_stream(0xD8) < crit_cutoff[crit_index])  /* 2, 3, 5, or 7 */
        damage = damage * 15 / 10;
    int roll = rand_stream(0xD8);
    damage += damage * (roll % 100) / 1000;           /* up to +9.9% */
}
```

## 2. Growth must exceed the current limit

`OV18:0x0211F4E8`, inside `FUN_overlay_18__0211f080` at `OV18:0x0211F080`. The cached limit at actor `+0x428` is compared with growth at creature `+0x194`. The test is a strict greater-than on growth. If the clock is running and the raising scene allows an age check, the game then calls the route evaluator in mode 1.

Documented in [`lifespan-and-growth.md`](lifespan-and-growth.md).

**Ghidra decompiler output**

```c
if (((*(int *)(param_1 + 0x428) < *(int *)(*(int *)(param_1 + 0x114) + 0x194)) &&
    (iVar2 = FUN_0207b3a0(), iVar2 != 0)) &&
   (iVar2 = FUN_overlay_18__0211e698(param_1), iVar2 != 0)) {
  /* raising-scene and UI gates omitted */
  iVar2 = FUN_overlay_18__0211a288(param_1, 1);
  if (iVar2 == 0) {
    iVar2 = FUN_overlay_18__0211e034(param_1, 0);
    return iVar2;
  }
  if (iVar2 == 1) {
    return 0xc;
  }
  if (iVar2 != 2) {
    iVar2 = FUN_overlay_18__0211e034(param_1, 1);
    return iVar2;
  }
}
```

**Cleaned-up C**

```c
/* OV18:0x0211F080, compare at OV18:0x0211F4E8 */
int limit  = actor->growth_limit;          /* actor + 0x428 */
int growth = creature->growth;             /* creature + 0x194 */

if (limit < growth && clock_is_running() && age_check_allowed(actor)) {
    int result = evaluate_routes(actor, /* mode */ 1);  /* OV18:0x0211A288 */
    if (result == 0)
        return revert_to_egg(actor);
    if (result == 1)
        return EVOLVE;
    if (result == 2)
        ; /* extension granted; keep raising */
    else
        return handle_other_age_result(actor);
}
```

The instruction bytes of the compare itself were not in the decompiler export, so `OV18:0x0211F4E8` is cited from the function range and the listing above, not from a raw `CMP` opcode.

## 3. Eggs and Megas never get a lifespan extension

`OV18:0x0211A288`. The species stage is read from the descriptor at `+0x0C`. If it is 0 (egg) or 6 (Mega), the function never enters the extension path and later returns 0. On the elapsed path, a Digimon that does qualify still needs a care score of at least 50 at creature `+0x20`.

Documented in [`care-score.md`](care-score.md).

**Ghidra decompiler output**

```c
iVar5 = *(int *)(*(int *)(param_1 + 0x118) + 0xc);
if ((iVar5 != 0 && iVar5 != 6) &&
    (uVar13 = **(int **)(param_1 + 0x114) - 8, uVar13 < 0xb3)) {
    /* scan this form's evolution rows… */
}

/* later, on the elapsed path, after a rank-blocked or no-route case: */
if (param_2 == 0) {
    *(undefined4 *)(iVar12 + 0x54) = 1;
    *(undefined4 *)(param_1 + 0x428) =
        *(undefined4 *)(DAT_overlay_18__0211aed0
                        + *(int *)(*(int *)(param_1 + 0x118) + 0xc) * 4);
} else {
    if (*(int *)(iVar12 + 0x20) < 0x32) {
        return 0;
    }
    *(undefined4 *)(iVar12 + 0x54) = 1;
    *(undefined4 *)(param_1 + 0x428) =
        *(undefined4 *)(DAT_overlay_18__0211aed0
                        + *(int *)(*(int *)(param_1 + 0x118) + 0xc) * 4);
}
```

**Cleaned-up C**

```c
/* OV18:0x0211A288 */
int stage = descriptor->stage;             /* +0x0C */

if (stage == 0 || stage == 6)
    return NO_EXTENSION;                   /* egg or Mega */

/* mode 1 is the elapsed (age) path; mode 0 can skip the score compare */
if (mode != 0 && creature->care_score < 50)   /* +0x20, 0x32 == 50 */
    return NO_EXTENSION;

creature->extension_used = 1;              /* +0x54 */
actor->growth_limit = extension_limit[stage];
return EXTENSION_GRANTED;
```
