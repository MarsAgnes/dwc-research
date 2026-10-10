# Digimon World Championship research

Fan research into the raising, evolution, battle, and hunting systems of *Digimon World Championship* for Nintendo DS (USA release, game code YDIE).

This repository is **documentation, not a matching decompilation**. It does not rebuild the game, and it does not claim any percentage of the code as decompiled. The work maps the systems players actually use, by reading a Ghidra disassembly of a legally obtained USA cartridge and turning the relevant routines into readable notes and tables.

The questions come from [strayfang007's GameFAQs FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974). This project answers those questions from the game's code and data; it does not reproduce the FAQ itself.

**This is an unofficial fan research project.** It is not affiliated with or endorsed by BANDAI, Toei Animation, Nintendo, or any other rights holder. *Digimon* is the property of its owners.

## Progress

All 61 FAQ questions have an answer. The labels below come from **static analysis** of the decompiled code and data, not from live play or an emulator replay.

| Label | Count | Meaning |
| --- | ---: | --- |
| Confirmed | 54 | The game's code or data supports the answer. |
| Partial | 6 | The answer depends on the situation, or part of it is still open. |
| Hypothesis | 1 | The answer remains untested, or is a matter of opinion. |

Partial questions are #2, #36, #41, #54, #59, and #60. The Hypothesis is #55 (team composition), which is opinion-based. Questions #36, #41, #59, and #60 still need live play to settle the remaining details.

Other documented totals, all checked against the files in this repository:

- **216** named species and **8** egg descriptors, with **477** ordered forward evolution routes (323 that can trigger from an event or from age, 154 that trigger from age only). One Digimon, Vademon, has an empty route header. Source: [`docs/evolution-chart.md`](docs/evolution-chart.md).
- **16** ordinary hunt areas, **4** seasons, and **2** scene lists per area, giving **128** encounter pools and **1,342** listed encounter rows covering **142** distinct Digimon. Source: [`docs/encounter-guide.md`](docs/encounter-guide.md) and [`docs/data/ordinary-hunt-encounters.csv`](docs/data/ordinary-hunt-encounters.csv).

Addresses are written as `MODULE:0xADDR`, for example `OV18:0x0211F080` or `MAIN:0x020C1978`.

Species #187 is written as **Vikemon (in-game: PileVolcanomon)**. The USA cartridge's text bank uses the in-game name; the common English name is given alongside it.

## Toolchain and workflow

- **Ghidra**, with a Nintendo DS loader, to disassemble the USA program and produce decompiler output for the raising, evolution, battle, and hunting overlays.
- **AI-assisted translation** of that assembly and decompiler output into readable C, then checked back against the disassembly.
- **Python 3** scripts that read a *user-supplied* cartridge image, verify its SHA-256, and rebuild derived tables. The verified USA YDIE hash is `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02`.

This repository does not include a ROM, save files, game assets, or bulk Ghidra exports. Short illustrative excerpts of decompiler output appear in [`docs/examples.md`](docs/examples.md).

## Findings

A few results that are useful even if you never open the tables:

- **Growth, not the calendar, is the age clock.** While you raise a Digimon, growth rises by 1 every 2 in-game minutes (about 450 from 07:00 to 22:00) and by 540 when the next day starts at 07:00. Hunting or battling adds 1 per minute. A Mega reverts once growth passes 30,240, which is about the morning of day 31 on a full raising schedule. See [`docs/lifespan-and-growth.md`](docs/lifespan-and-growth.md).
- **One lifespan extension per stage**, from In-Training through Ultimate. Eggs and Megas never get it. A hidden care score from 0 to 100 must be at least 50 when the Digimon grows old, unless a rank-blocked evolution grants the extension instead. See [`docs/care-score.md`](docs/care-score.md).
- **Ordinary hit damage** is `trunc((floor(5A/2) − G) × P / 100)`, then a 1.20 arena-affinity multiplier, a 1.5× critical, and up to +9.9% variance. See [`docs/battle-system.md`](docs/battle-system.md).
- **“Strongest” is not one number.** FAQ #54 compares several measures, including a 7,735 stat-cap total shared by Slayerdramon and Gallantmon, and a 1,957 base hit for ZeedGarurumon, rather than naming a single winner.

The full answer sheet is in [`docs/faq-answers.md`](docs/faq-answers.md). The evolution chart and encounter guide are in `docs/`.

## Using the chart generator

You need a legally obtained dump of the USA cartridge (game code YDIE) whose SHA-256 is `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02`. The script never ships a ROM and will refuse any file that does not match that hash.

```text
python3 tools/build_evolution_chart.py /path/to/your/dump.nds --check
```

`--check` compares the checked-in chart with a fresh decode. Omit `--check` to regenerate `docs/evolution-chart.md`.

## What's next

See [`ROADMAP.md`](ROADMAP.md). The main remaining work is a few cartridge-byte checks that the decompiler export did not contain, and live-play confirmation of the Partial FAQ items that cannot be settled from the files alone.

## License

The documentation and data in this repository are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) by MarsAgnes. See [LICENSE](LICENSE) for the full legal code.

*Digimon World Championship* and its contents belong to Bandai Namco and are not covered by this license. This repository does not include any game files.
