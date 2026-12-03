# Roadmap

This repository documents player-facing systems of *Digimon World Championship* (USA, YDIE). It is not a plan to produce a matching decompilation.

## Still open

- **Cartridge-byte checks for three lifespan details.** The decompiled code shows that a Digimon reverts once growth is strictly greater than its limit, that eggs and Megas never receive a lifespan extension, and that growth rises 1 per 2 raising minutes, 1 per minute of hunting, and 540 at 07:00. The decompiler export did not include the compare instruction at `OV18:0x0211F4E8`, the two stage-limit halfwords (24,480 and 30,240 as immediate values), or the extension-table builder at `OV18:0x0212F7D4`. Those three pieces still need a direct read of a user-supplied cartridge.
- **Live play for FAQ #36, #41, #59, and #60.** These answers are Partial because they depend on a full training route, a rare hunt, or a calendar projection that the files alone cannot finish.
- **Opinion questions.** FAQ #2 (how the game compares with other Digimon titles) and #55 (best team) are left as judgment calls. FAQ #54 lists several ways to read “strongest” and does not name one winner.

## Before publication

- Choose a license. This showcase does not include one yet.
- Keep ROMs, saves, game assets, and bulk Ghidra exports out of the repository.

## Out of scope

- Menus, graphics, and audio, except where they are needed to explain a player-facing rule.
- Wireless or Wi-Fi features.
- Shipping a ROM, a save, or a rebuilt executable.
