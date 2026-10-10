# USA YDIE evolution chart

This chart lists all 216 named species, eight egg descriptors, and 477 ordered forward rows from the verified USA cartridge. The SHA-256 is `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02`. **Confirmed** means the row or shared rule follows from the cartridge and the cited evaluator. Numeric species IDs distinguish Digimon with the same displayed name. Species #187 is listed as **Vikemon (in-game: PileVolcanomon)**; the cartridge text bank uses the in-game name.

[Shared rules](#reading-the-rows) · [Eggs](#eggs) · [In-Training I](#in-training-i) · [In-Training II](#in-training-ii) · [Rookie](#rookie) · [Champion](#champion) · [Ultimate](#ultimate) · [Mega](#mega) · [FAQ discrepancies](#faq-discrepancies)

## Reading the rows

The ROM initializer at `MAIN:0x02098F88` copies 179 headers from source and destination literal pairs starting at `MAIN:0x02099AC0` into `MAIN:0x020E0620`. The evaluator scans 0x3C-byte rows in the order shown. All 477 rows advance one stage. The first qualifying row goes to the rank and roster check. Failing either gate takes that branch rather than trying the next row. The displayed target can later change through memory. `OV18:0x0211A2B4`, `OV18:0x0211A8B8`, `OV18:0x0211A994`, `OV18:0x0211AA34`, `OV18:0x0211ACE0`.

- **Event or elapsed** covers the 323 type-0 rows. An eligible training or first-idle event can use them at any growth. The elapsed evaluator also checks these rows. **Elapsed only** covers the 154 type-1 rows. It needs growth strictly above the current age limit and checks only that row's reversion and penalty fields. `OV18:0x02121AC4`, `OV18:0x0211F5CC`, `OV18:0x0211F4E8`, `OV18:0x0211F560`, `OV18:0x0211A308`, `OV18:0x0211A36C`.
- **Growth and eligibility.** Source descriptor `MAIN:0x020C1978` plus ID × 0x84 stores the base limit at +0x28. A previously granted extension changes the limit by stage. The extended limits for In-Training I, In-Training II, Rookie, Champion and Ultimate are 5,760, 11,520, 17,280, 24,480 and 30,240. The age call requires a running clock, raising scene state 2–8, an eligible actor update, and clear message/UI gates. Its time helper rejects 21:30 through 21:59. `OV18:0x021192DC`, `OV18:0x02119308`, `OV18:0x0212F830`, `OV18:0x0211F4DC`, `OV18:0x0211F4F0`, `OV18:0x0211E698`.
- **Additional tests are cumulative.** A dash means every applicable per-row threshold is disabled. Ordinary rows use 11 hidden development fields at route +0x06 through +0x1A in this order: Vaccine, Data, Virus, Dragon, Beast, Aquatic, Bird, InsectPlant, Holy, Dark, Machine. All nonzero minima accept equality. The six combat stats and five resistances have percentage-check code at +0x1C through +0x30, with a baseline from the candidate species rating and `MAIN:0x020CA60C`. All 477 rows have zeros in those fields. The evaluator has no per-row nature check. `OV18:0x0211A378`, `OV18:0x0211A504`, `OV18:0x0211A794`.
- **Battles, ratio and care.** +0x32 is the minimum counted battles. +0x34 is the minimum win percentage, inclusive, and positive thresholds fail with zero recorded battles. +0x36 is the minimum egg reversions. Nonzero +0x38 means a maximum penalty count on a type-0 row, or a minimum on type 1. Both sides accept equality. All +0x3A halfwords are zero. `OV18:0x0211A7D4`, `OV18:0x0211A824`, `OV18:0x0211A864`, `OV18:0x0211A870`, `OV18:0x0211A894`, `OV18:0x0211A324`, `OV18:0x0211A348`.
- **Rank and Memory.** Minimum rank and target G apply to the original qualifying candidate. Count the G of other listed Digimon, excluding the source. Add target G. The sum must be at most the current rank's cap. The target cost is its species descriptor byte +0x1D. A rank-blocked event can grant an unused extension. The elapsed rank-blocked branch requires score ≥50 and can request forced reversion if the extension was already spent. `MAIN:0x020E324C`, `MAIN:0x020E323C`, `OV18:0x0211A91C`, `OV18:0x0211A994`, `OV18:0x0211AA34`.

### Rank gates

| Tamer rank | Highest ordinary target stage | Roster Memory |
| --- | --- | ---: |
| Green | Rookie | 64 G |
| Blue | Rookie | 74 G |
| Red | Champion | 96 G |
| White | Champion | 112 G |
| Bronze | Ultimate | 160 G |
| Silver | Ultimate | 168 G |
| Gold | Mega | 180 G |
| Platinum | Mega | 192 G |
| Champ | Mega | 200 G |
| Master | Mega | 200 G |

### Remembered Digimon, Memorivolution and reversion

The elapsed evaluator reads the newest and older history entries for the next stage. If a row passes rank and Memory and the newest entry is empty, the row's target stays selected. If only the newest is populated, even C6 picks it and odd C6 keeps the row's target. With both entries, C6 modulo 3 picks older, newest, or the row's target for 0, 1, or 2. The rank and Memory test uses the initial target's cost, and the replacement is committed without a second test. When no row qualifies in a nonempty route table, the newest history entry can supply the target directly without that rank and Memory gate. The source with an empty header and Mega exits bypass this memory search. `OV18:0x0211A2D8`, `OV18:0x0211AA94`, `OV18:0x0211AB4C`, `OV18:0x0211ACEC`, `OV18:0x0211AD7C`.

If an eligible elapsed check yields no evolution or extension, ordinary reversion can produce an egg for Ultimate, Mega, or a Digimon with at least ten battles. A forced reversion also uses the egg outcome. Earlier Digimon with fewer battles can be removed on the ordinary path. The egg ID is 1 + min(previous reversion count, 6). The counter then increases up to 100. A separate dying timer can reach the same ordinary handler. `OV18:0x0211F56C`, `OV18:0x0211F590`, `OV18:0x0211E048`, `OV18:0x0211E06C`, `OV18:0x0211E0D8`, `OV18:0x021237F8`. [Lifecycle details](lifespan-and-growth.md)

## Eggs

The hatch selector reads the saved In-Training I history slots. With only the newest filled, it selects that Digimon. With both filled, it selects older for even t or newest for odd t, where t = floor(32766 × r / 102) and r comes from RNG channel 0x26 + physical roster slot. If newest is empty, it selects ID 8 + t modulo 20, even if older is filled. This fallback pool includes eight In-Training II IDs. Ordinary reversion produces IDs 1–7. ID 0 is included as a cartridge descriptor. `OV18:0x02118E84`, `OV18:0x021195A0`, `OV18:0x0211E908`, `OV18:0x0211E950`, `OV18:0x0211E984`. The ordinary rank and Memory check belongs to the forward evaluator.

| Source | Hatch trigger | Label | Evidence |
| --- | --- | --- | --- |
| Egg ID 0 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1978`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 1 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C19FC`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 2 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1A80`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 3 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1B04`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 4 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1B88`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 5 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1C0C`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 6 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1C90`, `OV18:0x02124354`, `OV18:0x0211E908` |
| Egg ID 7 | Growth >60 or three accepted short taps | Confirmed | `MAIN:0x020C1D14`, `OV18:0x02124354`, `OV18:0x0211E908` |

The empty-newest hatch pool uses the following IDs in remainder order.

| ID | USA Digimon | Stage | ID | USA Digimon | Stage |
| ---: | --- | --- | ---: | --- | --- |
| 8 | Zurumon | In-Training I | 18 | Yuramon | In-Training I |
| 9 | Choromon | In-Training I | 19 | Petitmon | In-Training I |
| 10 | Nyokimon | In-Training I | 20 | Kapurimon | In-Training II |
| 11 | Pabumon | In-Training I | 21 | Koromon | In-Training II |
| 12 | Pichimon | In-Training I | 22 | Tanemon | In-Training II |
| 13 | Punimon | In-Training I | 23 | Tsunomon | In-Training II |
| 14 | Botamon | In-Training I | 24 | Tokomon | In-Training II |
| 15 | Poyomon | In-Training I | 25 | Nyaromon | In-Training II |
| 16 | Mokumon | In-Training I | 26 | Pagumon | In-Training II |
| 17 | YukimiBotamon | In-Training I | 27 | Yokomon | In-Training II |

## In-Training I

12 species. The elapsed check uses growth >1440 before any extension.

| From | Order | Proposed Digimon | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| Zurumon (8) | 1 | Kapurimon (20) | Event or elapsed | Green | 14 | Machine AP ≥20 | Confirmed · `MAIN:0x020A6C8C` | — |
| Zurumon (8) | 2 | Pagumon (26) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A6CC8` | V1.1 thresholds L162 |
| Zurumon (8) | 3 | Motimon (30) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A6D04` | — |
| Choromon (9) | 1 | Pagumon (26) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A6D40` | V1.1 order |
| Choromon (9) | 2 | Motimon (30) | Event or elapsed | Green | 12 | Machine AP ≥20 | Confirmed · `MAIN:0x020A6D7C` | V1.1 order |
| Choromon (9) | 3 | Kapurimon (20) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A6DB8` | V1.1 order |
| Nyokimon (10) | 1 | Yokomon (27) | Event or elapsed | Green | 12 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A722C` | V1.1 order |
| Nyokimon (10) | 2 | Koromon (21) | Event or elapsed | Green | 12 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A7268` | V1.1 order |
| Nyokimon (10) | 3 | Tanemon (22) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A72A4` | V1.1 order |
| Pabumon (11) | 1 | Motimon (30) | Event or elapsed | Green | 12 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A6DF4` | V1.1 order |
| Pabumon (11) | 2 | Yokomon (27) | Event or elapsed | Green | 12 | Bird AP ≥20 | Confirmed · `MAIN:0x020A6E30` | V1.1 order |
| Pabumon (11) | 3 | Tanemon (22) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A6E6C` | V1.1 order |
| Pichimon (12) | 1 | Bukamon (28) | Event or elapsed | Green | 12 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A6EA8` | V1.1 order |
| Pichimon (12) | 2 | Tsunomon (23) | Event or elapsed | Green | 12 | Beast AP ≥20 | Confirmed · `MAIN:0x020A6EE4` | V1.1 order |
| Pichimon (12) | 3 | Tokomon (24) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A6F20` | V1.1 order |
| Punimon (13) | 1 | Bukamon (28) | Event or elapsed | Green | 12 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A6F5C` | V1.1 order |
| Punimon (13) | 2 | Nyaromon (25) | Event or elapsed | Green | 12 | Beast AP ≥20 | Confirmed · `MAIN:0x020A6F98` | V1.1 order |
| Punimon (13) | 3 | DemiMeramon (29) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A6FD4` | V1.1 order |
| Botamon (14) | 1 | Tokomon (24) | Event or elapsed | Green | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A7010` | V1.1 order |
| Botamon (14) | 2 | Pagumon (26) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A704C` | V1.1 order |
| Botamon (14) | 3 | Koromon (21) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A7088` | V1.1 order |
| Poyomon (15) | 1 | Tokomon (24) | Event or elapsed | Green | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A911C` | V1.1 order |
| Poyomon (15) | 2 | Bukamon (28) | Event or elapsed | Green | 12 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A9158` | V1.1 order |
| Poyomon (15) | 3 | Nyaromon (25) | Event or elapsed | Green | 12 | Beast AP ≥20 | Confirmed · `MAIN:0x020A9194` | V1.1 order |
| Poyomon (15) | 4 | Motimon (30) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A91D0` | V1.1 order |
| Mokumon (16) | 1 | Kapurimon (20) | Event or elapsed | Green | 14 | Machine AP ≥20 | Confirmed · `MAIN:0x020A920C` | — |
| Mokumon (16) | 2 | Koromon (21) | Event or elapsed | Green | 12 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A9248` | — |
| Mokumon (16) | 3 | Sunmon (32) | Event or elapsed | Green | 12 | Holy AP ≥20 | Confirmed · `MAIN:0x020A9284` | — |
| Mokumon (16) | 4 | DemiMeramon (29) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A92C0` | — |
| YukimiBotamon (17) | 1 | Tsunomon (23) | Event or elapsed | Green | 12 | Beast AP ≥20 | Confirmed · `MAIN:0x020A70C4` | V1.1 order |
| YukimiBotamon (17) | 2 | Moonmon (33) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A7100` | V1.1 order |
| YukimiBotamon (17) | 3 | Nyaromon (25) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A713C` | V1.1 order |
| Yuramon (18) | 1 | DemiMeramon (29) | Event or elapsed | Green | 12 | Machine AP ≥20 | Confirmed · `MAIN:0x020A7178` | V1.1 order |
| Yuramon (18) | 2 | Koromon (21) | Event or elapsed | Green | 12 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A71B4` | V1.1 order |
| Yuramon (18) | 3 | Tanemon (22) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A71F0` | V1.1 order |
| Petitmon (19) | 1 | Bebydomon (31) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A353C` | — |

## In-Training II

14 species. The elapsed check uses growth >5760 before any extension.

| From | Order | Proposed Digimon | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| Kapurimon (20) | 1 | Armadillomon (35) | Event or elapsed | Green | 16 | Battles ≥3 | Confirmed · `MAIN:0x020A92FC` | — |
| Kapurimon (20) | 2 | Gotsumon (45) | Event or elapsed | Green | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A9338` | — |
| Kapurimon (20) | 3 | ToyAgumon (50) | Event or elapsed | Green | 14 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A9374` | — |
| Kapurimon (20) | 4 | Hagurumon (52) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A93B0` | — |
| Koromon (21) | 1 | Veemon (70) | Event or elapsed | Green | 14 | Dragon AP ≥20, Battles ≥3 | Confirmed · `MAIN:0x020A9B6C` | V1.1 order |
| Koromon (21) | 2 | SnowAgumon (61) | Event or elapsed | Green | 14 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A9BA8` | V1.1 order |
| Koromon (21) | 3 | BlackAgumon (66) | Event or elapsed | Green | 14 | Dark AP ≥20 | Confirmed · `MAIN:0x020A9BE4` | V1.1 order |
| Koromon (21) | 4 | Agumon (34) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A9C20` | V1.1 order |
| Koromon (21) | 5 | ToyAgumon (50) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9C5C` | V1.1 order |
| Tanemon (22) | 1 | Floramon (59) | Event or elapsed | Green | 14 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A93EC` | V1.1 order |
| Tanemon (22) | 2 | Aruraumon (68) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A9428` | V1.1 order |
| Tanemon (22) | 3 | Mushroomon (60) | Elapsed only | Green | 14 | Penalties ≥3 | Confirmed · `MAIN:0x020A9464` | V1.1 order · V1.1 trigger L227 |
| Tanemon (22) | 4 | Palmon (54) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A94A0` | V1.1 order |
| Tsunomon (23) | 1 | Gaomon (38) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A94DC` | V1.1 order |
| Tsunomon (23) | 2 | Gabumon (40) | Event or elapsed | Green | 14 | Beast AP ≥20 | Confirmed · `MAIN:0x020A9518` | V1.1 order |
| Tsunomon (23) | 3 | Psychemon (67) | Event or elapsed | Green | 14 | Data AP ≥10 | Confirmed · `MAIN:0x020A9554` | V1.1 order · V1.1 thresholds L222 |
| Tsunomon (23) | 4 | Elecmon (36) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9590` | V1.1 order |
| Tokomon (24) | 1 | Veemon (70) | Event or elapsed | Green | 14 | Dragon AP ≥20, Battles ≥3 | Confirmed · `MAIN:0x020A95CC` | V1.1 order |
| Tokomon (24) | 2 | Tapirmon (51) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A9608` | V1.1 order |
| Tokomon (24) | 3 | Terriermon (48) | Event or elapsed | Green | 14 | Beast AP ≥20 | Confirmed · `MAIN:0x020A9644` | V1.1 order |
| Tokomon (24) | 4 | Patamon (53) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A9680` | V1.1 order |
| Nyaromon (25) | 1 | Terriermon (48) | Event or elapsed | Green | 14 | Beast AP ≥20 | Confirmed · `MAIN:0x020A96BC` | V1.1 order |
| Nyaromon (25) | 2 | Salamon (58) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A96F8` | V1.1 order |
| Nyaromon (25) | 3 | Gizamon (42) | Event or elapsed | Green | 14 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A9734` | V1.1 order |
| Nyaromon (25) | 4 | Renamon (62) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9770` | V1.1 order |
| Pagumon (26) | 1 | Gazimon (39) | Event or elapsed | Green | 16 | Beast AP ≥30 | Confirmed · `MAIN:0x020A97AC` | V1.1 order · V1.1 thresholds L204 |
| Pagumon (26) | 2 | DemiDevimon (55) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A97E8` | V1.1 order · V1.1 thresholds L207 |
| Pagumon (26) | 3 | Goburimon (46) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A9824` | V1.1 order |
| Pagumon (26) | 4 | Tsukaimon (69) | Elapsed only | Green | 12 | — | Confirmed · `MAIN:0x020A9860` | V1.1 order |
| Yokomon (27) | 1 | Falcomon (57) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A989C` | V1.1 order |
| Yokomon (27) | 2 | Floramon (59) | Event or elapsed | Green | 14 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A98D8` | V1.1 order |
| Yokomon (27) | 3 | DemiDevimon (55) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A9914` | V1.1 order |
| Yokomon (27) | 4 | Biyomon (56) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9950` | V1.1 order |
| Bukamon (28) | 1 | Gomamon (47) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A998C` | V1.1 order |
| Bukamon (28) | 2 | Kamemon (41) | Event or elapsed | Green | 14 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A99C8` | V1.1 order |
| Bukamon (28) | 3 | SnowAgumon (61) | Event or elapsed | Green | 14 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A9A04` | V1.1 order · V1.1 trigger L197 |
| Bukamon (28) | 4 | Gizamon (42) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9A40` | V1.1 order |
| DemiMeramon (29) | 1 | Guilmon (71) | Event or elapsed | Green | 14 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A9A7C` | V1.1 order |
| DemiMeramon (29) | 2 | Coronamon (64) | Event or elapsed | Green | 14 | Battles ≥4 | Confirmed · `MAIN:0x020A9AB8` | V1.1 order |
| DemiMeramon (29) | 3 | DemiDevimon (55) | Event or elapsed | Green | 12 | Dark AP ≥20 | Confirmed · `MAIN:0x020A9AF4` | V1.1 order |
| DemiMeramon (29) | 4 | Candlemon (43) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A9B30` | V1.1 order |
| Motimon (30) | 1 | Kamemon (41) | Event or elapsed | Green | 14 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A72E0` | V1.1 order |
| Motimon (30) | 2 | Tentomon (49) | Event or elapsed | Green | 14 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A731C` | V1.1 order |
| Motimon (30) | 3 | Kunemon (44) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A7358` | V1.1 order |
| Bebydomon (31) | 1 | Otamamon (37) | Elapsed only | Green | 14 | Penalties ≥3 | Confirmed · `MAIN:0x020A4130` | V1.1 trigger L186 |
| Bebydomon (31) | 2 | Dracomon (63) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A416C` | — |
| Sunmon (32) | 1 | Guilmon (71) | Event or elapsed | Green | 14 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A7394` | V1.1 order |
| Sunmon (32) | 2 | Salamon (58) | Event or elapsed | Green | 14 | Dark AP ≥20 | Confirmed · `MAIN:0x020A73D0` | V1.1 order · V1.1 thresholds L176 |
| Sunmon (32) | 3 | Coronamon (64) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A740C` | V1.1 order |
| Moonmon (33) | 1 | BlackAgumon (66) | Event or elapsed | Green | 14 | Battles ≥3 | Confirmed · `MAIN:0x020A7448` | V1.1 order |
| Moonmon (33) | 2 | Gazimon (39) | Event or elapsed | Green | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A7484` | V1.8 species/AP · V1.1 order · V1.1 thresholds L182 |
| Moonmon (33) | 3 | Lunamon (65) | Elapsed only | Green | 14 | — | Confirmed · `MAIN:0x020A74C0` | V1.1 order |

## Rookie

38 species. The elapsed check uses growth >11520 before any extension.

| From | Order | Proposed Digimon | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| Agumon (34) | 1 | GeoGreymon (96) | Event or elapsed | Red | 16 | Dragon AP ≥20, Battles ≥6 | Confirmed · `MAIN:0x020A830C` | V1.1 order |
| Agumon (34) | 2 | Greymon (87) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8348` | V1.1 order |
| Agumon (34) | 3 | Sukamon (98) | Elapsed only | Red | 14 | Penalties ≥4 | Confirmed · `MAIN:0x020A8384` | V1.1 order · V1.1 trigger L250 |
| Agumon (34) | 4 | Tyrannomon (102) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A83C0` | V1.1 order |
| Armadillomon (35) | 1 | Monochromon (115) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A74FC` | V1.1 order |
| Armadillomon (35) | 2 | Shellmon (95) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A7538` | V1.1 order |
| Armadillomon (35) | 3 | Ankylomon (72) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A7574` | V1.1 order |
| Armadillomon (35) | 4 | Tortomon (107) | Elapsed only | Red | 18 | — | Confirmed · `MAIN:0x020A75B0` | V1.1 order |
| Elecmon (36) | 1 | Kyubimon (86) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A75EC` | V1.1 order |
| Elecmon (36) | 2 | Thundermon (94) | Event or elapsed | Red | 14 | Machine AP ≥20 | Confirmed · `MAIN:0x020A7628` | V1.1 order |
| Elecmon (36) | 3 | Centarumon (92) | Event or elapsed | Red | 16 | Battles ≥4 | Confirmed · `MAIN:0x020A7664` | V1.1 order |
| Elecmon (36) | 4 | RedVegiemon (122) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A76A0` | V1.1 order |
| Otamamon (37) | 1 | Gesomon (91) | Event or elapsed | Red | 18 | Battles ≥4 | Confirmed · `MAIN:0x020A41A8` | V1.1 order |
| Otamamon (37) | 2 | Gekomon (90) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A41E4` | V1.1 order |
| Otamamon (37) | 3 | Raremon (120) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A4220` | V1.1 order |
| Gaomon (38) | 1 | GaoGamon (79) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A425C` | V1.1 order |
| Gaomon (38) | 2 | Centarumon (92) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A4298` | V1.1 order |
| Gaomon (38) | 3 | Gargomon (81) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A42D4` | V1.1 order |
| Gazimon (39) | 1 | Devidramon (104) | Event or elapsed | Red | 18 | Dark AP ≥20, Battles ≥6 | Confirmed · `MAIN:0x020A76DC` | V1.1 order |
| Gazimon (39) | 2 | Garurumon (Virus) (83) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A7718` | V1.1 order |
| Gazimon (39) | 3 | Numemon (108) | Elapsed only | Red | 14 | Penalties ≥4 | Confirmed · `MAIN:0x020A7754` | V1.1 order · V1.1 trigger L309 |
| Gazimon (39) | 4 | Lynxmon (119) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7790` | V1.1 order |
| Gabumon (40) | 1 | Ikkakumon (73) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A77CC` | V1.1 order |
| Gabumon (40) | 2 | Garurumon (Virus) (83) | Event or elapsed | Red | 16 | Virus AP ≥20 | Confirmed · `MAIN:0x020A7808` | V1.1 order |
| Gabumon (40) | 3 | Gururumon (128) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A7844` | V1.1 order |
| Gabumon (40) | 4 | Garurumon (Vaccine) (82) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7880` | V1.1 order |
| Kamemon (41) | 1 | Ikkakumon (73) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A78BC` | V1.1 order |
| Kamemon (41) | 2 | Tortomon (107) | Event or elapsed | Red | 18 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A78F8` | V1.1 order |
| Kamemon (41) | 3 | Icemon (133) | Event or elapsed | Red | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A7934` | V1.1 order |
| Kamemon (41) | 4 | Shellmon (95) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7970` | V1.1 order |
| Gizamon (42) | 1 | Devidramon (104) | Event or elapsed | Red | 18 | Battles ≥6 | Confirmed · `MAIN:0x020A79AC` | V1.1 order · V1.8 target |
| Gizamon (42) | 2 | Seadramon (97) | Event or elapsed | Red | 18 | Dark AP ≥20 | Confirmed · `MAIN:0x020A79E8` | V1.1 order · V1.8 target |
| Gizamon (42) | 3 | Shellmon (95) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A7A24` | V1.1 order · V1.8 target |
| Gizamon (42) | 4 | Gesomon (91) | Elapsed only | Red | 18 | — | Confirmed · `MAIN:0x020A7A60` | V1.1 order · V1.8 target |
| Candlemon (43) | 1 | Meramon (113) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A7A9C` | V1.1 order |
| Candlemon (43) | 2 | Clockmon (88) | Event or elapsed | Red | 16 | Machine AP ≥20, Reversions ≥1 | Confirmed · `MAIN:0x020A7AD8` | V1.1 order |
| Candlemon (43) | 3 | RedVegiemon (122) | Elapsed only | Red | 16 | Penalties ≥4 | Confirmed · `MAIN:0x020A7B14` | V1.1 order · V1.1 trigger L290 |
| Candlemon (43) | 4 | Lynxmon (119) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7B50` | V1.1 order |
| Kunemon (44) | 1 | Kabuterimon (80) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A7B8C` | V1.1 order |
| Kunemon (44) | 2 | RedVegiemon (122) | Event or elapsed | Red | 16 | Virus AP ≥10 | Confirmed · `MAIN:0x020A7BC8` | V1.1 order |
| Kunemon (44) | 3 | Thundermon (94) | Event or elapsed | Red | 14 | Machine AP ≥20 | Confirmed · `MAIN:0x020A7C04` | V1.1 order |
| Kunemon (44) | 4 | Vegiemon (111) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7C40` | V1.1 order |
| Gotsumon (45) | 1 | Guardromon (84) | Event or elapsed | Red | 18 | Battles ≥6 | Confirmed · `MAIN:0x020A7C7C` | V1.1 order |
| Gotsumon (45) | 2 | Starmon (99) | Event or elapsed | Red | 14 | Machine AP ≥20 | Confirmed · `MAIN:0x020A7CB8` | V1.1 order |
| Gotsumon (45) | 3 | Icemon (133) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A7CF4` | V1.1 order |
| Gotsumon (45) | 4 | Geremon (129) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7D30` | V1.1 order |
| Goburimon (46) | 1 | Devimon (105) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A7D6C` | V1.1 order |
| Goburimon (46) | 2 | Centarumon (92) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A7DA8` | V1.1 order |
| Goburimon (46) | 3 | Wizardmon (74) | Event or elapsed | Red | 14 | Data AP ≥10 | Confirmed · `MAIN:0x020A7DE4` | V1.1 order |
| Goburimon (46) | 4 | Ogremon (78) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7E20` | V1.1 order |
| Gomamon (47) | 1 | Ikkakumon (73) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A7E5C` | V1.1 order |
| Gomamon (47) | 2 | Frigimon (116) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A7E98` | V1.1 order |
| Gomamon (47) | 3 | Gururumon (128) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A7ED4` | V1.1 order |
| Gomamon (47) | 4 | Mojyamon (114) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A7F10` | V1.1 order |
| Terriermon (48) | 1 | Darcmon (100) | Event or elapsed | Red | 16 | Holy AP ≥20 | Confirmed · `MAIN:0x020A7F4C` | V1.1 order |
| Terriermon (48) | 2 | Gargomon (81) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A7F88` | V1.1 order |
| Terriermon (48) | 3 | Unimon (117) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A7FC4` | V1.1 order |
| Terriermon (48) | 4 | Gatomon (103) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8000` | V1.1 order |
| Tentomon (49) | 1 | Kabuterimon (80) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A803C` | V1.1 order |
| Tentomon (49) | 2 | Kuwagamon (89) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A8078` | V1.1 order |
| Tentomon (49) | 3 | Woodmon (75) | Elapsed only | Red | 16 | Penalties ≥4 | Confirmed · `MAIN:0x020A80B4` | V1.1 order · V1.1 trigger L391 |
| Tentomon (49) | 4 | Togemon (106) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A80F0` | V1.1 order |
| ToyAgumon (50) | 1 | Meramon (113) | Event or elapsed | Red | 16 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A812C` | V1.1 order |
| ToyAgumon (50) | 2 | Clockmon (88) | Event or elapsed | Red | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A8168` | V1.1 order |
| ToyAgumon (50) | 3 | Starmon (99) | Event or elapsed | Red | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A81A4` | V1.1 order |
| ToyAgumon (50) | 4 | Sukamon (98) | Elapsed only | Red | 14 | — | Confirmed · `MAIN:0x020A81E0` | V1.1 order |
| Tapirmon (51) | 1 | Darcmon (100) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A821C` | V1.1 order |
| Tapirmon (51) | 2 | Socerimon (130) | Event or elapsed | Red | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A8258` | V1.1 order |
| Tapirmon (51) | 3 | Unimon (117) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A8294` | V1.1 order |
| Tapirmon (51) | 4 | Bakemon (109) | Elapsed only | Red | 12 | — | Confirmed · `MAIN:0x020A82D0` | V1.1 order |
| Hagurumon (52) | 1 | Guardromon (84) | Event or elapsed | Red | 18 | Battles ≥6 | Confirmed · `MAIN:0x020A83FC` | V1.1 order |
| Hagurumon (52) | 2 | Clockmon (88) | Event or elapsed | Red | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A8438` | V1.1 order |
| Hagurumon (52) | 3 | Bakemon (109) | Elapsed only | Red | 12 | Penalties ≥4 | Confirmed · `MAIN:0x020A8474` | V1.1 order · V1.1 trigger L413 |
| Hagurumon (52) | 4 | Starmon (99) | Elapsed only | Red | 14 | — | Confirmed · `MAIN:0x020A84B0` | V1.1 order |
| Patamon (53) | 1 | Angemon (77) | Event or elapsed | Red | 14 | Battles ≥6 | Confirmed · `MAIN:0x020A84EC` | V1.1 order |
| Patamon (53) | 2 | Wizardmon (74) | Event or elapsed | Red | 14 | Data AP ≥10 | Confirmed · `MAIN:0x020A8528` | V1.1 order |
| Patamon (53) | 3 | Centarumon (92) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A8564` | V1.1 order |
| Patamon (53) | 4 | Kyubimon (86) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A85A0` | V1.1 order |
| Palmon (54) | 1 | Kiwimon (85) | Event or elapsed | Red | 16 | Bird AP ≥20 | Confirmed · `MAIN:0x020A85DC` | V1.1 order |
| Palmon (54) | 2 | Togemon (106) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A8618` | V1.1 order |
| Palmon (54) | 3 | Sukamon (98) | Elapsed only | Red | 14 | Penalties ≥4 | Confirmed · `MAIN:0x020A8654` | V1.1 order · V1.1 trigger L421 |
| Palmon (54) | 4 | Vegiemon (111) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8690` | V1.1 order |
| DemiDevimon (55) | 1 | Devimon (105) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A4310` | V1.1 order |
| DemiDevimon (55) | 2 | Saberdramon (132) | Event or elapsed | Red | 16 | Dark AP ≥20 | Confirmed · `MAIN:0x020A434C` | V1.1 order |
| DemiDevimon (55) | 3 | Bakemon (109) | Elapsed only | Red | 12 | — | Confirmed · `MAIN:0x020A4388` | V1.1 order |
| Biyomon (56) | 1 | Airdramon (76) | Event or elapsed | Red | 16 | Dragon AP ≥20, Battles ≥6 | Confirmed · `MAIN:0x020A86CC` | V1.1 order |
| Biyomon (56) | 2 | Birdramon (110) | Event or elapsed | Red | 16 | Bird AP ≥20 | Confirmed · `MAIN:0x020A8708` | V1.1 order · V1.1 thresholds L385 |
| Biyomon (56) | 3 | Saberdramon (132) | Event or elapsed | Red | 16 | Dark AP ≥20 | Confirmed · `MAIN:0x020A8744` | V1.1 order |
| Biyomon (56) | 4 | Akatorimon (131) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8780` | V1.1 order |
| Falcomon (57) | 1 | Peckmon (112) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A87BC` | V1.1 order |
| Falcomon (57) | 2 | Airdramon (76) | Event or elapsed | Red | 16 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A87F8` | V1.1 order |
| Falcomon (57) | 3 | Bakemon (109) | Elapsed only | Red | 12 | Penalties ≥4 | Confirmed · `MAIN:0x020A8834` | V1.1 order · V1.1 trigger L379 |
| Falcomon (57) | 4 | Saberdramon (132) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8870` | V1.1 order |
| Salamon (58) | 1 | Angemon (77) | Event or elapsed | Red | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A88AC` | V1.1 order |
| Salamon (58) | 2 | Darcmon (100) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A88E8` | V1.1 order |
| Salamon (58) | 3 | Unimon (117) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A8924` | V1.1 order |
| Salamon (58) | 4 | Gatomon (103) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8960` | V1.1 order |
| Floramon (59) | 1 | Youkomon (118) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A899C` | V1.1 order |
| Floramon (59) | 2 | Togemon (106) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A89D8` | V1.1 order |
| Floramon (59) | 3 | Angemon (77) | Event or elapsed | Red | 14 | Holy AP ≥20 | Confirmed · `MAIN:0x020A8A14` | V1.1 order |
| Floramon (59) | 4 | Vegiemon (111) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8A50` | V1.1 order |
| Mushroomon (60) | 1 | Kuwagamon (89) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A43C4` | V1.1 order |
| Mushroomon (60) | 2 | Woodmon (75) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A4400` | V1.1 order |
| Mushroomon (60) | 3 | RedVegiemon (122) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A443C` | V1.1 order |
| SnowAgumon (61) | 1 | IceDevimon (127) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8A8C` | — |
| SnowAgumon (61) | 2 | Seadramon (97) | Event or elapsed | Red | 18 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A8AC8` | — |
| SnowAgumon (61) | 3 | Bakemon (109) | Elapsed only | Red | 12 | Penalties ≥4 | Confirmed · `MAIN:0x020A8B04` | V1.1 trigger L355 |
| SnowAgumon (61) | 4 | Frigimon (116) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8B40` | — |
| Renamon (62) | 1 | Leomon (121) | Event or elapsed | Red | 16 | Battles ≥6, Reversions ≥1 | Confirmed · `MAIN:0x020A8B7C` | V1.1 order |
| Renamon (62) | 2 | Youkomon (118) | Event or elapsed | Red | 16 | Dark AP ≥20 | Confirmed · `MAIN:0x020A8BB8` | V1.1 order |
| Renamon (62) | 3 | Kyubimon (86) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A8BF4` | V1.1 order |
| Renamon (62) | 4 | Sukamon (98) | Elapsed only | Red | 14 | — | Confirmed · `MAIN:0x020A8C30` | V1.1 order |
| Dracomon (63) | 1 | Coredramon (Vaccine) (123) | Event or elapsed | Red | 16 | Vaccine AP ≥30, Battles ≥5 | Confirmed · `MAIN:0x020A4478` | — |
| Dracomon (63) | 2 | Coredramon (Virus) (124) | Event or elapsed | Red | 16 | Virus AP ≥30, Battles ≥5 | Confirmed · `MAIN:0x020A44B4` | — |
| Dracomon (63) | 3 | DarkTyrannomon (101) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A44F0` | — |
| Coronamon (64) | 1 | Meramon (113) | Event or elapsed | Red | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A452C` | V1.1 order |
| Coronamon (64) | 2 | Firamon (125) | Event or elapsed | Red | 18 | Battles ≥5 | Confirmed · `MAIN:0x020A4568` | V1.1 order |
| Coronamon (64) | 3 | Lynxmon (119) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A45A4` | V1.1 order |
| Lunamon (65) | 1 | Frigimon (116) | Event or elapsed | Red | 16 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A45E0` | V1.1 order |
| Lunamon (65) | 2 | Lekismon (126) | Event or elapsed | Red | 16 | Battles ≥5 | Confirmed · `MAIN:0x020A461C` | V1.1 order |
| Lunamon (65) | 3 | Gatomon (103) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A4658` | V1.1 order |
| BlackAgumon (66) | 1 | Devidramon (104) | Event or elapsed | Red | 18 | Dark AP ≥20 | Confirmed · `MAIN:0x020A8C6C` | V1.1 order |
| BlackAgumon (66) | 2 | Greymon (87) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8CA8` | V1.1 order |
| BlackAgumon (66) | 3 | DarkTyrannomon (101) | Event or elapsed | Red | 16 | Dragon AP ≥20 | Confirmed · `MAIN:0x020A8CE4` | V1.1 order |
| BlackAgumon (66) | 4 | Monochromon (115) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8D20` | V1.1 order |
| Psychemon (67) | 1 | Youkomon (118) | Event or elapsed | Red | 16 | Beast AP ≥20 | Confirmed · `MAIN:0x020A4694` | V1.1 order |
| Psychemon (67) | 2 | Gururumon (128) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A46D0` | V1.1 order |
| Psychemon (67) | 3 | Starmon (99) | Elapsed only | Red | 14 | — | Confirmed · `MAIN:0x020A470C` | V1.1 order |
| Aruraumon (68) | 1 | Youkomon (118) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8D5C` | V1.1 order |
| Aruraumon (68) | 2 | RedVegiemon (122) | Event or elapsed | Red | 16 | InsectPlant AP ≥20 | Confirmed · `MAIN:0x020A8D98` | V1.1 order |
| Aruraumon (68) | 3 | Kiwimon (85) | Event or elapsed | Red | 16 | Bird AP ≥20 | Confirmed · `MAIN:0x020A8DD4` | V1.1 order |
| Aruraumon (68) | 4 | Wizardmon (74) | Elapsed only | Red | 14 | — | Confirmed · `MAIN:0x020A8E10` | V1.1 order |
| Tsukaimon (69) | 1 | Devimon (105) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8E4C` | V1.1 order |
| Tsukaimon (69) | 2 | Saberdramon (132) | Event or elapsed | Red | 16 | Bird AP ≥20 | Confirmed · `MAIN:0x020A8E88` | V1.1 order |
| Tsukaimon (69) | 3 | Wizardmon (74) | Event or elapsed | Red | 14 | Dark AP ≥20 | Confirmed · `MAIN:0x020A8EC4` | V1.1 order |
| Tsukaimon (69) | 4 | Bakemon (109) | Elapsed only | Red | 12 | — | Confirmed · `MAIN:0x020A8F00` | V1.1 order |
| Veemon (70) | 1 | Seadramon (97) | Event or elapsed | Red | 18 | Aquatic AP ≥20 | Confirmed · `MAIN:0x020A8F3C` | V1.1 order |
| Veemon (70) | 2 | Veedramon (134) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A8F78` | V1.1 order |
| Veemon (70) | 3 | Raremon (120) | Elapsed only | Red | 16 | Penalties ≥4 | Confirmed · `MAIN:0x020A8FB4` | V1.1 order · V1.1 trigger L375 |
| Veemon (70) | 4 | Airdramon (76) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A8FF0` | V1.1 order |
| Guilmon (71) | 1 | Meramon (113) | Event or elapsed | Red | 16 | Machine AP ≥20 | Confirmed · `MAIN:0x020A902C` | V1.1 order |
| Guilmon (71) | 2 | Growlmon (135) | Event or elapsed | Red | 16 | Battles ≥6 | Confirmed · `MAIN:0x020A9068` | V1.1 order |
| Guilmon (71) | 3 | Geremon (129) | Elapsed only | Red | 16 | Penalties ≥4 | Confirmed · `MAIN:0x020A90A4` | V1.1 order · V1.1 trigger L283 |
| Guilmon (71) | 4 | DarkTyrannomon (101) | Elapsed only | Red | 16 | — | Confirmed · `MAIN:0x020A90E0` | V1.1 order |

## Champion

64 species. The elapsed check uses growth >17280 before any extension.

| From | Order | Proposed Digimon | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| Ankylomon (72) | 1 | Triceramon (152) | Event or elapsed | Bronze | 20 | Battles ≥8 | Confirmed · `MAIN:0x020A4748` | V1.1 order |
| Ankylomon (72) | 2 | Scorpiomon (137) | Event or elapsed | Bronze | 32 | Aquatic AP ≥30 | Confirmed · `MAIN:0x020A4784` | V1.1 order |
| Ankylomon (72) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A47C0` | V1.1 order |
| Ikkakumon (73) | 1 | Zudomon (147) | Event or elapsed | Bronze | 20 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A47FC` | V1.1 order · V1.8 50% equality |
| Ikkakumon (73) | 2 | Whamon (161) | Event or elapsed | Bronze | 32 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A4838` | V1.1 order |
| Ikkakumon (73) | 3 | Divermon (155) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4874` | V1.1 order |
| Wizardmon (74) | 1 | Phantomon (159) | Event or elapsed | Bronze | 14 | Dark AP ≥30 | Confirmed · `MAIN:0x020A6368` | V1.1 order |
| Wizardmon (74) | 2 | LadyDevimon (176) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A63A4` | V1.1 order |
| Wizardmon (74) | 3 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A63E0` | V1.1 order |
| Woodmon (75) | 1 | Piximon (158) | Event or elapsed | Bronze | 12 | Holy AP ≥40 | Confirmed · `MAIN:0x020A48B0` | V1.1 order |
| Woodmon (75) | 2 | Cherrymon (145) | Event or elapsed | Bronze | 24 | InsectPlant AP ≥40 | Confirmed · `MAIN:0x020A48EC` | V1.1 order |
| Woodmon (75) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4928` | V1.1 order |
| Airdramon (76) | 1 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Dragon AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A4964` | V1.1 order |
| Airdramon (76) | 2 | Parrotmon (154) | Event or elapsed | Bronze | 18 | Bird AP ≥40 | Confirmed · `MAIN:0x020A49A0` | V1.1 order |
| Airdramon (76) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A49DC` | V1.1 order |
| Angemon (77) | 1 | MagnaAngemon (162) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A4A18` | V1.1 order · V1.8 50% equality |
| Angemon (77) | 2 | Angewomon (140) | Event or elapsed | Bronze | 18 | Holy AP ≥40 | Confirmed · `MAIN:0x020A4A54` | V1.1 order |
| Angemon (77) | 3 | Piximon (158) | Elapsed only | Bronze | 12 | — | Confirmed · `MAIN:0x020A4A90` | V1.1 order |
| Ogremon (78) | 1 | WaruMonzaemon (177) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A4ACC` | V1.1 order |
| Ogremon (78) | 2 | Etemon (139) | Elapsed only | Bronze | 18 | Penalties ≥4 | Confirmed · `MAIN:0x020A4B08` | V1.1 order · V1.1 trigger L576 |
| Ogremon (78) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4B44` | V1.1 order |
| GaoGamon (79) | 1 | MachGaogamon (163) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A4B80` | V1.1 order |
| GaoGamon (79) | 2 | WereGarurumon (Vaccine) (178) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A4BBC` | V1.1 order |
| GaoGamon (79) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4BF8` | V1.1 order |
| Kabuterimon (80) | 1 | MegaKabuterimon (136) | Event or elapsed | Bronze | 24 | InsectPlant AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A4C34` | — |
| Kabuterimon (80) | 2 | Scorpiomon (137) | Event or elapsed | Bronze | 32 | Aquatic AP ≥30 | Confirmed · `MAIN:0x020A4C70` | — |
| Kabuterimon (80) | 3 | Cherrymon (145) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A4CAC` | — |
| Gargomon (81) | 1 | Rapidmon (174) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A4CE8` | V1.1 order |
| Gargomon (81) | 2 | BlackRapidmon (185) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A4D24` | V1.1 order |
| Gargomon (81) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4D60` | V1.1 order |
| Garurumon (Vaccine) (82) | 1 | WereGarurumon (Vaccine) (178) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A5DC8` | V1.1 order |
| Garurumon (Vaccine) (82) | 2 | Rapidmon (174) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A5E04` | V1.1 order |
| Garurumon (Vaccine) (82) | 3 | Monzaemon (171) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5E40` | V1.1 order |
| Garurumon (Virus) (83) | 1 | WereGarurumon (Virus) (179) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A4D9C` | V1.1 order |
| Garurumon (Virus) (83) | 2 | BlackRapidmon (185) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A4DD8` | V1.1 order |
| Garurumon (Virus) (83) | 3 | WaruMonzaemon (177) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4E14` | V1.1 order |
| Guardromon (84) | 1 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A4E50` | V1.1 order · V1.8 50% equality |
| Guardromon (84) | 2 | Andromon (138) | Event or elapsed | Bronze | 18 | Machine AP ≥40 | Confirmed · `MAIN:0x020A4E8C` | V1.1 order |
| Guardromon (84) | 3 | Big Mamemon (157) | Elapsed only | Bronze | 20 | — | Confirmed · `MAIN:0x020A4EC8` | V1.1 order |
| Kiwimon (85) | 1 | Parrotmon (154) | Event or elapsed | Bronze | 18 | Bird AP ≥40 | Confirmed · `MAIN:0x020A4F04` | V1.1 order |
| Kiwimon (85) | 2 | Garudamon (142) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A4F40` | V1.1 order |
| Kiwimon (85) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A4F7C` | V1.1 order |
| Kyubimon (86) | 1 | Monzaemon (171) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A4FB8` | V1.1 order |
| Kyubimon (86) | 2 | Garudamon (142) | Event or elapsed | Bronze | 18 | Bird AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A4FF4` | V1.1 order |
| Kyubimon (86) | 3 | Cherrymon (145) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A5030` | V1.1 order |
| Greymon (87) | 1 | MetalGreymon (Vaccine) (169) | Event or elapsed | Bronze | 20 | Battles ≥10 | Confirmed · `MAIN:0x020A506C` | V1.1 order |
| Greymon (87) | 2 | MetalGreymon (Virus) (168) | Event or elapsed | Bronze | 20 | Vaccine AP ≥30, Battles ≥8 | Confirmed · `MAIN:0x020A50A8` | V1.1 order |
| Greymon (87) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A50E4` | V1.1 order |
| Clockmon (88) | 1 | MetalTyrannomon (170) | Event or elapsed | Bronze | 18 | Dragon AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A5120` | V1.1 order |
| Clockmon (88) | 2 | Big Mamemon (157) | Event or elapsed | Bronze | 20 | Dark AP ≥40 | Confirmed · `MAIN:0x020A515C` | V1.1 order |
| Clockmon (88) | 3 | Mamemon (164) | Elapsed only | Bronze | 12 | — | Confirmed · `MAIN:0x020A5198` | V1.1 order |
| Kuwagamon (89) | 1 | Okuwamon (141) | Event or elapsed | Bronze | 24 | InsectPlant AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A3578` | — |
| Kuwagamon (89) | 2 | Cherrymon (145) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A35B4` | — |
| Gekomon (90) | 1 | Whamon (161) | Event or elapsed | Bronze | 32 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5828` | V1.1 order · V1.8 50% equality |
| Gekomon (90) | 2 | ShogunGekomon (151) | Event or elapsed | Bronze | 24 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A5864` | V1.1 order |
| Gekomon (90) | 3 | Divermon (155) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A58A0` | V1.1 order |
| Gesomon (91) | 1 | Dragomon (148) | Event or elapsed | Bronze | 24 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A51D4` | V1.1 order |
| Gesomon (91) | 2 | MegaSeadramon (166) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A5210` | V1.1 order |
| Gesomon (91) | 3 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A524C` | V1.1 order |
| Centarumon (92) | 1 | MachGaogamon (163) | Event or elapsed | Bronze | 18 | Beast AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A5288` | V1.1 order |
| Centarumon (92) | 2 | Andromon (138) | Event or elapsed | Bronze | 18 | Machine AP ≥40 | Confirmed · `MAIN:0x020A52C4` | V1.1 order |
| Centarumon (92) | 3 | Mammothmon (165) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A5300` | V1.1 order |
| Kokatorimon (93) | 1 | Parrotmon (154) | Event or elapsed | Bronze | 18 | Bird AP ≥40 | Confirmed · `MAIN:0x020A533C` | — |
| Kokatorimon (93) | 2 | Piximon (158) | Event or elapsed | Bronze | 12 | Holy AP ≥40 | Confirmed · `MAIN:0x020A5378` | — |
| Kokatorimon (93) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A53B4` | V1.1 omission L445–446 |
| Thundermon (94) | 1 | Knightmon (153) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A53F0` | — |
| Thundermon (94) | 2 | Big Mamemon (157) | Event or elapsed | Bronze | 20 | Machine AP ≥40 | Confirmed · `MAIN:0x020A542C` | — |
| Thundermon (94) | 3 | Mamemon (164) | Elapsed only | Bronze | 12 | — | Confirmed · `MAIN:0x020A5468` | — |
| Shellmon (95) | 1 | Triceramon (152) | Event or elapsed | Bronze | 20 | Battles ≥8 | Confirmed · `MAIN:0x020A54A4` | V1.1 order |
| Shellmon (95) | 2 | Scorpiomon (137) | Event or elapsed | Bronze | 32 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A54E0` | V1.1 order |
| Shellmon (95) | 3 | ShogunGekomon (151) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A551C` | V1.1 order |
| GeoGreymon (96) | 1 | RizeGreymon (173) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5558` | V1.1 order · V1.8 50% equality |
| GeoGreymon (96) | 2 | MetalGreymon (Vaccine) (169) | Event or elapsed | Bronze | 20 | Dragon AP ≥40 | Confirmed · `MAIN:0x020A5594` | V1.1 order |
| GeoGreymon (96) | 3 | Mammothmon (165) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A55D0` | V1.1 order |
| Seadramon (97) | 1 | Megadramon (167) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A560C` | V1.1 order |
| Seadramon (97) | 2 | MegaSeadramon (166) | Event or elapsed | Bronze | 18 | Aquatic AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A5648` | V1.1 order |
| Seadramon (97) | 3 | Dragomon (148) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A5684` | V1.1 order |
| Sukamon (98) | 1 | Etemon (139) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A56C0` | V1.1 order |
| Sukamon (98) | 2 | SuperStarmon (184) | Event or elapsed | Bronze | 16 | Machine AP ≥40 | Confirmed · `MAIN:0x020A56FC` | V1.1 order |
| Sukamon (98) | 3 | Garbagemon (143) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5738` | V1.1 order |
| Starmon (99) | 1 | SuperStarmon (184) | Event or elapsed | Bronze | 16 | Machine AP ≥40 | Confirmed · `MAIN:0x020A35F0` | — |
| Starmon (99) | 2 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A362C` | — |
| Darcmon (100) | 1 | Angewomon (140) | Event or elapsed | Bronze | 18 | Holy AP ≥40 | Confirmed · `MAIN:0x020A5774` | V1.1 order |
| Darcmon (100) | 2 | LadyDevimon (176) | Event or elapsed | Bronze | 18 | Dark AP ≥20, Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A57B0` | V1.1 order · V1.8 50% equality |
| Darcmon (100) | 3 | Piximon (158) | Elapsed only | Bronze | 12 | — | Confirmed · `MAIN:0x020A57EC` | V1.1 order |
| DarkTyrannomon (101) | 1 | MetalGreymon (Virus) (168) | Event or elapsed | Bronze | 20 | Dragon AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A58DC` | V1.1 order |
| DarkTyrannomon (101) | 2 | Megadramon (167) | Event or elapsed | Bronze | 18 | Machine AP ≥40, Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5918` | V1.1 order · V1.8 50% equality |
| DarkTyrannomon (101) | 3 | MetalTyrannomon (170) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5954` | V1.1 order |
| Tyrannomon (102) | 1 | MetalTyrannomon (170) | Event or elapsed | Bronze | 18 | Machine AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A5990` | V1.1 order |
| Tyrannomon (102) | 2 | MetalGreymon (Vaccine) (169) | Event or elapsed | Bronze | 20 | Battles ≥10 | Confirmed · `MAIN:0x020A59CC` | V1.1 order |
| Tyrannomon (102) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5A08` | V1.1 order |
| Gatomon (103) | 1 | MagnaAngemon (162) | Event or elapsed | Bronze | 18 | Holy AP ≥40 | Confirmed · `MAIN:0x020A5A44` | V1.1 order |
| Gatomon (103) | 2 | WereGarurumon (Vaccine) (178) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A5A80` | V1.1 order |
| Gatomon (103) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5ABC` | V1.1 order |
| Devidramon (104) | 1 | Megadramon (167) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5AF8` | V1.1 order · V1.8 50% equality |
| Devidramon (104) | 2 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Machine AP ≥40 | Confirmed · `MAIN:0x020A5B34` | V1.1 order |
| Devidramon (104) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5B70` | V1.1 order |
| Devimon (105) | 1 | LadyDevimon (176) | Event or elapsed | Bronze | 18 | Dark AP ≥40 | Confirmed · `MAIN:0x020A5BAC` | V1.1 order |
| Devimon (105) | 2 | SkullMeramon (149) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5BE8` | V1.1 order · V1.8 50% equality |
| Devimon (105) | 3 | Phantomon (159) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A5C24` | V1.1 order |
| Togemon (106) | 1 | Lillymon (175) | Event or elapsed | Bronze | 14 | InsectPlant AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A5C60` | V1.1 order |
| Togemon (106) | 2 | Piximon (158) | Event or elapsed | Bronze | 12 | Holy AP ≥40 | Confirmed · `MAIN:0x020A5C9C` | V1.1 order |
| Togemon (106) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5CD8` | V1.1 order |
| Tortomon (107) | 1 | Zudomon (147) | Event or elapsed | Bronze | 20 | Battles ≥8, Win ≥50% | Confirmed · `MAIN:0x020A5D14` | V1.1 order · V1.8 50% equality |
| Tortomon (107) | 2 | Scorpiomon (137) | Event or elapsed | Bronze | 32 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A5D50` | V1.1 order |
| Tortomon (107) | 3 | Triceramon (152) | Elapsed only | Bronze | 20 | — | Confirmed · `MAIN:0x020A5D8C` | V1.1 order · V1.1 target L629 |
| Numemon (108) | 1 | Whamon (161) | Event or elapsed | Bronze | 32 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A3668` | V1.1 order |
| Numemon (108) | 2 | Garbagemon (143) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A36A4` | V1.1 order |
| Bakemon (109) | 1 | SkullMeramon (149) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A36E0` | — |
| Bakemon (109) | 2 | Phantomon (159) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A371C` | — |
| Birdramon (110) | 1 | Garudamon (142) | Event or elapsed | Bronze | 18 | Battles ≥8 | Confirmed · `MAIN:0x020A5E7C` | V1.1 order |
| Birdramon (110) | 2 | Crowmon (172) | Event or elapsed | Bronze | 14 | Bird AP ≥40 | Confirmed · `MAIN:0x020A5EB8` | V1.1 order |
| Birdramon (110) | 3 | Parrotmon (154) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A5EF4` | V1.1 order |
| Vegiemon (111) | 1 | Cherrymon (145) | Event or elapsed | Bronze | 24 | InsectPlant AP ≥40 | Confirmed · `MAIN:0x020A5F30` | V1.1 order |
| Vegiemon (111) | 2 | MegaKabuterimon (136) | Event or elapsed | Bronze | 24 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A5F6C` | V1.1 order · V1.8 50% equality |
| Vegiemon (111) | 3 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A5FA8` | V1.1 order |
| Peckmon (112) | 1 | Crowmon (172) | Event or elapsed | Bronze | 14 | Bird AP ≥40 | Confirmed · `MAIN:0x020A5FE4` | V1.1 order |
| Peckmon (112) | 2 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Machine AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A6020` | V1.1 order |
| Peckmon (112) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A605C` | V1.1 order |
| Meramon (113) | 1 | SkullMeramon (149) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A6098` | V1.1 order · V1.8 50% equality |
| Meramon (113) | 2 | BlueMeramon (186) | Event or elapsed | Bronze | 16 | Machine AP ≥40 | Confirmed · `MAIN:0x020A60D4` | V1.1 order |
| Meramon (113) | 3 | Etemon (139) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A6110` | V1.1 order |
| Mojyamon (114) | 1 | BlueMeramon (186) | Event or elapsed | Bronze | 16 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A614C` | V1.1 order |
| Mojyamon (114) | 2 | Mammothmon (165) | Event or elapsed | Bronze | 24 | Beast AP ≥40 | Confirmed · `MAIN:0x020A6188` | V1.1 order |
| Mojyamon (114) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A61C4` | V1.1 order |
| Monochromon (115) | 1 | Triceramon (152) | Event or elapsed | Bronze | 20 | Battles ≥8 | Confirmed · `MAIN:0x020A6200` | V1.1 order |
| Monochromon (115) | 2 | MetalTyrannomon (170) | Event or elapsed | Bronze | 18 | Dragon AP ≥40 | Confirmed · `MAIN:0x020A623C` | V1.1 order |
| Monochromon (115) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A6278` | V1.1 order |
| Frigimon (116) | 1 | BlueMeramon (186) | Event or elapsed | Bronze | 16 | Machine AP ≥40 | Confirmed · `MAIN:0x020A62B4` | V1.1 order |
| Frigimon (116) | 2 | Monzaemon (171) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A62F0` | V1.1 order |
| Frigimon (116) | 3 | Pandamon (156) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A632C` | V1.1 order |
| Unimon (117) | 1 | MachGaogamon (163) | Event or elapsed | Bronze | 18 | Battles ≥8, Win ≥50% | Confirmed · `MAIN:0x020A641C` | V1.1 order · V1.8 50% equality |
| Unimon (117) | 2 | Rapidmon (174) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A6458` | V1.1 order |
| Unimon (117) | 3 | Mammothmon (165) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A6494` | V1.1 order |
| Youkomon (118) | 1 | SkullMeramon (149) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A64D0` | V1.8 50% equality |
| Youkomon (118) | 2 | BlackRapidmon (185) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A650C` | V1.1 target L612 |
| Youkomon (118) | 3 | LadyDevimon (176) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A6548` | — |
| Lynxmon (119) | 1 | Flaremon (182) | Event or elapsed | Bronze | 18 | Holy AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A6584` | V1.1 order |
| Lynxmon (119) | 2 | BlackRapidmon (185) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A65C0` | V1.1 order |
| Lynxmon (119) | 3 | Monzaemon (171) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A65FC` | V1.1 order |
| Raremon (120) | 1 | Dragomon (148) | Event or elapsed | Bronze | 24 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A3758` | V1.1 order |
| Raremon (120) | 2 | Garbagemon (143) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A3794` | V1.1 order |
| Leomon (121) | 1 | Monzaemon (171) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A37D0` | V1.8 50% equality |
| Leomon (121) | 2 | WaruMonzaemon (177) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A380C` | — |
| RedVegiemon (122) | 1 | Cherrymon (145) | Event or elapsed | Bronze | 24 | InsectPlant AP ≥40 | Confirmed · `MAIN:0x020A3848` | — |
| RedVegiemon (122) | 2 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A3884` | — |
| Coredramon (Vaccine) (123) | 1 | Wingdramon (180) | Event or elapsed | Bronze | 24 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A38C0` | V1.8 50% equality |
| Coredramon (Vaccine) (123) | 2 | Cyberdramon (144) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A38FC` | — |
| Coredramon (Virus) (124) | 1 | Groundramon (181) | Event or elapsed | Bronze | 24 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A3938` | V1.8 50% equality |
| Coredramon (Virus) (124) | 2 | Triceramon (152) | Elapsed only | Bronze | 20 | — | Confirmed · `MAIN:0x020A3974` | — |
| Firamon (125) | 1 | Flaremon (182) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A39B0` | — |
| Firamon (125) | 2 | Monzaemon (171) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A39EC` | — |
| Lekismon (126) | 1 | Crescemon (183) | Event or elapsed | Bronze | 18 | Battles ≥10 | Confirmed · `MAIN:0x020A3A28` | — |
| Lekismon (126) | 2 | WaruMonzaemon (177) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A3A64` | — |
| IceDevimon (127) | 1 | Crescemon (183) | Event or elapsed | Bronze | 18 | Dark AP ≥40 | Confirmed · `MAIN:0x020A6638` | — |
| IceDevimon (127) | 2 | BlueMeramon (186) | Event or elapsed | Bronze | 16 | Battles ≥10 | Confirmed · `MAIN:0x020A6674` | — |
| IceDevimon (127) | 3 | LadyDevimon (176) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A66B0` | — |
| Gururumon (128) | 1 | MagnaAngemon (162) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A66EC` | V1.1 order · V1.8 50% equality |
| Gururumon (128) | 2 | Rapidmon (174) | Event or elapsed | Bronze | 18 | Beast AP ≥40 | Confirmed · `MAIN:0x020A6728` | V1.1 order |
| Gururumon (128) | 3 | Mammothmon (165) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A6764` | V1.1 order |
| Geremon (129) | 1 | Phantomon (159) | Event or elapsed | Bronze | 14 | Battles ≥10 | Confirmed · `MAIN:0x020A67A0` | V1.1 order |
| Geremon (129) | 2 | SuperStarmon (184) | Event or elapsed | Bronze | 16 | Dark AP ≥20 | Confirmed · `MAIN:0x020A67DC` | V1.1 order |
| Geremon (129) | 3 | Vademon (160) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A6818` | V1.1 order |
| Socerimon (130) | 1 | Phantomon (159) | Event or elapsed | Bronze | 14 | Dark AP ≥40 | Confirmed · `MAIN:0x020A6854` | V1.1 order |
| Socerimon (130) | 2 | Angewomon (140) | Event or elapsed | Bronze | 18 | Holy AP ≥40 | Confirmed · `MAIN:0x020A6890` | V1.1 order |
| Socerimon (130) | 3 | Piximon (158) | Elapsed only | Bronze | 12 | — | Confirmed · `MAIN:0x020A68CC` | V1.1 order |
| Akatorimon (131) | 1 | Garudamon (142) | Event or elapsed | Bronze | 18 | Bird AP ≥40, Battles ≥8 | Confirmed · `MAIN:0x020A6908` | V1.1 order |
| Akatorimon (131) | 2 | Phantomon (159) | Event or elapsed | Bronze | 14 | Dark AP ≥40 | Confirmed · `MAIN:0x020A6944` | V1.1 order |
| Akatorimon (131) | 3 | Deramon (150) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A6980` | V1.1 order |
| Saberdramon (132) | 1 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A69BC` | V1.1 order · V1.1 thresholds L502 · V1.8 50% equality |
| Saberdramon (132) | 2 | Crowmon (172) | Event or elapsed | Bronze | 14 | Bird AP ≥40 | Confirmed · `MAIN:0x020A69F8` | V1.1 order |
| Saberdramon (132) | 3 | Phantomon (159) | Elapsed only | Bronze | 14 | — | Confirmed · `MAIN:0x020A6A34` | V1.1 order |
| Icemon (133) | 1 | BlueMeramon (186) | Event or elapsed | Bronze | 16 | Machine AP ≥40 | Confirmed · `MAIN:0x020A6A70` | V1.1 order |
| Icemon (133) | 2 | Divermon (155) | Event or elapsed | Bronze | 18 | Aquatic AP ≥40 | Confirmed · `MAIN:0x020A6AAC` | V1.1 order |
| Icemon (133) | 3 | Big Mamemon (157) | Elapsed only | Bronze | 20 | — | Confirmed · `MAIN:0x020A6AE8` | V1.1 order |
| Veedramon (134) | 1 | Cyberdramon (144) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A6B24` | V1.1 order · V1.8 50% equality |
| Veedramon (134) | 2 | MetalGreymon (Vaccine) (169) | Event or elapsed | Bronze | 20 | Dragon AP ≥40 | Confirmed · `MAIN:0x020A6B60` | V1.1 order |
| Veedramon (134) | 3 | Mammothmon (165) | Elapsed only | Bronze | 24 | — | Confirmed · `MAIN:0x020A6B9C` | V1.1 order |
| Growlmon (135) | 1 | Megadramon (167) | Event or elapsed | Bronze | 18 | Battles ≥10, Win ≥50% | Confirmed · `MAIN:0x020A6BD8` | V1.1 order · V1.8 50% equality |
| Growlmon (135) | 2 | MetalGreymon (Virus) (168) | Event or elapsed | Bronze | 20 | Dragon AP ≥40 | Confirmed · `MAIN:0x020A6C14` | V1.1 order · V1.1 thresholds L523 |
| Growlmon (135) | 3 | SkullGreymon (146) | Elapsed only | Bronze | 18 | — | Confirmed · `MAIN:0x020A6C50` | V1.1 order |

## Ultimate

51 species. The elapsed check uses growth >24480 before any extension.

| From | Order | Proposed Digimon | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| MegaKabuterimon (136) | 1 | HerculesKabuterimon (207) | Event or elapsed | Gold | 32 | InsectPlant AP ≥60, Battles ≥18, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A2D08` | V1.8 50% equality |
| Scorpiomon (137) | 1 | Pukumon (203) | Elapsed only | Gold | 18 | — | Confirmed · `MAIN:0x020A2D44` | — |
| Andromon (138) | 1 | HiAndromon (198) | Event or elapsed | Gold | 20 | Machine AP ≥60, Battles ≥14, Win ≥50% | Confirmed · `MAIN:0x020A2CCC` | V1.8 50% equality |
| Etemon (139) | 1 | MetalEtemon (211) | Event or elapsed | Gold | 20 | Virus AP ≥50, Battles ≥14, Win ≥50% | Confirmed · `MAIN:0x020A2D80` | V1.8 50% equality |
| Angewomon (140) | 1 | Valkyrimon (188) | Event or elapsed | Gold | 18 | Bird AP ≥50, Battles ≥12 | Confirmed · `MAIN:0x020A3AA0` | — |
| Angewomon (140) | 2 | Phoenixmon (208) | Event or elapsed | Gold | 20 | Bird AP ≥40, Reversions ≥1 | Confirmed · `MAIN:0x020A3ADC` | — |
| Okuwamon (141) | 1 | GranKuwagamon (191) | Event or elapsed | Gold | 20 | InsectPlant AP ≥50, Battles ≥16, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A2DBC` | V1.8 50% equality |
| Garudamon (142) | 1 | Phoenixmon (208) | Event or elapsed | Gold | 20 | Bird AP ≥50, Battles ≥16, Reversions ≥1 | Confirmed · `MAIN:0x020A3B18` | V1.1 order |
| Garudamon (142) | 2 | Valkyrimon (188) | Elapsed only | Gold | 18 | — | Confirmed · `MAIN:0x020A3B54` | V1.1 order |
| Garbagemon (143) | 1 | MetalEtemon (211) | Event or elapsed | Gold | 20 | Virus AP ≥60, Machine AP ≥60 | Confirmed · `MAIN:0x020A2DF8` | — |
| Cyberdramon (144) | 1 | BlackWarGreymon (204) | Event or elapsed | Gold | 32 | Virus AP ≥50, Dragon AP ≥50, Battles ≥18 | Confirmed · `MAIN:0x020A3B90` | V1.1 order |
| Cyberdramon (144) | 2 | Imperialdramon (222) | Event or elapsed | Gold | 32 | Dragon AP ≥50, Battles ≥16, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A3BCC` | V1.1 order · V1.8 50% equality |
| Cherrymon (145) | 1 | Puppetmon (201) | Event or elapsed | Gold | 18 | Virus AP ≥60, Machine AP ≥60 | Confirmed · `MAIN:0x020A2E34` | — |
| SkullGreymon (146) | 1 | SkullMammothmon (196) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A3104` | — |
| Zudomon (147) | 1 | Vikemon (in-game: PileVolcanomon) (187) | Event or elapsed | Gold | 24 | Aquatic AP ≥60, Battles ≥18, Win ≥50% | Confirmed · `MAIN:0x020A2E70` | V1.1 target L789 · V1.8 50% equality |
| Dragomon (148) | 1 | GigaSeadramon (190) | Event or elapsed | Gold | 24 | Aquatic AP ≥40, Machine AP ≥40, Battles ≥12 | Confirmed · `MAIN:0x020A3C08` | V1.1 order |
| Dragomon (148) | 2 | Pukumon (203) | Elapsed only | Gold | 18 | — | Confirmed · `MAIN:0x020A3C44` | V1.1 order |
| SkullMeramon (149) | 1 | Piedmon (200) | Event or elapsed | Gold | 20 | Virus AP ≥30, Battles ≥18, Win ≥50% | Confirmed · `MAIN:0x020A2EAC` | V1.8 50% equality |
| Deramon (150) | 1 | PrinceMamemon (205) | Event or elapsed | Gold | 18 | Data AP ≥60, Battles ≥12 | Confirmed · `MAIN:0x020A3500` | — |
| ShogunGekomon (151) | 1 | GigaSeadramon (190) | Elapsed only | Gold | 24 | Reversions ≥3 | Confirmed · `MAIN:0x020A2EE8` | V1.1 trigger L778 |
| Triceramon (152) | 1 | MegaGargomon (197) | Event or elapsed | Gold | 24 | Machine AP ≥60, Battles ≥18, Win ≥50% | Confirmed · `MAIN:0x020A2F24` | V1.8 50% equality |
| Knightmon (153) | 1 | Valkyrimon (188) | Event or elapsed | Gold | 18 | Bird AP ≥60, Battles ≥14 | Confirmed · `MAIN:0x020A2F60` | — |
| Parrotmon (154) | 1 | Eaglemon (193) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A2F9C` | — |
| Divermon (155) | 1 | Pukumon (203) | Elapsed only | Gold | 18 | — | Confirmed · `MAIN:0x020A2FD8` | — |
| Pandamon (156) | 1 | MirageGaogamon (209) | Event or elapsed | Gold | 20 | Beast AP ≥40, Battles ≥22, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3C80` | V1.1 order · V1.8 50% equality |
| Pandamon (156) | 2 | SkullMammothmon (196) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A3CBC` | V1.1 order |
| Big Mamemon (157) | 1 | PrinceMamemon (205) | Event or elapsed | Gold | 18 | Machine AP ≥80 | Confirmed · `MAIN:0x020A3014` | — |
| Piximon (158) | 1 | Rosemon (215) | Event or elapsed | Gold | 18 | Data AP ≥40, InsectPlant AP ≥60, Reversions ≥1 | Confirmed · `MAIN:0x020A3050` | — |
| Phantomon (159) | 1 | Pharaohmon (202) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A308C` | — |
| Vademon (160) | — | No fixed route | — | — | — | Empty route header | Confirmed · `MAIN:0x020A1F14` | — |
| Whamon (161) | 1 | Preciomon (206) | Event or elapsed | Gold | 20 | Aquatic AP ≥60, Battles ≥14 | Confirmed · `MAIN:0x020A3CF8` | V1.1 order |
| Whamon (161) | 2 | MetalSeadramon (214) | Event or elapsed | Gold | 32 | Battles ≥10, Reversions ≥3 | Confirmed · `MAIN:0x020A3D34` | V1.1 order |
| MagnaAngemon (162) | 1 | Phoenixmon (208) | Event or elapsed | Gold | 20 | Bird AP ≥60, Battles ≥16, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A30C8` | V1.8 50% equality |
| MachGaogamon (163) | 1 | MirageGaogamon (209) | Event or elapsed | Gold | 20 | Battles ≥22, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3140` | V1.8 50% equality |
| Mamemon (164) | 1 | PrinceMamemon (205) | Event or elapsed | Gold | 18 | Machine AP ≥80 | Confirmed · `MAIN:0x020A3D70` | — |
| Mamemon (164) | 2 | Machinedramon (210) | Event or elapsed | Gold | 32 | Machine AP ≥40, Reversions ≥5 | Confirmed · `MAIN:0x020A3DAC` | — |
| Mammothmon (165) | 1 | SkullMammothmon (196) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A317C` | — |
| MegaSeadramon (166) | 1 | MetalSeadramon (214) | Event or elapsed | Gold | 32 | Battles ≥14, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3DE8` | V1.8 50% equality |
| MegaSeadramon (166) | 2 | GigaSeadramon (190) | Event or elapsed | Gold | 24 | Aquatic AP ≥50, Battles ≥16 | Confirmed · `MAIN:0x020A3E24` | — |
| Megadramon (167) | 1 | Gallantmon (223) | Event or elapsed | Gold | 32 | Virus AP ≥60, Battles ≥22, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A31B8` | V1.8 50% equality |
| MetalGreymon (Virus) (168) | 1 | BlackWarGreymon (204) | Event or elapsed | Gold | 32 | Dragon AP ≥60, Battles ≥14, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A31F4` | V1.8 50% equality |
| MetalGreymon (Vaccine) (169) | 1 | WarGreymon (189) | Event or elapsed | Gold | 32 | Dragon AP ≥60, Battles ≥14, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3E60` | V1.8 50% equality |
| MetalGreymon (Vaccine) (169) | 2 | VictoryGreymon (217) | Event or elapsed | Gold | 32 | Battles ≥30, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A3E9C` | V1.8 50% equality |
| MetalTyrannomon (170) | 1 | Machinedramon (210) | Event or elapsed | Gold | 32 | Virus AP ≥60, Battles ≥20, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A3230` | V1.8 50% equality |
| Monzaemon (171) | 1 | BanchoLeomon (199) | Event or elapsed | Gold | 20 | Beast AP ≥60, Battles ≥20, Win ≥70%, Reversions ≥1 | Confirmed · `MAIN:0x020A3ED8` | V1.1 order |
| Monzaemon (171) | 2 | SaberLeomon (194) | Elapsed only | Gold | 24 | — | Confirmed · `MAIN:0x020A3F14` | V1.1 order |
| Crowmon (172) | 1 | Phoenixmon (208) | Event or elapsed | Gold | 20 | Bird AP ≥60, Battles ≥12, Reversions ≥1 | Confirmed · `MAIN:0x020A3F50` | V1.1 order |
| Crowmon (172) | 2 | Gryphonmon (192) | Elapsed only | Gold | 20 | — | Confirmed · `MAIN:0x020A3F8C` | V1.1 order |
| RizeGreymon (173) | 1 | ShineGreymon (195) | Event or elapsed | Gold | 32 | Vaccine AP ≥40, Dragon AP ≥40, Battles ≥18, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3FC8` | V1.8 50% equality |
| RizeGreymon (173) | 2 | VictoryGreymon (217) | Event or elapsed | Gold | 32 | Battles ≥30, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A4004` | V1.8 50% equality |
| Rapidmon (174) | 1 | MegaGargomon (197) | Event or elapsed | Gold | 24 | Battles ≥18, Win ≥70% | Confirmed · `MAIN:0x020A326C` | — |
| Lillymon (175) | 1 | Rosemon (215) | Event or elapsed | Gold | 18 | InsectPlant AP ≥70, Battles ≥14, Win ≥50% | Confirmed · `MAIN:0x020A32A8` | V1.8 50% equality |
| LadyDevimon (176) | 1 | Piedmon (200) | Event or elapsed | Gold | 20 | Virus AP ≥60, Dark AP ≥60 | Confirmed · `MAIN:0x020A32E4` | — |
| WaruMonzaemon (177) | 1 | Puppetmon (201) | Event or elapsed | Gold | 18 | Dark AP ≥60, Machine AP ≥60 | Confirmed · `MAIN:0x020A3320` | — |
| WereGarurumon (Vaccine) (178) | 1 | ZeedGarurumon (216) | Event or elapsed | Gold | 24 | Battles ≥16, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A4040` | V1.8 50% equality |
| WereGarurumon (Vaccine) (178) | 2 | MetalGarurumon (Data) (212) | Event or elapsed | Gold | 20 | Data AP ≥40, Battles ≥20 | Confirmed · `MAIN:0x020A407C` | V1.1 attribute L710 |
| WereGarurumon (Virus) (179) | 1 | ZeedGarurumon (216) | Event or elapsed | Gold | 24 | Battles ≥16, Win ≥50%, Reversions ≥2 | Confirmed · `MAIN:0x020A40B8` | V1.8 50% equality |
| WereGarurumon (Virus) (179) | 2 | MetalGarurumon (Virus) (213) | Event or elapsed | Gold | 20 | Virus AP ≥40, Battles ≥20 | Confirmed · `MAIN:0x020A40F4` | V1.1 thresholds L707 |
| Wingdramon (180) | 1 | Slayerdramon (218) | Event or elapsed | Gold | 32 | Vaccine AP ≥60, Battles ≥18, Reversions ≥1 | Confirmed · `MAIN:0x020A335C` | V1.1 thresholds L754 |
| Groundramon (181) | 1 | Brakedramon (219) | Event or elapsed | Gold | 32 | Virus AP ≥60, Battles ≥18, Reversions ≥1 | Confirmed · `MAIN:0x020A3398` | V1.1 thresholds L740 |
| Flaremon (182) | 1 | Apollomon (220) | Event or elapsed | Gold | 24 | Holy AP ≥40, Battles ≥20, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A33D4` | V1.8 50% equality |
| Crescemon (183) | 1 | Dianamon (221) | Event or elapsed | Gold | 24 | Dark AP ≥40, Battles ≥20, Win ≥50%, Reversions ≥1 | Confirmed · `MAIN:0x020A3410` | V1.8 50% equality |
| SuperStarmon (184) | 1 | PrinceMamemon (205) | Elapsed only | Gold | 18 | — | Confirmed · `MAIN:0x020A344C` | — |
| BlackRapidmon (185) | 1 | MegaGargomon (197) | Event or elapsed | Gold | 24 | Battles ≥20, Win ≥50% | Confirmed · `MAIN:0x020A3488` | V1.8 50% equality |
| BlueMeramon (186) | 1 | Pharaohmon (202) | Event or elapsed | Gold | 20 | Battles ≥16 | Confirmed · `MAIN:0x020A34C4` | — |

## Mega

Mega has no fixed forward route. The evaluator exits at stage 6. The shared reversion rules still apply. `OV18:0x0211A2A4`

| ID | USA Digimon | Label | Species descriptor |
| ---: | --- | --- | --- |
| 187 | Vikemon (in-game: PileVolcanomon) | Confirmed | `MAIN:0x020C79E4` |
| 188 | Valkyrimon | Confirmed | `MAIN:0x020C7A68` |
| 189 | WarGreymon | Confirmed | `MAIN:0x020C7AEC` |
| 190 | GigaSeadramon | Confirmed | `MAIN:0x020C7B70` |
| 191 | GranKuwagamon | Confirmed | `MAIN:0x020C7BF4` |
| 192 | Gryphonmon | Confirmed | `MAIN:0x020C7C78` |
| 193 | Eaglemon | Confirmed | `MAIN:0x020C7CFC` |
| 194 | SaberLeomon | Confirmed | `MAIN:0x020C7D80` |
| 195 | ShineGreymon | Confirmed | `MAIN:0x020C7E04` |
| 196 | SkullMammothmon | Confirmed | `MAIN:0x020C7E88` |
| 197 | MegaGargomon | Confirmed | `MAIN:0x020C7F0C` |
| 198 | HiAndromon | Confirmed | `MAIN:0x020C7F90` |
| 199 | BanchoLeomon | Confirmed | `MAIN:0x020C8014` |
| 200 | Piedmon | Confirmed | `MAIN:0x020C8098` |
| 201 | Puppetmon | Confirmed | `MAIN:0x020C811C` |
| 202 | Pharaohmon | Confirmed | `MAIN:0x020C81A0` |
| 203 | Pukumon | Confirmed | `MAIN:0x020C8224` |
| 204 | BlackWarGreymon | Confirmed | `MAIN:0x020C82A8` |
| 205 | PrinceMamemon | Confirmed | `MAIN:0x020C832C` |
| 206 | Preciomon | Confirmed | `MAIN:0x020C83B0` |
| 207 | HerculesKabuterimon | Confirmed | `MAIN:0x020C8434` |
| 208 | Phoenixmon | Confirmed | `MAIN:0x020C84B8` |
| 209 | MirageGaogamon | Confirmed | `MAIN:0x020C853C` |
| 210 | Machinedramon | Confirmed | `MAIN:0x020C85C0` |
| 211 | MetalEtemon | Confirmed | `MAIN:0x020C8644` |
| 212 | MetalGarurumon (Data) | Confirmed | `MAIN:0x020C86C8` |
| 213 | MetalGarurumon (Virus) | Confirmed | `MAIN:0x020C874C` |
| 214 | MetalSeadramon | Confirmed | `MAIN:0x020C87D0` |
| 215 | Rosemon | Confirmed | `MAIN:0x020C8854` |
| 216 | ZeedGarurumon | Confirmed | `MAIN:0x020C88D8` |
| 217 | VictoryGreymon | Confirmed | `MAIN:0x020C895C` |
| 218 | Slayerdramon | Confirmed | `MAIN:0x020C89E0` |
| 219 | Brakedramon | Confirmed | `MAIN:0x020C8A64` |
| 220 | Apollomon | Confirmed | `MAIN:0x020C8AE8` |
| 221 | Dianamon | Confirmed | `MAIN:0x020C8B6C` |
| 222 | Imperialdramon | Confirmed | `MAIN:0x020C8BF0` |
| 223 | Gallantmon | Confirmed | `MAIN:0x020C8C74` |

## FAQ discrepancies

- **FAQ v1.8 #18, Moonmon and Gizamon.** Moonmon checks BlackAgumon's three battles first, then Gazimon's 20 Aquatic AP. Gizamon's four targets are Devidramon, Seadramon, Shellmon and Gesomon. The similarly named Gazimon has a 20 Beast AP route to Virus Garurumon. `MAIN:0x020A7448`, `MAIN:0x020A7484`, `MAIN:0x020A79AC`, `MAIN:0x020A7718`, `OV18:0x0211A42C`. [Strayfang007 FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **FAQ v1.8 #16, win percentage.** All 46 rows with a 50% requirement accept exactly 50%. The other two nonzero ratio requirements are 70%, also inclusive. The Coredramon routes also require ten counted battles. This applies separately from the rank and Memory gates. `OV18:0x0211A864`, `MAIN:0x020A38C0`, `MAIN:0x020A3938`. [FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **FAQ v1.8 #12 and #15, remembered Digimon and elapsed time.** The next-stage history selection uses the branches above. A higher-stage catch can populate earlier memory via reverse-route data. Ordinary reversion preserves both history and nature. The age trigger compares growth against the current limit; the calendar date varies with growth credited by each activity. `MAIN:0x02062404`, `MAIN:0x020631E4`, `MAIN:0x02063308`, `OV18:0x0211AB4C`, `OV18:0x0211F4E8`. [FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **Linked Evolutions FAQ V1.1, Moonmon order.** The displayed order puts Gazimon first. USA checks the BlackAgumon row before the Gazimon row. `MAIN:0x020A7448`, `MAIN:0x020A7484`, `OV18:0x0211ACE0`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)
- **Linked Evolutions FAQ V1.1, Wingdramon and Groundramon.** The guide's one-AP entries omit the USA 60 Vaccine or Virus AP, 18 battles and one reversion requirements. These three requirements agree with strayfang007's v1.8. The USA text calls the Groundramon target Brakedramon. `MAIN:0x020A335C`, `MAIN:0x020A3398`, `OV18:0x0211A378`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)

### Linked Evolutions FAQ V1.1 comparison

The guide prints 476 outgoing entries. After reconciling spelling and named variants, 473 join to USA rows. The table records 12 threshold differences, 15 trigger differences, three target differences, one omitted route and one attribute difference. The three guide-only targets appear beside the corresponding USA entries. The **V1.1 order** flag marks 114 sources where the printed sequence of comparable rows differs from evaluator priority. Line numbers refer to the guide's authored posts on page 1. `OV18:0x0211A8B8`, `OV18:0x0211ACE0`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)

| Guide locator | Guide entry or difference | USA edge | USA trigger and additional tests | ROM evidence |
| --- | --- | --- | --- | --- |
| L162 | 20 Machine AP | Zurumon (8) → Pagumon (26) | Event or elapsed · Dark AP ≥20 | `MAIN:0x020A6CC8` |
| L176 | 20 Holy AP | Sunmon (32) → Salamon (58) | Event or elapsed · Dark AP ≥20 | `MAIN:0x020A73D0` |
| L182 | 20 Beast AP | Moonmon (33) → Gazimon (39) | Event or elapsed · Aquatic AP ≥20 | `MAIN:0x020A7484` |
| L186 | Penalty threshold with elapsed timing omitted | Bebydomon (31) → Otamamon (37) | Elapsed only · Penalties ≥3 | `MAIN:0x020A4130` |
| L197 | Elapsed timing listed for the Dragon AP route | Bukamon (28) → SnowAgumon (61) | Event or elapsed · Dragon AP ≥20 | `MAIN:0x020A9A04` |
| L204 | 20 Beast AP | Pagumon (26) → Gazimon (39) | Event or elapsed · Beast AP ≥30 | `MAIN:0x020A97AC` |
| L207 | 30 Dark AP | Pagumon (26) → DemiDevimon (55) | Event or elapsed · Dark AP ≥20 | `MAIN:0x020A97E8` |
| L222 | 20 Data AP | Tsunomon (23) → Psychemon (67) | Event or elapsed · Data AP ≥10 | `MAIN:0x020A9554` |
| L227 | Penalty threshold with elapsed timing omitted | Tanemon (22) → Mushroomon (60) | Elapsed only · Penalties ≥3 | `MAIN:0x020A9464` |
| L250 | Penalty threshold with elapsed timing omitted | Agumon (34) → Sukamon (98) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8384` |
| L283 | Penalty threshold with elapsed timing omitted | Guilmon (71) → Geremon (129) | Elapsed only · Penalties ≥4 | `MAIN:0x020A90A4` |
| L290 | Penalty threshold with elapsed timing omitted | Candlemon (43) → RedVegiemon (122) | Elapsed only · Penalties ≥4 | `MAIN:0x020A7B14` |
| L309 | Penalty threshold with elapsed timing omitted | Gazimon (39) → Numemon (108) | Elapsed only · Penalties ≥4 | `MAIN:0x020A7754` |
| L355 | Penalty threshold with elapsed timing omitted | SnowAgumon (61) → Bakemon (109) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8B04` |
| L375 | Penalty threshold with elapsed timing omitted | Veemon (70) → Raremon (120) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8FB4` |
| L379 | Penalty threshold with elapsed timing omitted | Falcomon (57) → Bakemon (109) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8834` |
| L385 | 6 battles | Biyomon (56) → Birdramon (110) | Event or elapsed · Bird AP ≥20 | `MAIN:0x020A8708` |
| L391 | Penalty threshold with elapsed timing omitted | Tentomon (49) → Woodmon (75) | Elapsed only · Penalties ≥4 | `MAIN:0x020A80B4` |
| L413 | Penalty threshold with elapsed timing omitted | Hagurumon (52) → Bakemon (109) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8474` |
| L421 | Penalty threshold with elapsed timing omitted | Palmon (54) → Sukamon (98) | Elapsed only · Penalties ≥4 | `MAIN:0x020A8654` |
| L445–446 | Deramon omitted from Kokatorimon | Kokatorimon (93) → Deramon (150) | Elapsed only · — | `MAIN:0x020A53B4` |
| L502 | omits win percentage | Saberdramon (132) → Cyberdramon (144) | Event or elapsed · Battles ≥10, Win ≥50% | `MAIN:0x020A69BC` |
| L523 | 40 Virus AP | Growlmon (135) → MetalGreymon (Virus) (168) | Event or elapsed · Dragon AP ≥40 | `MAIN:0x020A6C14` |
| L576 | Penalty threshold with elapsed timing omitted | Ogremon (78) → Etemon (139) | Elapsed only · Penalties ≥4 | `MAIN:0x020A4B08` |
| L612 | Rapidmon as the target | Youkomon (118) → BlackRapidmon (185) | Event or elapsed · Beast AP ≥40 | `MAIN:0x020A650C` |
| L629 | SkullGreymon as the elapsed target | Tortomon (107) → Triceramon (152) | Elapsed only · — | `MAIN:0x020A5D8C` |
| L707 | omits battles | WereGarurumon (Virus) (179) → MetalGarurumon (Virus) (213) | Event or elapsed · Virus AP ≥40, Battles ≥20 | `MAIN:0x020A40F4` |
| L710 | Vaccine MetalGarurumon | WereGarurumon (Vaccine) (178) → MetalGarurumon (Data) (212) | Event or elapsed · Data AP ≥40, Battles ≥20 | `MAIN:0x020A407C` |
| L740 | 1 Virus AP, omits battles, omits reversions | Groundramon (181) → Brakedramon (219) | Event or elapsed · Virus AP ≥60, Battles ≥18, Reversions ≥1 | `MAIN:0x020A3398` |
| L754 | 1 Vaccine AP, omits battles, omits reversions | Wingdramon (180) → Slayerdramon (218) | Event or elapsed · Vaccine AP ≥60, Battles ≥18, Reversions ≥1 | `MAIN:0x020A335C` |
| L778 | Reversion threshold with elapsed timing omitted | ShogunGekomon (151) → GigaSeadramon (190) | Elapsed only · Reversions ≥3 | `MAIN:0x020A2EE8` |
| L789 | Vikemon as the target | Zudomon (147) → Vikemon (in-game: PileVolcanomon) (187) | Event or elapsed · Aquatic AP ≥60, Battles ≥18, Win ≥50% | `MAIN:0x020A2E70` |

## Reproduce

Run `python3 tools/build_evolution_chart.py <path-to-your-USA-dump.nds> --check` from the repository root to compare this chart with a fresh decode of a legally obtained USA cartridge. The script verifies SHA-256 `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02` and refuses any other file. Omit `--check` to regenerate the chart. Names come from the USA text bank, except species #187, which is shown as Vikemon (in-game: PileVolcanomon). An independent check matched 2,063 instruction words of MAIN and Overlay 18 to the cartridge and matched all 179 initialized headers and 477 route records.
