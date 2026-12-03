# Battle system

Research for FAQ #54 and #55. See also the [FAQ answers](faq-answers.md). Cartridge SHA-256 `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02`. **Confirmed** denotes an executable rule or a calculation from it under stated inputs. **Partial** denotes a benchmark with omitted engine behavior or a branch with unresolved reachability. **Hypothesis** denotes a claim that would need playback or measurement. The scope is ordinary USA battles.

## Damage per landed hit

| Rule | Label | Code |
| --- | --- | --- |
| The ordinary roster converts displayed Attack, Defense, Wisdom, Speed and the five resistances into tiers. Each tier uses the greatest threshold at or below the displayed value. Normal conversion stops at tier 24. The receiver can read effective tiers through 26. HP and TP remain integer resources. | Confirmed | `MAIN:0x020636A8`, `MAIN:0x020CA60C`, `OV19:0x0211C534`, `OV19:0x0211C580`. |
| Ordinary damage is handled by move classes 0 and 1. Element 0 and values outside 1–5 select Defense. Elements 1–5 select Heat, Cold, Light, Darkness and Thunder resistance, respectively. The move element is at descriptor +0x58. | Confirmed | `OV19:0x0211C4A0`, `OV19:0x0211C528`, `OV19:0x0211C570`, `OV19:0x0211C650`. |
| Attacker Powerful buff 1 or anger status 1 raises Attack by one tier. Having both still raises it by one. Neutral guard gets one Defense tier from Protect buff 2. Elemental guard gets one tier from the matching buff, IDs 5, 6, 8, 9 and 7 in element order. The effective Attack and guard tiers cap at 26. | Confirmed | `OV19:0x0211C510`, `OV19:0x0211C530`, `OV19:0x0211C570`, `OV19:0x0211C57C`, `OV19:0x0211C654`, `OV19:0x0211D0A4`. |
| The common hit formula takes type information from the move element and the two species' arena affinities. Nature acts indirectly through targeting, automatic orders, available SP and anger. The ordinary anger check uses the nature threshold table. A qualifying anger transition sets status 1 and its Attack bonus then applies. | Confirmed | `OV19:0x0211C510`, `OV19:0x0211C528`, `OV19:0x0211C6D0`, `OV19:0x02137BBC`, `OV19:0x0211D3A4`, `OV19:0x0211BE98`, `MAIN:0x02062060`, `OV19:0x02115308`, `OV19:0x021379B4`. |

**Confirmed.** Read the threshold numbers for effective Attack `A` and guard `G`. With move power `P` from +0x4A, the signed calculation is

```text
base   = trunc((floor(5 × A / 2) − G) × P / 100)
scaled = trunc(base × battleScale / 100)
```

The ordinary initializer sets `battleScale = 100`. Then multiply by 1.20 and truncate if the attacker's signed arena entry is positive. Independently multiply by 1.20 and truncate if the defender's entry is negative. The affine lookup is `species[+0x44] × 11 + arenaID`. Arena 0 has neutral entries. `OV19:0x0211C674`, `OV19:0x0211C6CC`, `OV19:0x02114CB0`, `OV19:0x0211C6D0`, `OV19:0x02137BBC`.

**Confirmed.** When the signed result is positive, the receiver draws from battle stream D8. A critical occurs when the raw value is below the indexed cutoff **2, 3, 5 or 7**. It multiplies the result by 1.5 and truncates. The index comes from the **defender's** species byte +0x3B. The defender's Sense buff 4 increases that index by one up to 3, increasing the cutoff for incoming criticals on this path. The next D8 value adds `floor(damage × (draw mod 100) / 1000)`. This ranges from zero to 9.9% before integer truncation. Both draws advance the shared seeded stream, so match timing and intervening decisions affect the actual sequence. `OV19:0x0211C750`, `OV19:0x0211C778`, `OV19:0x0211C7A4`, `OV19:0x021379A4`, `OV19:0x0211D0C8`, `MAIN:0x0204265C`, `MAIN:0x020BD99C`.

**Confirmed.** Ordinary HP application subtracts the signed result, floors a knockout at zero, and eventually caps HP to max. A negative result can therefore increase HP while the message reports a block. A move with reaction code 5 returns through a knockback branch before the ordinary HP subtraction. Periodic status effects use a separate, noncritical HP path. Status IDs 7 and 13 subtract `floor(3 × maxHP / 100)` on remaining-timer multiples of 180 after decrement. ID 14 subtracts `floor(5 × maxHP / 100)` on multiples of 10. `OV19:0x0211C74C`, `OV19:0x0211C910`, `OV19:0x0211CA0C`, `OV19:0x0211CA2C`, `OV19:0x0211CA60`, `OV19:0x0211D10C`, `OV19:0x021151B4`, `OV19:0x02115208`, `OV19:0x02115260`, `OV19:0x021152AC`, `OV19:0x02115888`.

**Confirmed example.** A capped Slayerdramon's 309 Attack maps to effective 290. Against neutral effective Defense 290 in arena 0, its power-100 basic deals **435–478** without a crit or **652–716** on a crit across raw variance rolls. Its power-320, 35-TP special has base **1,392** with the same inputs. A move's availability and launch are separate checks. `MAIN:0x020C89E0`, `MAIN:0x020CA60C`, `MAIN:0x020DFCF4`, `MAIN:0x020DFDC4`, `OV19:0x0211C674`, `OV19:0x0211C778`, `OV19:0x0211D568`.

## Healing and support targets

**Confirmed.** Heal and Heal All use fixed amounts. The receiver rejects targets at zero HP or below. For a living recipient with ordinary HP at or below max, the effective gain is `min(fixed amount, maxHP − currentHP)`. It adds the HP directly and caps it to max. The six values are constants in the class-2 effect switch. `OV19:0x0211C474`, `OV19:0x0211CFC4`, `OV19:0x0211D04C`, `OV19:0x0211D10C`.

| Move | TP | HP per living recipient | Label and evidence |
| --- | ---: | ---: | --- |
| Heal α | 5 | 300 | Confirmed · `MAIN:0x020D1494`, `OV19:0x0211D04C` |
| Heal β | 15 | 900 | Confirmed · `MAIN:0x020D14FC`, `OV19:0x0211D058` |
| Heal γ | 35 | 2,100 | Confirmed · `MAIN:0x020D1564`, `OV19:0x0211D064` |
| Heal All α | 10 | 200 | Confirmed · `MAIN:0x020D15CC`, `OV19:0x0211D074` |
| Heal All β | 25 | 600 | Confirmed · `MAIN:0x020D1634`, `OV19:0x0211D080` |
| Heal All γ | 50 | 1,400 | Confirmed · `MAIN:0x020D169C`, `OV19:0x0211D08C` |

- **Confirmed · Heal All eligibility.** For each living ally the team update computes `floor(100 × HP / maxHP)`. With at least one living ally, the group indicator is positive after an update if **any** is below 40%, **all** are below 60%, or **any** is below 50% and **all** are below 80%. At equality with each cutoff the corresponding “below” test fails. An affordable Heal All is tested first when the action roll reaches Support. Execution visits every living slot on the caster's team, including the caster. `OV19:0x021150B8`, `OV19:0x02119ED0`, `OV19:0x02119F80`, `OV19:0x0211A0A0`, `OV19:0x0211D630`, `OV19:0x021242B8`, `OV19:0x02124468`.
- **Confirmed · Single Heal targeting.** The team update adds two urgency points below 20% HP or one from 20% to below 40%. At 40% or above it leaves the existing heal score in place. A knockout or team rebuild clears it. Single Heal selects the living ally with the highest positive stored score, keeping the earlier slot on a tie. A previously injured ally can retain priority after its HP recovers. This path includes the caster among eligible slots. Manual R or L sets the caster as the selected recipient. `OV19:0x02119F24`, `OV19:0x02119F98`, `OV19:0x021197A4`, `OV19:0x0211D68C`, `OV19:0x0211D6BC`, `OV19:0x0211D6E4`, `OV19:0x02118E20`, `OV19:0x02118E98`, `OV19:0x021242D4`.
- **Confirmed · Support priority.** On the normal Support branch, the selector scans group heal, single heal, group Refresh, single Refresh, group/self buff, then single buff. Each category takes its first equipped entry with cost **strictly below** the phased allowance. A group heal also needs the health flag. The group Refresh check reads the team condition flag. Single Refresh chooses the highest positive condition score. A group/self buff checks the caster's buff ID. A single buff draws among living allies with an empty buff slot. Ordinary status and SP buff have separate slots, and a new SP buff replaces its previous value. Launch accepts `currentTP ≥ cost` and deducts the cost. `OV19:0x0211D624`, `OV19:0x0211D64C`, `OV19:0x0211D690`, `OV19:0x0211D73C`, `OV19:0x0211D790`, `OV19:0x0211D830`, `OV19:0x0211D888`, `OV19:0x0211BF8C`, `OV19:0x0211C2A8`, `OV19:0x02123D80`.
- **Partial · Resurrection.** The separately dispatched recovery state checks class-3 SP through category 7 using **current TP**, with the same strict helper. When that state selects β it deducts 10 TP and writes `floor(30 × maxHP / 100)` to the same fighter. The α branch deducts 5 TP and writes `floor(5 × maxHP / 100)`. The state also has a 5% write if its lookup returns zero. These values describe the writes once this state runs. How every KO or simultaneous match-end transition reaches it has a separate state path. `MAIN:0x020D1F24`, `MAIN:0x020D1F8C`, `OV19:0x02127474`, `OV19:0x0211B60C`, `OV19:0x0211B694`, `OV19:0x0211B6C0`, `OV19:0x0211B6E8`, `OV19:0x0211B704`, `OV19:0x0211B728`.

## AI moves and offensive targets

**Confirmed.** At an ordinary reconsideration the AI looks up the nature's first target policy. A failed lookup retries using highest activity. Explicit orders set the action weights. Automatic order uses the separate nature table. Target eligibility and the first-match tie rule are applied by the selector. `OV19:0x0211D3A4`, `OV19:0x0211D3C8`, `OV19:0x0211BE98`, `OV19:0x02137A2C`, `OV19:0x02137A4C`.

**Confirmed.** The nature anger thresholds are 50 for Zealous and Daring, 100 for Docile, Selfish and Hasty, and 9,999 for Lazy, Cool and Coward. The anger check needs a counter strictly above the threshold and an empty ordinary status slot. `OV19:0x02115308`, `OV19:0x02115338`, `OV19:0x021379B4`.

| Nature | First target policy | Automatic order | Confirmed target branch |
| --- | --- | --- | --- |
| Docile | Highest activity | Normal Attack | `OV19:0x02119A38` |
| Selfish | Random starting slot | Special Attack | `OV19:0x02119DC4` |
| Hasty | Lowest current HP | Special Attack | `OV19:0x02119CEC` |
| Lazy | Random starting slot | Support | `OV19:0x02119DC4` |
| Zealous | Highest Attack tier | Normal Attack | `OV19:0x02119AB0` |
| Cool | Lowest activity | Support | `OV19:0x02119C20` |
| Daring | Highest Defense tier | Special Attack | `OV19:0x02119B0C` |
| Coward | Lowest current HP | Normal Attack | `OV19:0x02119CEC` |

**Confirmed.** The initial D8 roll determines the branch. Within the attack region, the selector can attempt pool 1 below cutoff 1, then pool 2 below cutoff 2 if the earlier attempt failed. Each pool draws one candidate. The common fallback in this region is a basic if equipped. SP attempts occupy the next region. A missing or unaffordable move or a failed SP condition can lead to movement. A positive attack cooldown sends the selector to movement directly. `OV19:0x0211D510`, `OV19:0x0211D520`, `OV19:0x0211D538`, `OV19:0x0211D588`, `OV19:0x0211D5DC`, `OV19:0x0211D624`, `OV19:0x0211D94C`.

| Order or status | Pool 1 cutoff | Pool 2 cutoff | Attack upper cutoff | SP upper cutoff | Confirmed table |
| --- | ---: | ---: | ---: | ---: | --- |
| Special Attack | 32 | 58 | 95 | 103 | `OV19:0x02137AC8` |
| Normal Attack | 17 | 31 | 88 | 96 | `OV19:0x02137AD4` |
| Support | 7 | 14 | 41 | 93 | `OV19:0x02137AE0` |
| Ordinary status 2 | 0 | 10 | 10 | 30 | `OV19:0x02137980` |

**Confirmed.** Specials and ordinary SP need cost strictly below `min(currentTP, floor(maxTP × budgetPercent / 100))`. The phase is `min(7, floor(activeUpdates / 900))`. Budget percentages by phase are Special Attack **0/40/50/60/70/80/90/100**, Normal Attack **0/15/20/25/30/35/40/50**, and Support **10/30/35/40/50/60/70/80**. Status 2 changes the roll cutoffs while the chosen order still supplies the budget. `OV19:0x021153C0`, `OV19:0x0211D4B0`, `OV19:0x0211D510`, `OV19:0x0211D568`, `OV19:0x0211BF8C`, `OV19:0x02137B34`.

**Confirmed.** Attack cooldown uses `base + tail − floor(tail × SpeedTier / 24)` for ordinary offense, with the two terms at move +0x4C/+0x4E. Class 2 uses 120. Wisdom changes the separate reconsideration timer to `90 − 2 × WisdomTier`, multiplied by 80% and truncated with Speed buff 3. Both timers decrement independently. Move launch, movement and a fresh target can make selection time diverge from hit time. `OV19:0x021240F0`, `OV19:0x0211D40C`, `OV19:0x02115364`, `OV19:0x0211D9F8`, `OV19:0x02123BD4`.

## FAQ #54 · What strongest measures

| Metric | Result | Label and evidence |
| --- | --- | --- |
| Sum of the six individual displayed stat caps, counting HP, TP, Attack, Defense, Wisdom and Speed equally per point | Slayerdramon and Gallantmon tie at **7,735**, from 6,190 HP and five stats at 309. This metric gives HP the largest numerical weight. The cap decode used the species ratings and the constructor's target threshold less 10 for HP or 1 for each other stat. | Confirmed · `MAIN:0x02061AF4`, `MAIN:0x020CA60C`, `MAIN:0x020C89E0`, `MAIN:0x020C8C74` |
| Biggest neutral single landed hit against a capped Slayerdramon, at arena 0 and before buffs, crit and variance | Across the battle-capable species' neutral class-0 and class-1 rows that reach HP application, ZeedGarurumon's power-450 row leads at **1,957** base damage. Slayerdramon and Machinedramon each have a power-420 row at **1,827** in this fixture. TP, targeting and the move's arrival matter if comparing actual output. | Confirmed for these inputs · `MAIN:0x020D13C4`, `MAIN:0x020DFA1C`, `MAIN:0x020DFD5C`, `MAIN:0x020DF2CC`, `OV19:0x0211C674`, `OV19:0x0211C910` |
| Sustained damage per active second | Sum delivered damage over active time. Account for hit intervals, TP, attack and reconsideration timers, selection and accuracy. This game uses active updates, so per-landed-action damage is a separate metric. | Partial without a measured fight set · `OV19:0x021153C0`, `OV19:0x0211D494`, `OV19:0x021240F0`, `OV19:0x0211C468` |
| Best general fighter | A win-rate claim would need opponents, orders, starting HP and TP, arenas, and a playback method. The raw-stat tie and single-hit result answer different questions. | Hypothesis for an overall winner · `OV19:0x0211D494`, `OV19:0x02137BBC`, `OV19:0x0211C468`, `OV19:0x0211D624` |

## FAQ #55 · Two attackers and a healer or three attackers

**Partial · Representative 3-vs-3 benchmark.** Each attacking slot uses the capped Slayerdramon profile, Hasty targeting and explicit Normal Attack. The healer replaces the third slot with capped Daring Piedmon on Support, with Heal All γ. The opposing team has three capped Slayerdramon profiles. Arena is neutral. The window is 2,700 active updates, about 45 active seconds at 60 updates/s. Both sides get nine in-range decision opportunities at updates 150, 450, …, 2,550. Process the three slot pairs in order and alternate which team acts first in each window. A KO skips subsequent decisions. The benchmark uses the ordinary roll cutoffs, raw D8 table, strict TP budgets, move pools, elemental guard, crit, damage variance, capped HP updates and Heal All gate. All selected attacks immediately land. Movement, reaction timing, secondary effects, extra engine RNG draws, buffs, single-target SP and Resurrection are held out. `MAIN:0x020C89E0`, `MAIN:0x020C8098`, `MAIN:0x020DFCF4`, `MAIN:0x020DE5CC`, `MAIN:0x020D169C`, `MAIN:0x020BD99C`, `OV19:0x0211D494`, `OV19:0x0211C674`, `OV19:0x02119ED0`, `OV19:0x0211D630`.

**Partial · Pressure sensitivity.** The focus case keeps the ordinary lowest-current-HP target on opponents. The spread case assigns each opposing attacker its corresponding allied slot while it lives, with lowest-current-HP fallback after that slot falls. The allies keep their nature policies. Daring uses the first eligible enemy in this fixture because all enemy Defense tiers tie. The same 103 seed residues × 103 starting positions were used for each case. Values are means rounded to HP or hundredths of a cast. Damage is counted as HP actually removed. `OV19:0x02119CEC`, `OV19:0x02119B0C`, `MAIN:0x0204265C`, `OV19:0x0211CA0C`.

| Enemy pressure | Allied team | HP removed from enemies | Effective healing | Heal All casts | Allied HP left | Enemy HP left |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Focus | Three attackers | 9,749 | 0 | 0 | 8,806 | 8,821 |
| Focus | Two attackers and healer | 7,782 | 176 | 0.13 | 6,387 | 10,788 |
| Spread | Three attackers | 11,268 | 0 | 0 | 8,593 | 7,302 |
| Spread | Two attackers and healer | 9,168 | 5,150 | 1.25 | 11,179 | 9,402 |

**Partial · Interpretation.** Three attackers removed more enemy HP in both cases. Against focus, Piedmon starts at 4,670 HP versus 6,190 for each Slayerdramon and becomes the first lowest-HP target. Heal All γ also needs allowance above 50, which this Piedmon's 269 max TP first supplies in phase 1 at 900 active updates. Those constraints leave few casts under focus. Spread damage leaves more allies alive to receive up to 1,400 each. In that case the two-attacker team ends ahead by about 1,777 HP versus 1,291 for three attackers. The comparison demonstrates the pressure and timing tradeoff within the assigned opportunities. Match win rates and how often actual battles resemble either pressure pattern remain **Hypothesis**. `MAIN:0x020C8098`, `OV19:0x02119CEC`, `OV19:0x02137B34`, `OV19:0x0211BF8C`, `OV19:0x0211D08C`, `OV19:0x02124468`.

## Verification

The calculation reads the original USA cartridge tables. Matched 1,340 instruction words for the common receiver, healing switch, team urgency, manual and AI recipient selection, Resurrection, TP checks and timers. The bench results come from a frame-window calculation. A live benchmark would record each launch, actual hit, effective heal, KO and active update count in the same arena and matchup.

