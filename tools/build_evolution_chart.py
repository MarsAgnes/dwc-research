"""Render the USA YDIE player route chart from a user-supplied cartridge image."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import unpack_from

ROM_HASH = "992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02"
DESCRIPTORS = 0x020C1978
ROUTE_SOURCES = 0x02099AC0
ROUTE_HEADERS = 0x020E0620
FIRST_SPECIES = 8
LAST_SPECIES = 223
LAST_ROUTE_SOURCE = 186
STAGES = ("Egg", "In-Training I", "In-Training II", "Rookie", "Champion", "Ultimate", "Mega")
RANKS = ("Green", "Blue", "Red", "White", "Bronze", "Silver", "Gold", "Platinum", "Champ", "Master")
ATTRIBUTES = {1: "Vaccine", 2: "Virus", 3: "Data", 4: "Free"}
AP = ("Vaccine", "Data", "Virus", "Dragon", "Beast", "Aquatic",
      "Bird", "InsectPlant", "Holy", "Dark", "Machine")
FAQ_FLAGS = {0x020A7484: "V1.8 species/AP"}
GUIDE_DIFFS = {
    0x020A6CC8: ("162", "thresholds", "20 Machine AP"),
    0x020A73D0: ("176", "thresholds", "20 Holy AP"),
    0x020A7484: ("182", "thresholds", "20 Beast AP"),
    0x020A4130: ("186", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A9A04: ("197", "trigger", "Elapsed timing listed for the Dragon AP route"),
    0x020A97AC: ("204", "thresholds", "20 Beast AP"),
    0x020A97E8: ("207", "thresholds", "30 Dark AP"),
    0x020A9554: ("222", "thresholds", "20 Data AP"),
    0x020A9464: ("227", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8384: ("250", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A90A4: ("283", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A7B14: ("290", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A7754: ("309", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8B04: ("355", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8FB4: ("375", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8834: ("379", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8708: ("385", "thresholds", "6 battles"),
    0x020A80B4: ("391", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8474: ("413", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A8654: ("421", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A53B4: ("445–446", "omission", "Deramon omitted from Kokatorimon"),
    0x020A69BC: ("502", "thresholds", "omits win percentage"),
    0x020A6C14: ("523", "thresholds", "40 Virus AP"),
    0x020A4B08: ("576", "trigger", "Penalty threshold with elapsed timing omitted"),
    0x020A650C: ("612", "target", "Rapidmon as the target"),
    0x020A5D8C: ("629", "target", "SkullGreymon as the elapsed target"),
    0x020A40F4: ("707", "thresholds", "omits battles"),
    0x020A407C: ("710", "attribute", "Vaccine MetalGarurumon"),
    0x020A3398: ("740", "thresholds", "1 Virus AP, omits battles, omits reversions"),
    0x020A335C: ("754", "thresholds", "1 Vaccine AP, omits battles, omits reversions"),
    0x020A2EE8: ("778", "trigger", "Reversion threshold with elapsed timing omitted"),
    0x020A2E70: ("789", "target", "Vikemon as the target"),
}
GUIDE_ORDER_DIFFS = {
    9, 10, 11, 12, 13, 14, 15, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29,
    30, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48,
    49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 62, 64, 65, 66, 67, 68,
    69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 81, 82, 83, 84, 85, 86, 87,
    88, 90, 91, 92, 95, 96, 97, 98, 100, 101, 102, 103, 104, 105, 106, 107, 108, 110,
    111, 112, 113, 114, 115, 116, 117, 119, 120, 128, 129, 130, 131, 132, 133, 134, 135, 142,
    144, 148, 156, 161, 171, 172,
}


class Cartridge:
    def __init__(self, path):
        self.data = path.read_bytes()
        if sha256(self.data).hexdigest() != ROM_HASH:
            raise ValueError("The file does not match the verified USA YDIE cartridge.")
        arm_offset, _, self.arm_base, arm_size = unpack_from("<4I", self.data, 0x20)
        self.arm = self.data[arm_offset:arm_offset + arm_size]
        self.fnt, _, self.fat = unpack_from("<3I", self.data, 0x40)

    def read(self, address, format="<I"):
        return unpack_from(format, self.arm, address - self.arm_base)

    def read_file(self, *components):
        folder = 0xF000
        for index, component in enumerate(components):
            offset, file_id = unpack_from("<IH", self.data, self.fnt + 8 * (folder & 0xFFF))
            offset += self.fnt
            while flags := self.data[offset]:
                size = flags & 0x7F
                name = self.data[offset + 1:offset + 1 + size].decode("ascii")
                offset += 1 + size
                if flags & 0x80:
                    child, = unpack_from("<H", self.data, offset)
                    offset += 2
                    if name == component and index < len(components) - 1:
                        folder = child
                        break
                else:
                    if name == component and index == len(components) - 1:
                        start, end = unpack_from("<II", self.data, self.fat + 8 * file_id)
                        return self.data[start:end]
                    file_id += 1
            else:
                raise ValueError(f"ROM path component not found: {component}")
        raise ValueError("A ROM file path must end in a file.")


def descriptor(species):
    return DESCRIPTORS + 0x84 * species


def addr(address):
    return f"`MAIN:0x{address:08X}`"


def read_species(cartridge):
    names = cartridge.read_file("ui", "txt", "txt_list_txt.dat").split(b"<>\n")
    assert names[0] == b"utf-16"
    text_bank = [cell.decode("utf-16le") for cell in names[2:]]
    counts = Counter(text_bank[33 + i] for i in range(FIRST_SPECIES, LAST_SPECIES + 1))
    species = {}
    for i in range(LAST_SPECIES + 1):
        stage, attribute = cartridge.read(descriptor(i) + 0x0C, "<II")
        memory, = cartridge.read(descriptor(i) + 0x1D, "<B")
        growth, = cartridge.read(descriptor(i) + 0x28, "<H")
        name = f"Egg ID {i}" if i < FIRST_SPECIES else text_bank[33 + i]
        if counts[name] > 1:
            name += f" ({ATTRIBUTES[attribute]})"
        species[i] = (name, stage, memory, growth)
    # USA text-bank name is PileVolcanomon; use the project naming rule.
    name, stage, memory, growth = species[187]
    species[187] = ("Vikemon (in-game: PileVolcanomon)", stage, memory, growth)
    assert species[19][0] == "Petitmon"
    assert species[123][0] == "Coredramon (Vaccine)"
    assert species[181][0] == "Groundramon" and species[220][1] == 6
    assert Counter(row[1] for row in species.values()) == {0: 8, 1: 12, 2: 14, 3: 38, 4: 64, 5: 51, 6: 37}
    return species


def read_routes(cartridge, species):
    headers = {}
    routes = {}
    for i in range(FIRST_SPECIES, LAST_ROUTE_SOURCE + 1):
        index = i - FIRST_SPECIES
        header, destination = cartridge.read(ROUTE_SOURCES + 8 * index, "<II")
        assert destination == ROUTE_HEADERS + 12 * index
        count, first, _ = cartridge.read(header, "<III")
        assert (count == 0) == (first == 0)
        headers[i] = header
        source_routes = []
        for j in range(count):
            pointer = first + 60 * j
            target, *fields = cartridge.read(pointer, "<I28H")
            assert species[target][1] == species[i][1] + 1
            assert fields[0] in (0, 1)
            assert not any(fields[12:23]) and fields[27] == 0
            if fields[0] == 1:
                assert not any(fields[1:25])
            source_routes.append((pointer, target, fields))
        routes[i] = source_routes
    assert Counter(fields[0] for edges in routes.values() for _, _, fields in edges) == {0: 323, 1: 154}
    assert [i for i, edges in routes.items() if not edges] == [160]
    return headers, routes


def conditions(fields):
    route_type, *ap = fields[:12]
    battles, win_rate, reversions, penalties = fields[23:27]
    criteria = [f"{kind} AP ≥{value}" for kind, value in zip(AP, ap) if value]
    if battles:
        criteria.append(f"Battles ≥{battles}")
    if win_rate:
        criteria.append(f"Win ≥{win_rate}%")
    if reversions:
        criteria.append(f"Reversions ≥{reversions}")
    if penalties:
        criteria.append(f"Penalties {'≥' if route_type == 1 else '≤'}{penalties}")
    return ", ".join(criteria) or "—"


def render(cartridge):
    species = read_species(cartridge)
    headers, routes = read_routes(cartridge, species)
    ceilings = [cartridge.read(0x020E324C + 36 * i)[0] for i in range(len(RANKS))]
    capacities = [cartridge.read(0x020E323C + 36 * i)[0] for i in range(len(RANKS))]
    output = [INTRO.format(rom_hash=ROM_HASH)]

    for rank, ceiling, capacity in zip(RANKS, ceilings, capacities):
        output.append(f"| {rank} | {STAGES[ceiling]} | {capacity} G |")

    output.append(EGGS)
    for i in range(FIRST_SPECIES):
        name, _, _, growth = species[i]
        output.append(f"| {name} | Growth >{growth} or three accepted short taps | Confirmed | "
                      f"{addr(descriptor(i))}, `OV18:0x02124354`, `OV18:0x0211E908` |")
    output.append("\nThe empty-newest hatch pool uses the following IDs in remainder order.\n")
    output.extend([
        "| ID | USA form | Stage | ID | USA form | Stage |",
        "| ---: | --- | --- | ---: | --- | --- |",
    ])
    for i in range(8, 18):
        left = species[i]
        right = species[i + 10]
        output.append(f"| {i} | {left[0]} | {STAGES[left[1]]} | {i+10} | {right[0]} | {STAGES[right[1]]} |")

    for stage in range(1, len(STAGES)):
        ids = [i for i in range(FIRST_SPECIES, LAST_SPECIES + 1) if species[i][1] == stage]
        output.append(f"\n## {STAGES[stage]}\n")
        if stage == 6:
            output.append("Mega has no fixed forward route. The evaluator exits at stage 6. "
                          "The shared reversion rules still apply. `OV18:0x0211A2A4`\n")
            output.extend(["| ID | USA form | Label | Species descriptor |", "| ---: | --- | --- | --- |"])
            for i in ids:
                output.append(f"| {i} | {species[i][0]} | Confirmed | {addr(descriptor(i))} |")
            continue
        output.append(f"{len(ids)} species. The elapsed check uses growth >{species[ids[0]][3]} before any extension.\n")
        output.extend([
            "| From | Order | Proposed form | Trigger | Minimum rank | Target G | Additional tests | Label and ROM row | FAQ flag |",
            "| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |",
        ])
        for i in ids:
            source = f"{species[i][0]} ({i})"
            if not routes[i]:
                output.append(f"| {source} | — | No fixed route | — | — | — | Empty route header | "
                              f"Confirmed · {addr(headers[i])} | — |")
            for number, (pointer, target, fields) in enumerate(routes[i], 1):
                target_name, target_stage, memory, _ = species[target]
                trigger = "Elapsed only" if fields[0] else "Event or elapsed"
                minimum_rank = next(rank for rank, ceiling in zip(RANKS, ceilings) if ceiling >= target_stage)
                flags = [FAQ_FLAGS[pointer]] if pointer in FAQ_FLAGS else []
                if i in GUIDE_ORDER_DIFFS:
                    flags.append("V1.1 order")
                if pointer in GUIDE_DIFFS:
                    line, kind, _ = GUIDE_DIFFS[pointer]
                    flags.append(f"V1.1 {kind} L{line}")
                if fields[24] == 50:
                    flags.append("V1.8 50% equality")
                if i == 42:
                    flags.append("V1.8 target")
                output.append(f"| {source} | {number} | {target_name} ({target}) | {trigger} | {minimum_rank} | "
                              f"{memory} | {conditions(fields)} | Confirmed · {addr(pointer)} | "
                              f"{' · '.join(flags) if flags else '—'} |")
    output.append(FAQ)
    rendered_routes = {pointer: (source, target, fields)
                       for source, edges in routes.items() for pointer, target, fields in edges}
    for pointer, (line, _, guide) in GUIDE_DIFFS.items():
        source, target, fields = rendered_routes[pointer]
        trigger = "Elapsed only" if fields[0] else "Event or elapsed"
        output.append(f"| L{line} | {guide} | {species[source][0]} ({source}) → "
                      f"{species[target][0]} ({target}) | {trigger} · {conditions(fields)} | {addr(pointer)} |")
    output.append(REPRODUCE)
    return "\n".join(output).rstrip() + "\n"


INTRO = """# USA YDIE evolution chart

This chart lists all 216 named species, eight egg descriptors, and 477 ordered forward rows from the verified USA cartridge. The SHA-256 is `{rom_hash}`. **Confirmed** means the row or shared rule follows from the cartridge and the cited evaluator. Numeric species IDs distinguish forms with the same displayed name. Species #187 is listed as **Vikemon (in-game: PileVolcanomon)**; the cartridge text bank uses the in-game name.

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
| --- | --- | ---: |"""

EGGS = """
### Remembered forms and reversion

The elapsed evaluator reads the newest and older history entries for the next stage. If a row passes rank and Memory and the newest entry is empty, the row's target stays selected. If only the newest is populated, even C6 picks it and odd C6 keeps the row's target. With both entries, C6 modulo 3 picks older, newest, or the row's target for 0, 1, or 2. The rank and Memory test uses the initial target's cost, and the replacement is committed without a second test. When no row qualifies in a nonempty route table, the newest history entry can supply the target directly without that rank and Memory gate. The source with an empty header and Mega exits bypass this memory search. `OV18:0x0211A2D8`, `OV18:0x0211AA94`, `OV18:0x0211AB4C`, `OV18:0x0211ACEC`, `OV18:0x0211AD7C`.

If an eligible elapsed check yields no evolution or extension, ordinary reversion can produce an egg for Ultimate, Mega, or a form with at least ten battles. A forced reversion also uses the egg outcome. Earlier forms with fewer battles can be removed on the ordinary path. The egg ID is 1 + min(previous reversion count, 6). The counter then increases up to 100. A separate dying timer can reach the same ordinary handler. `OV18:0x0211F56C`, `OV18:0x0211F590`, `OV18:0x0211E048`, `OV18:0x0211E06C`, `OV18:0x0211E0D8`, `OV18:0x021237F8`. [Lifecycle details](lifespan-and-growth.md)

## Eggs

The hatch selector reads the saved In-Training I history slots. With only the newest filled, it selects that form. With both filled, it selects older for even t or newest for odd t, where t = floor(32766 × r / 102) and r comes from RNG channel 0x26 + physical roster slot. If newest is empty, it selects ID 8 + t modulo 20, even if older is filled. This fallback pool includes eight In-Training II IDs. Ordinary reversion produces IDs 1–7. ID 0 is included as a cartridge descriptor. `OV18:0x02118E84`, `OV18:0x021195A0`, `OV18:0x0211E908`, `OV18:0x0211E950`, `OV18:0x0211E984`. The ordinary rank and Memory check belongs to the forward evaluator.

| Source | Hatch trigger | Label | Evidence |
| --- | --- | --- | --- |"""

FAQ = """
## FAQ discrepancies

- **FAQ v1.8 #18, Moonmon and Gizamon.** Moonmon checks BlackAgumon's three battles first, then Gazimon's 20 Aquatic AP. Gizamon's four targets are Devidramon, Seadramon, Shellmon and Gesomon. The similarly named Gazimon has a 20 Beast AP route to Virus Garurumon. `MAIN:0x020A7448`, `MAIN:0x020A7484`, `MAIN:0x020A79AC`, `MAIN:0x020A7718`, `OV18:0x0211A42C`. [Strayfang007 FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **FAQ v1.8 #16, win percentage.** All 46 rows with a 50% requirement accept exactly 50%. The other two nonzero ratio requirements are 70%, also inclusive. The Coredramon routes also require ten counted battles. This applies separately from the rank and Memory gates. `OV18:0x0211A864`, `MAIN:0x020A38C0`, `MAIN:0x020A3938`. [FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **FAQ v1.8 #12 and #15, remembered forms and elapsed time.** The next-stage history selection uses the branches above. A higher-stage catch can populate earlier memory via reverse-route data. Ordinary reversion preserves both history and nature. The age trigger compares growth against the current limit; the calendar date varies with growth credited by each activity. `MAIN:0x02062404`, `MAIN:0x020631E4`, `MAIN:0x02063308`, `OV18:0x0211AB4C`, `OV18:0x0211F4E8`. [FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974)
- **Linked Evolutions FAQ V1.1, Moonmon order.** The displayed order puts Gazimon first. USA checks the BlackAgumon row before the Gazimon row. `MAIN:0x020A7448`, `MAIN:0x020A7484`, `OV18:0x0211ACE0`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)
- **Linked Evolutions FAQ V1.1, Wingdramon and Groundramon.** The guide's one-AP entries omit the USA 60 Vaccine or Virus AP, 18 battles and one reversion requirements. These three requirements agree with strayfang007's v1.8. The USA text calls the Groundramon target Brakedramon. `MAIN:0x020A335C`, `MAIN:0x020A3398`, `OV18:0x0211A378`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)

### Linked Evolutions FAQ V1.1 comparison

The guide prints 476 outgoing entries. After reconciling spelling and named variants, 473 join to USA rows. The table records 12 threshold differences, 15 trigger differences, three target differences, one omitted route and one attribute difference. The three guide-only targets appear beside the corresponding USA entries. The **V1.1 order** flag marks 114 sources where the printed sequence of comparable rows differs from evaluator priority. Line numbers refer to the guide's authored posts on page 1. `OV18:0x0211A8B8`, `OV18:0x0211ACE0`. [Evolutions FAQ V1.1](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45154090)

| Guide locator | Guide entry or difference | USA edge | USA trigger and additional tests | ROM evidence |
| --- | --- | --- | --- | --- |"""

REPRODUCE = """
## Reproduce

Run `python3 tools/build_evolution_chart.py <path-to-your-USA-dump.nds> --check` from the repository root to compare this chart with a fresh decode of a legally obtained USA cartridge. The script verifies SHA-256 `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02` and refuses any other file. Omit `--check` to regenerate the chart. Names come from the USA text bank, except species #187, which is shown as Vikemon (in-game: PileVolcanomon). An independent check matched 2,063 instruction words of MAIN and Overlay 18 to the cartridge and matched all 179 initialized headers and 477 route records.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = Path(__file__).resolve().parents[1] / "docs" / "evolution-chart.md"
    chart = render(Cartridge(args.rom))
    if args.check:
        if output.read_text(encoding="utf-8") != chart:
            raise SystemExit("The chart differs from the cartridge decode.")
        print("Matched 477 routes, 216 named species and eight egg descriptors.")
    else:
        output.write_text(chart, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
