# USA wild encounter guide

Choose an area, then use the **season and clock time when you open Hunt**. The gate map keeps that clock time. All windows below use in-game time, from 07:00 through 21:59. Each area has two encounter lists, and their clock windows can differ even when the areas share a season.

**Pool share** shows how much of the starting draw list a Digimon occupies. For example, 2 of 20 slots gives 10%. Catching Digimon can reduce their weight on later visits. The game draws several candidates, can add copies, and checks Petitmon separately. The clock windows, unlocks, listed species and starting shares are **Confirmed** by the USA ROM. The live chance of seeing a given Digimon on a later visit is **Partial**. Rounded shares may total slightly above or below 100%.

Species #187 is written as **Vikemon (in-game: PileVolcanomon)** in the index below.

The [filterable CSV](data/ordinary-hunt-encounters.csv) gives one row per Digimon and pool, with stage, rank, additional unlock, weight, and source addresses. For a Title Match gate, the listed rank is when that match first becomes available. Win the named match to open the area.

| Area | Earliest access | Area | Earliest access |
| --- | --- | --- | --- |
| [Dina Plains](#dina-plains) | Green | [Mecha Plant](#mecha-plant) | Bronze |
| [Drive Savanna](#drive-savanna) | White | [Sewer Road](#sewer-road) | Red |
| [Modular Forest](#modular-forest) | Blue | [Snow Land](#snow-land) | Bronze |
| [Boot Jungle](#boot-jungle) | Red | [Jagged Rocks](#jagged-rocks) | Silver |
| [Slippery Swamp](#slippery-swamp) | Blue | [Magma Mountain](#magma-mountain) | Gold |
| [Wave Coast](#wave-coast) | Bronze | [Sizzling Desert](#sizzling-desert) | Red |
| [S. Bridge Valley](#s-bridge-valley) | White | [Clear Oasis](#clear-oasis) | Gold |
| [Chrome Mines](#chrome-mines) | Bronze | [Linka Ruins](#linka-ruins) | Champ |


## Dina Plains

**Green** · Available from the start. `MAIN:0x020C9B5C`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–12:59, 20:00–21:59 | Nyokimon 20.00% · Kunemon 15.00% · Punimon 15.00% · Tsunomon 15.00% · Elecmon 10.00% · Gaomon 10.00% · Yokomon 10.00% · Nyaromon 5.00% | Confirmed · `MAIN:0x020A1054` |
| Spring | 13:00–19:59 | Nyokimon 23.53% · Punimon 17.65% · Tsunomon 17.65% · Elecmon 11.76% · Gaomon 11.76% · Yokomon 11.76% · Nyaromon 5.88% | Confirmed · `MAIN:0x020A0ED8` |
| Summer | 07:00–12:59, 20:00–21:59 | Nyokimon 23.53% · Elecmon 11.76% · Kunemon 11.76% · Punimon 11.76% · Tsunomon 11.76% · Yokomon 11.76% · Gaomon 5.88% · Nyaromon 5.88% · Triceramon 5.88% | Confirmed · `MAIN:0x020A11B2` |
| Summer | 13:00–19:59 | Nyokimon 26.67% · Elecmon 13.33% · Punimon 13.33% · Tsunomon 13.33% · Yokomon 13.33% · Gaomon 6.67% · Nyaromon 6.67% · Triceramon 6.67% | Confirmed · `MAIN:0x020A102C` |
| Autumn | 07:00–12:59, 20:00–21:59 | Poyomon 25.00% · Kokatorimon 18.75% · Armadillomon 12.50% · Nyokimon 12.50% · Pabumon 12.50% · Tokomon 12.50% · Triceramon 6.25% | Confirmed · `MAIN:0x020A0F7A` |
| Autumn | 13:00–19:59 | Poyomon 25.00% · Kokatorimon 18.75% · Armadillomon 12.50% · Nyokimon 12.50% · Pabumon 12.50% · Tokomon 12.50% · Triceramon 6.25% | Confirmed · `MAIN:0x020A0EB4` |
| Winter | 07:00–12:59, 20:00–21:59 | Poyomon 30.00% · Armadillomon 20.00% · Pabumon 20.00% · Tokomon 20.00% · Kokatorimon 10.00% | Confirmed · `MAIN:0x020A0E46` |
| Winter | 13:00–19:59 | Poyomon 27.27% · Armadillomon 18.18% · Pabumon 18.18% · Tokomon 18.18% · Kokatorimon 9.09% · Yuramon 9.09% | Confirmed · `MAIN:0x020A0E64` |

## Drive Savanna

**White** · Reach White. `MAIN:0x020C9B80`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–10:59, 19:00–21:59 | Terriermon 15.00% · Ankylomon 10.00% · GaoGamon 10.00% · Kiwimon 10.00% · Nyokimon 10.00% · Tyrannomon 10.00% · Agumon 5.00% · Armadillomon 5.00% · Botamon 5.00% · Choromon 5.00% · Gargomon 5.00% · Koromon 5.00% · Rapidmon 5.00% | Confirmed · `MAIN:0x020A1780` |
| Spring | 11:00–18:59 | Terriermon 15.00% · Ankylomon 10.00% · GaoGamon 10.00% · Kiwimon 10.00% · Nyokimon 10.00% · Tyrannomon 10.00% · Agumon 5.00% · Armadillomon 5.00% · Botamon 5.00% · Choromon 5.00% · Gargomon 5.00% · Koromon 5.00% · Rapidmon 5.00% | Confirmed · `MAIN:0x020A17BC` |
| Summer | 07:00–10:59, 19:00–21:59 | Nyokimon 13.04% · Ankylomon 8.70% · Armadillomon 8.70% · Choromon 8.70% · GaoGamon 8.70% · Kiwimon 8.70% · Lynxmon 8.70% · Terriermon 8.70% · Tyrannomon 8.70% · Botamon 4.35% · Gargomon 4.35% · Koromon 4.35% · Rapidmon 4.35% | Confirmed · `MAIN:0x020A179E` |
| Summer | 11:00–18:59 | Nyokimon 13.04% · Ankylomon 8.70% · Armadillomon 8.70% · Choromon 8.70% · GaoGamon 8.70% · Kiwimon 8.70% · Lynxmon 8.70% · Terriermon 8.70% · Tyrannomon 8.70% · Botamon 4.35% · Gargomon 4.35% · Koromon 4.35% · Rapidmon 4.35% | Confirmed · `MAIN:0x020A17DA` |
| Autumn | 07:00–10:59, 19:00–21:59 | Terriermon 12.50% · Agumon 8.33% · Ankylomon 8.33% · Armadillomon 8.33% · Botamon 8.33% · Kiwimon 8.33% · Lynxmon 8.33% · Nyokimon 8.33% · Tyrannomon 8.33% · Choromon 4.17% · Gargomon 4.17% · Koromon 4.17% · Rapidmon 4.17% · Tapirmon 4.17% | Confirmed · `MAIN:0x020A190C` |
| Autumn | 11:00–18:59 | Terriermon 13.04% · Agumon 8.70% · Ankylomon 8.70% · Armadillomon 8.70% · Botamon 8.70% · Kiwimon 8.70% · Lynxmon 8.70% · Nyokimon 8.70% · Tyrannomon 8.70% · Choromon 4.35% · Gargomon 4.35% · Koromon 4.35% · Rapidmon 4.35% | Confirmed · `MAIN:0x020A17F8` |
| Winter | 07:00–10:59, 19:00–21:59 | Ankylomon 14.29% · Armadillomon 14.29% · Botamon 14.29% · Choromon 7.14% · Gargomon 7.14% · Kiwimon 7.14% · Koromon 7.14% · Monochromon 7.14% · Tapirmon 7.14% · Terriermon 7.14% · Veemon 7.14% | Confirmed · `MAIN:0x020A1344` |
| Winter | 11:00–18:59 | Ankylomon 15.38% · Armadillomon 15.38% · Botamon 15.38% · Choromon 7.69% · Gargomon 7.69% · Kiwimon 7.69% · Koromon 7.69% · Monochromon 7.69% · Terriermon 7.69% · Veemon 7.69% | Confirmed · `MAIN:0x020A1314` |

## Modular Forest

**Blue** · Reach Blue. `MAIN:0x020C9BA4`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 12:00–19:59 | Nyokimon 17.39% · Tanemon 17.39% · Mushroomon 13.04% · Motimon 8.70% · Nyaromon 8.70% · Ogremon 8.70% · Pandamon 8.70% · Cherrymon 4.35% · Gazimon 4.35% · Palmon 4.35% · Vegiemon 4.35% | Confirmed · `MAIN:0x020A1518` |
| Spring | 07:00–11:59, 20:00–21:59 | Nyokimon 16.00% · Tanemon 16.00% · Mushroomon 12.00% · Motimon 8.00% · Nyaromon 8.00% · Ogremon 8.00% · Pagumon 8.00% · Pandamon 8.00% · Cherrymon 4.00% · Gazimon 4.00% · Palmon 4.00% · Vegiemon 4.00% | Confirmed · `MAIN:0x020A16B6` |
| Summer | 12:00–19:59 | Nyokimon 13.64% · Tanemon 13.64% · Vegiemon 13.64% · Biyomon 9.09% · Motimon 9.09% · Ogremon 9.09% · Pandamon 9.09% · Cherrymon 4.55% · Gazimon 4.55% · Mushroomon 4.55% · Nyaromon 4.55% · Palmon 4.55% | Confirmed · `MAIN:0x020A169A` |
| Summer | 07:00–11:59, 20:00–21:59 | Nyokimon 12.50% · Tanemon 12.50% · Vegiemon 12.50% · Biyomon 8.33% · Motimon 8.33% · Ogremon 8.33% · Pagumon 8.33% · Pandamon 8.33% · Cherrymon 4.17% · Gazimon 4.17% · Mushroomon 4.17% · Nyaromon 4.17% · Palmon 4.17% | Confirmed · `MAIN:0x020A1816` |
| Autumn | 12:00–19:59 | Mushroomon 20.00% · Kunemon 15.00% · Ogremon 15.00% · Vegiemon 15.00% · Biyomon 10.00% · Pabumon 10.00% · Zurumon 10.00% · Cherrymon 5.00% | Confirmed · `MAIN:0x020A1018` |
| Autumn | 07:00–11:59, 20:00–21:59 | Mushroomon 20.00% · Ogremon 15.00% · Vegiemon 15.00% · Yuramon 15.00% · Biyomon 10.00% · Pabumon 10.00% · Zurumon 10.00% · Cherrymon 5.00% | Confirmed · `MAIN:0x020A0FDC` |
| Winter | 12:00–19:59 | Kunemon 22.22% · Ogremon 22.22% · Pabumon 22.22% · Zurumon 22.22% · Vegiemon 11.11% | Confirmed · `MAIN:0x020A0E38` |
| Winter | 07:00–11:59, 20:00–21:59 | Yuramon 23.08% · DemiDevimon 15.38% · Ogremon 15.38% · Pabumon 15.38% · Zurumon 15.38% · Phantomon 7.69% · Vegiemon 7.69% | Confirmed · `MAIN:0x020A0F0E` |

## Boot Jungle

**Red** · Win Insect Royale (Summer 8). `MAIN:0x020C9BC8`, `MAIN:0x020CDD38`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 14:00–21:59 | RedVegiemon 10.34% · Tanemon 10.34% · Yokomon 10.34% · Aruraumon 6.90% · Floramon 6.90% · Motimon 6.90% · Mushroomon 6.90% · Woodmon 6.90% · Deramon 3.45% · Kabuterimon 3.45% · Kuwagamon 3.45% · Lillymon 3.45% · Numemon 3.45% · Palmon 3.45% · Parrotmon 3.45% · Piximon 3.45% · Psychemon 3.45% · Tentomon 3.45% | Confirmed · `MAIN:0x020A1A8C` |
| Spring | 07:00–13:59 | RedVegiemon 12.50% · Tanemon 12.50% · Yokomon 12.50% · Aruraumon 8.33% · Floramon 8.33% · Motimon 8.33% · Mushroomon 8.33% · Woodmon 8.33% · Deramon 4.17% · Numemon 4.17% · Palmon 4.17% · Parrotmon 4.17% · Psychemon 4.17% | Confirmed · `MAIN:0x020A1834` |
| Summer | 14:00–21:59 | Kabuterimon 8.57% · Kuwagamon 8.57% · RedVegiemon 8.57% · Tanemon 8.57% · Tentomon 8.57% · Woodmon 8.57% · Yokomon 8.57% · Aruraumon 5.71% · Floramon 5.71% · Mushroomon 5.71% · Okuwamon 5.71% · Deramon 2.86% · Motimon 2.86% · Numemon 2.86% · Palmon 2.86% · Parrotmon 2.86% · Psychemon 2.86% | Confirmed · `MAIN:0x020A1A3E` |
| Summer | 07:00–13:59 | RedVegiemon 12.50% · Tanemon 12.50% · Woodmon 12.50% · Yokomon 12.50% · Aruraumon 8.33% · Floramon 8.33% · Mushroomon 8.33% · Deramon 4.17% · Motimon 4.17% · Numemon 4.17% · Palmon 4.17% · Parrotmon 4.17% · Psychemon 4.17% | Confirmed · `MAIN:0x020A1852` |
| Autumn | 14:00–21:59 | Kabuterimon 9.68% · Kuwagamon 9.68% · Palmon 9.68% · Woodmon 9.68% · Yokomon 9.68% · Aruraumon 6.45% · Biyomon 6.45% · RedVegiemon 6.45% · Tanemon 6.45% · Tentomon 6.45% · Cherrymon 3.23% · Deramon 3.23% · Floramon 3.23% · Kunemon 3.23% · Motimon 3.23% · Psychemon 3.23% | Confirmed · `MAIN:0x020A19F6` |
| Autumn | 07:00–13:59 | Palmon 13.64% · Woodmon 13.64% · Yokomon 13.64% · Aruraumon 9.09% · Biyomon 9.09% · RedVegiemon 9.09% · Tanemon 9.09% · Cherrymon 4.55% · Deramon 4.55% · Floramon 4.55% · Motimon 4.55% · Psychemon 4.55% | Confirmed · `MAIN:0x020A16EE` |
| Winter | 14:00–21:59 | Goburimon 12.00% · Palmon 12.00% · Yokomon 12.00% · Aruraumon 8.00% · Motimon 8.00% · RedVegiemon 8.00% · Renamon 8.00% · Biyomon 4.00% · Cherrymon 4.00% · Deramon 4.00% · Floramon 4.00% · Kabuterimon 4.00% · Kuwagamon 4.00% · Psychemon 4.00% · Woodmon 4.00% | Confirmed · `MAIN:0x020A198E` |
| Winter | 07:00–13:59 | Goburimon 12.00% · Palmon 12.00% · Yokomon 12.00% · Aruraumon 8.00% · Motimon 8.00% · RedVegiemon 8.00% · Renamon 8.00% · Yuramon 8.00% · Biyomon 4.00% · Cherrymon 4.00% · Deramon 4.00% · Floramon 4.00% · Psychemon 4.00% · Woodmon 4.00% | Confirmed · `MAIN:0x020A194C` |

## Slippery Swamp

**Blue** · Reach Blue. `MAIN:0x020C9BEC`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–11:59, 19:00–21:59 | Otamamon 14.29% · Geremon 9.52% · Gizamon 9.52% · Mushroomon 9.52% · Pabumon 9.52% · Pichimon 9.52% · Poyomon 9.52% · Tanemon 9.52% · Zurumon 9.52% · Gekomon 4.76% · Motimon 4.76% | Confirmed · `MAIN:0x020A154C` |
| Spring | 12:00–18:59 | Otamamon 14.29% · Geremon 9.52% · Gizamon 9.52% · Mushroomon 9.52% · Pabumon 9.52% · Pichimon 9.52% · Poyomon 9.52% · Tanemon 9.52% · Zurumon 9.52% · Gekomon 4.76% · Motimon 4.76% | Confirmed · `MAIN:0x020A14FE` |
| Summer | 07:00–11:59, 19:00–21:59 | Otamamon 15.38% · Gekomon 7.69% · Geremon 7.69% · Gizamon 7.69% · Kamemon 7.69% · Mushroomon 7.69% · Pabumon 7.69% · Pichimon 7.69% · Poyomon 7.69% · Tanemon 7.69% · Zurumon 7.69% · Motimon 3.85% · ShogunGekomon 3.85% | Confirmed · `MAIN:0x020A1870` |
| Summer | 12:00–18:59 | Otamamon 15.38% · Gekomon 7.69% · Geremon 7.69% · Gizamon 7.69% · Kamemon 7.69% · Mushroomon 7.69% · Pabumon 7.69% · Pichimon 7.69% · Poyomon 7.69% · Tanemon 7.69% · Zurumon 7.69% · Motimon 3.85% · ShogunGekomon 3.85% | Confirmed · `MAIN:0x020A1726` |
| Autumn | 07:00–11:59, 19:00–21:59 | Gekomon 13.04% · Pabumon 13.04% · Pichimon 13.04% · Bukamon 8.70% · Kamemon 8.70% · Motimon 8.70% · Numemon 8.70% · Poyomon 8.70% · Gizamon 4.35% · Mushroomon 4.35% · Otamamon 4.35% · ShogunGekomon 4.35% | Confirmed · `MAIN:0x020A170A` |
| Autumn | 12:00–18:59 | Gekomon 13.04% · Pabumon 13.04% · Pichimon 13.04% · Bukamon 8.70% · Kamemon 8.70% · Motimon 8.70% · Numemon 8.70% · Poyomon 8.70% · Gizamon 4.35% · Mushroomon 4.35% · Otamamon 4.35% · ShogunGekomon 4.35% | Confirmed · `MAIN:0x020A1582` |
| Winter | 07:00–11:59, 19:00–21:59 | Pabumon 16.67% · Pichimon 16.67% · Poyomon 16.67% · Bukamon 11.11% · Motimon 11.11% · Numemon 11.11% · Gizamon 5.56% · Mushroomon 5.56% · Otamamon 5.56% | Confirmed · `MAIN:0x020A11C8` |
| Winter | 12:00–18:59 | Pabumon 16.67% · Pichimon 16.67% · Poyomon 16.67% · Bukamon 11.11% · Motimon 11.11% · Numemon 11.11% · Gizamon 5.56% · Mushroomon 5.56% · Otamamon 5.56% | Confirmed · `MAIN:0x020A11DE` |

## Wave Coast

**Bronze** · Reach Bronze. `MAIN:0x020C9C10`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 08:00–14:59 | Divermon 18.18% · Kamemon 18.18% · Pichimon 18.18% · ShogunGekomon 18.18% · Bukamon 9.09% · Gesomon 9.09% · Shellmon 9.09% | Confirmed · `MAIN:0x020A0F44` |
| Spring | 07:00–07:59, 15:00–21:59 | Divermon 13.33% · Kamemon 13.33% · Pichimon 13.33% · Seadramon 13.33% · ShogunGekomon 13.33% · Bukamon 6.67% · Gesomon 6.67% · MegaSeadramon 6.67% · Raremon 6.67% · Shellmon 6.67% | Confirmed · `MAIN:0x020A129C` |
| Summer | 08:00–14:59 | Kamemon 27.27% · Divermon 18.18% · Pichimon 18.18% · Bukamon 9.09% · Dragomon 9.09% · Gesomon 9.09% · Shellmon 9.09% | Confirmed · `MAIN:0x020A0F20` |
| Summer | 07:00–07:59, 15:00–21:59 | Kamemon 20.00% · Divermon 13.33% · Pichimon 13.33% · Seadramon 13.33% · Bukamon 6.67% · Dragomon 6.67% · Gesomon 6.67% · MegaSeadramon 6.67% · Raremon 6.67% · Shellmon 6.67% | Confirmed · `MAIN:0x020A120C` |
| Autumn | 08:00–14:59 | Gesomon 20.00% · Shellmon 20.00% · Bukamon 13.33% · Gomamon 13.33% · Pichimon 13.33% · Divermon 6.67% · Dragomon 6.67% · Whamon 6.67% | Confirmed · `MAIN:0x020A0FA0` |
| Autumn | 07:00–07:59, 15:00–21:59 | Gesomon 17.65% · Shellmon 17.65% · Bukamon 11.76% · Gomamon 11.76% · Pichimon 11.76% · Divermon 5.88% · Dragomon 5.88% · Raremon 5.88% · Seadramon 5.88% · Whamon 5.88% | Confirmed · `MAIN:0x020A1224` |
| Winter | 08:00–14:59 | Gesomon 28.57% · Bukamon 14.29% · Gomamon 14.29% · Pichimon 14.29% · Shellmon 14.29% · Divermon 7.14% · Whamon 7.14% | Confirmed · `MAIN:0x020A0F56` |
| Winter | 07:00–07:59, 15:00–21:59 | Gesomon 25.00% · Bukamon 12.50% · Gomamon 12.50% · Pichimon 12.50% · Shellmon 12.50% · Divermon 6.25% · Raremon 6.25% · Seadramon 6.25% · Whamon 6.25% | Confirmed · `MAIN:0x020A1094` |

## S. Bridge Valley

**White** · Reach White. `MAIN:0x020C9C34`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 08:00–15:59 | Biyomon 15.79% · Yokomon 15.79% · Centarumon 10.53% · Elecmon 10.53% · Goburimon 10.53% · Patamon 10.53% · Akatorimon 5.26% · Birdramon 5.26% · Etemon 5.26% · Mokumon 5.26% · Veemon 5.26% | Confirmed · `MAIN:0x020A135E` |
| Spring | 07:00–07:59, 16:00–21:59 | Biyomon 15.79% · Yokomon 15.79% · Centarumon 10.53% · Elecmon 10.53% · Goburimon 10.53% · Patamon 10.53% · Akatorimon 5.26% · Birdramon 5.26% · Etemon 5.26% · Mokumon 5.26% · Veemon 5.26% | Confirmed · `MAIN:0x020A1392` |
| Summer | 08:00–15:59 | Birdramon 13.33% · Centarumon 13.33% · Elecmon 13.33% · Goburimon 13.33% · Patamon 13.33% · Akatorimon 6.67% · Etemon 6.67% · Mokumon 6.67% · Veemon 6.67% · Yokomon 6.67% | Confirmed · `MAIN:0x020A12FC` |
| Summer | 07:00–07:59, 16:00–21:59 | Birdramon 13.33% · Centarumon 13.33% · Elecmon 13.33% · Goburimon 13.33% · Patamon 13.33% · Akatorimon 6.67% · Etemon 6.67% · Mokumon 6.67% · Veemon 6.67% · Yokomon 6.67% | Confirmed · `MAIN:0x020A132C` |
| Autumn | 08:00–15:59 | Yokomon 17.65% · Akatorimon 11.76% · Birdramon 11.76% · Goburimon 11.76% · Patamon 11.76% · Centarumon 5.88% · Mokumon 5.88% · Pandamon 5.88% · Parrotmon 5.88% · Peckmon 5.88% · Tokomon 5.88% | Confirmed · `MAIN:0x020A1378` |
| Autumn | 07:00–07:59, 16:00–21:59 | Yokomon 17.65% · Akatorimon 11.76% · Birdramon 11.76% · Goburimon 11.76% · Patamon 11.76% · Centarumon 5.88% · Mokumon 5.88% · Pandamon 5.88% · Parrotmon 5.88% · Peckmon 5.88% · Tokomon 5.88% | Confirmed · `MAIN:0x020A13AC` |
| Winter | 08:00–15:59 | Akatorimon 16.67% · Biyomon 16.67% · Yokomon 16.67% · Centarumon 8.33% · Mokumon 8.33% · Pandamon 8.33% · Parrotmon 8.33% · Peckmon 8.33% · Tokomon 8.33% | Confirmed · `MAIN:0x020A1068` |
| Winter | 07:00–07:59, 16:00–21:59 | Akatorimon 13.33% · Biyomon 13.33% · Tsukaimon 13.33% · Yokomon 13.33% · Centarumon 6.67% · DemiDevimon 6.67% · Mokumon 6.67% · Pandamon 6.67% · Parrotmon 6.67% · Peckmon 6.67% · Tokomon 6.67% | Confirmed · `MAIN:0x020A13C6` |

## Chrome Mines

**Bronze** · Reach Bronze. `MAIN:0x020C9C58`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 15:00–21:59 | DarkTyrannomon 16.67% · Elecmon 16.67% · Gotsumon 16.67% · Kapurimon 16.67% · Mushroomon 16.67% · ToyAgumon 16.67% | Confirmed · `MAIN:0x020A0E54` |
| Spring | 07:00–14:59 | DarkTyrannomon 13.33% · Elecmon 13.33% · Gotsumon 13.33% · Kapurimon 13.33% · Mushroomon 13.33% · Saberdramon 13.33% · SkullGreymon 13.33% · DemiDevimon 6.67% | Confirmed · `MAIN:0x020A0F8C` |
| Summer | 15:00–21:59 | DarkTyrannomon 15.38% · Gotsumon 15.38% · Kapurimon 15.38% · Mushroomon 15.38% · ToyAgumon 15.38% · Elecmon 7.69% · MetalTyrannomon 7.69% · Numemon 7.69% | Confirmed · `MAIN:0x020A1040` |
| Summer | 07:00–14:59 | Bakemon 22.22% · DarkTyrannomon 11.11% · Gotsumon 11.11% · Kapurimon 11.11% · Mushroomon 11.11% · Saberdramon 11.11% · DemiDevimon 5.56% · Elecmon 5.56% · MetalTyrannomon 5.56% · Numemon 5.56% | Confirmed · `MAIN:0x020A123C` |
| Autumn | 15:00–21:59 | Elecmon 14.29% · Gazimon 14.29% · Gotsumon 14.29% · Mokumon 14.29% · Monochromon 14.29% · Ogremon 14.29% · MetalTyrannomon 7.14% · Numemon 7.14% | Confirmed · `MAIN:0x020A0FB4` |
| Autumn | 07:00–14:59 | Elecmon 13.33% · Gazimon 13.33% · Gotsumon 13.33% · Mokumon 13.33% · Monochromon 13.33% · Ogremon 13.33% · BlackAgumon 6.67% · MetalTyrannomon 6.67% · Numemon 6.67% | Confirmed · `MAIN:0x020A1186` |
| Winter | 15:00–21:59 | Gazimon 16.67% · Gotsumon 16.67% · Mokumon 16.67% · Monochromon 16.67% · Ogremon 16.67% · Elecmon 8.33% · MetalTyrannomon 8.33% | Confirmed · `MAIN:0x020A0F68` |
| Winter | 07:00–14:59 | Gazimon 14.29% · Gotsumon 14.29% · Mokumon 14.29% · Monochromon 14.29% · Ogremon 14.29% · Devidramon 7.14% · Elecmon 7.14% · MetalTyrannomon 7.14% · Phantomon 7.14% | Confirmed · `MAIN:0x020A10D6` |

## Mecha Plant

**Bronze** · Win Metal Armageddon (Autumn 3). `MAIN:0x020C9C7C`, `MAIN:0x020CDD10`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 14:00–21:59 | Hagurumon 15.79% · Choromon 10.53% · Elecmon 10.53% · Kapurimon 10.53% · Mamemon 10.53% · Monzaemon 10.53% · ToyAgumon 10.53% · Andromon 5.26% · Guardromon 5.26% · MetalTyrannomon 5.26% · Starmon 5.26% | Confirmed · `MAIN:0x020A13FA` |
| Spring | 07:00–13:59 | Hagurumon 17.65% · Choromon 11.76% · Elecmon 11.76% · Kapurimon 11.76% · Mamemon 11.76% · Monzaemon 11.76% · Andromon 5.88% · Guardromon 5.88% · MetalTyrannomon 5.88% · Starmon 5.88% | Confirmed · `MAIN:0x020A12B4` |
| Summer | 14:00–21:59 | Hagurumon 18.75% · Choromon 12.50% · Elecmon 12.50% · Kapurimon 12.50% · ToyAgumon 12.50% · Andromon 6.25% · Clockmon 6.25% · Guardromon 6.25% · Mamemon 6.25% · MetalTyrannomon 6.25% | Confirmed · `MAIN:0x020A1254` |
| Summer | 07:00–13:59 | Bakemon 21.05% · Hagurumon 15.79% · Choromon 10.53% · Elecmon 10.53% · Kapurimon 10.53% · Andromon 5.26% · Clockmon 5.26% · Guardromon 5.26% · Mamemon 5.26% · MetalTyrannomon 5.26% · Raremon 5.26% | Confirmed · `MAIN:0x020A142E` |
| Autumn | 14:00–21:59 | Thundermon 18.75% · Choromon 12.50% · Kapurimon 12.50% · SuperStarmon 12.50% · ToyAgumon 12.50% · Candlemon 6.25% · Clockmon 6.25% · Guardromon 6.25% · Hagurumon 6.25% · Monzaemon 6.25% | Confirmed · `MAIN:0x020A126C` |
| Autumn | 07:00–13:59 | Thundermon 21.43% · Choromon 14.29% · Kapurimon 14.29% · SuperStarmon 14.29% · Clockmon 7.14% · Guardromon 7.14% · Hagurumon 7.14% · Monzaemon 7.14% · Raremon 7.14% | Confirmed · `MAIN:0x020A1102` |
| Winter | 14:00–21:59 | Thundermon 16.67% · Choromon 11.11% · Icemon 11.11% · Kapurimon 11.11% · SuperStarmon 11.11% · ToyAgumon 11.11% · Candlemon 5.56% · Clockmon 5.56% · Hagurumon 5.56% · Monzaemon 5.56% · Starmon 5.56% | Confirmed · `MAIN:0x020A1414` |
| Winter | 07:00–13:59 | Thundermon 17.65% · Choromon 11.76% · Icemon 11.76% · Kapurimon 11.76% · SuperStarmon 11.76% · Wizardmon 11.76% · Clockmon 5.88% · Hagurumon 5.88% · Monzaemon 5.88% · Starmon 5.88% | Confirmed · `MAIN:0x020A1284` |

## Sewer Road

**Red** · Reach Red. `MAIN:0x020C9CA0`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–07:59, 15:00–21:59 | Kapurimon 13.64% · Sukamon 13.64% · Clockmon 9.09% · Gesomon 9.09% · Gizamon 9.09% · Numemon 9.09% · Poyomon 9.09% · Zurumon 9.09% · Choromon 4.55% · Garbagemon 4.55% · Geremon 4.55% · Vademon 4.55% | Confirmed · `MAIN:0x020A15D6` |
| Spring | 08:00–14:59 | Kapurimon 11.54% · Sukamon 11.54% · Clockmon 7.69% · Gesomon 7.69% · Gizamon 7.69% · Numemon 7.69% · Poyomon 7.69% · Raremon 7.69% · Tsukaimon 7.69% · Zurumon 7.69% · Choromon 3.85% · Garbagemon 3.85% · Geremon 3.85% · Vademon 3.85% | Confirmed · `MAIN:0x020A18AC` |
| Summer | 07:00–07:59, 15:00–21:59 | Sukamon 14.29% · Clockmon 9.52% · Gesomon 9.52% · Kamemon 9.52% · Kapurimon 9.52% · Numemon 9.52% · Poyomon 9.52% · Zurumon 9.52% · Choromon 4.76% · Garbagemon 4.76% · Geremon 4.76% · Vademon 4.76% | Confirmed · `MAIN:0x020A15F2` |
| Summer | 08:00–14:59 | Bakemon 14.29% · Sukamon 10.71% · Clockmon 7.14% · Gesomon 7.14% · Kamemon 7.14% · Kapurimon 7.14% · Numemon 7.14% · Poyomon 7.14% · Raremon 7.14% · Zurumon 7.14% · Choromon 3.57% · Garbagemon 3.57% · Geremon 3.57% · Tsukaimon 3.57% · Vademon 3.57% | Confirmed · `MAIN:0x020A196C` |
| Autumn | 07:00–07:59, 15:00–21:59 | Otamamon 13.64% · Poyomon 13.64% · Zurumon 13.64% · Clockmon 9.09% · Gesomon 9.09% · Kamemon 9.09% · Numemon 9.09% · Choromon 4.55% · Garbagemon 4.55% · Geremon 4.55% · Sukamon 4.55% · Vademon 4.55% | Confirmed · `MAIN:0x020A160E` |
| Autumn | 08:00–14:59 | Otamamon 11.54% · Poyomon 11.54% · Zurumon 11.54% · Clockmon 7.69% · DemiDevimon 7.69% · Gesomon 7.69% · Kamemon 7.69% · Numemon 7.69% · Raremon 7.69% · Choromon 3.85% · Garbagemon 3.85% · Geremon 3.85% · Sukamon 3.85% · Vademon 3.85% | Confirmed · `MAIN:0x020A18CC` |
| Winter | 07:00–07:59, 15:00–21:59 | Poyomon 15.79% · Zurumon 15.79% · Clockmon 10.53% · Gesomon 10.53% · Gizamon 10.53% · Numemon 10.53% · Choromon 5.26% · Garbagemon 5.26% · Geremon 5.26% · Sukamon 5.26% · Vademon 5.26% | Confirmed · `MAIN:0x020A1462` |
| Winter | 08:00–14:59 | Poyomon 12.50% · Zurumon 12.50% · Clockmon 8.33% · DemiDevimon 8.33% · Gesomon 8.33% · Gizamon 8.33% · Numemon 8.33% · Raremon 8.33% · Choromon 4.17% · Garbagemon 4.17% · Geremon 4.17% · Phantomon 4.17% · Sukamon 4.17% · Vademon 4.17% | Confirmed · `MAIN:0x020A18EC` |

## Snow Land

**Bronze** · Win Silver Freeze (Winter 4). `MAIN:0x020C9CC4`, `MAIN:0x020CD720`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 12:00–19:59 | Bukamon 11.11% · Gabumon 11.11% · Gomamon 11.11% · Gururumon 11.11% · Icemon 11.11% · Mammothmon 11.11% · WereGarurumon (Virus) 11.11% · Frigimon 5.56% · Garurumon (Virus) 5.56% · SnowAgumon 5.56% · Tsunomon 5.56% | Confirmed · `MAIN:0x020A1496` |
| Spring | 07:00–11:59, 20:00–21:59 | Yuramon 13.64% · Bukamon 9.09% · Gabumon 9.09% · Gomamon 9.09% · Gururumon 9.09% · Icemon 9.09% · Mammothmon 9.09% · Mojyamon 9.09% · WereGarurumon (Virus) 9.09% · Frigimon 4.55% · Garurumon (Virus) 4.55% · Tsunomon 4.55% | Confirmed · `MAIN:0x020A1646` |
| Summer | 12:00–19:59 | Bukamon 14.29% · Gabumon 14.29% · Garurumon (Virus) 14.29% · Gomamon 14.29% · Gururumon 14.29% · Icemon 7.14% · Mammothmon 7.14% · Tsunomon 7.14% · WereGarurumon (Virus) 7.14% | Confirmed · `MAIN:0x020A115A` |
| Summer | 07:00–11:59, 20:00–21:59 | Yuramon 15.79% · Bukamon 10.53% · Gabumon 10.53% · Garurumon (Virus) 10.53% · Gomamon 10.53% · Gururumon 10.53% · Mojyamon 10.53% · Icemon 5.26% · Mammothmon 5.26% · Tsunomon 5.26% · WereGarurumon (Virus) 5.26% | Confirmed · `MAIN:0x020A14E4` |
| Autumn | 12:00–19:59 | YukimiBotamon 15.79% · Frigimon 10.53% · Gabumon 10.53% · Garurumon (Vaccine) 10.53% · Gomamon 10.53% · Icemon 10.53% · Ikkakumon 10.53% · Bukamon 5.26% · Mammothmon 5.26% · SnowAgumon 5.26% · WereGarurumon (Vaccine) 5.26% | Confirmed · `MAIN:0x020A14B0` |
| Autumn | 07:00–11:59, 20:00–21:59 | Frigimon 11.76% · Gabumon 11.76% · Garurumon (Vaccine) 11.76% · Gomamon 11.76% · Icemon 11.76% · Ikkakumon 11.76% · Mojyamon 11.76% · Bukamon 5.88% · Mammothmon 5.88% · WereGarurumon (Vaccine) 5.88% | Confirmed · `MAIN:0x020A12CC` |
| Winter | 12:00–19:59 | Frigimon 12.00% · Icemon 12.00% · YukimiBotamon 12.00% · Gabumon 8.00% · Gomamon 8.00% · Ikkakumon 8.00% · Mammothmon 8.00% · Psychemon 8.00% · SnowAgumon 8.00% · WereGarurumon (Vaccine) 8.00% · Bukamon 4.00% · Garurumon (Vaccine) 4.00% | Confirmed · `MAIN:0x020A162A` |
| Winter | 07:00–11:59, 20:00–21:59 | Frigimon 13.64% · Icemon 13.64% · Gabumon 9.09% · Gomamon 9.09% · Ikkakumon 9.09% · Mammothmon 9.09% · Mojyamon 9.09% · Psychemon 9.09% · WereGarurumon (Vaccine) 9.09% · Bukamon 4.55% · Garurumon (Vaccine) 4.55% | Confirmed · `MAIN:0x020A1532` |

## Jagged Rocks

**Silver** · Reach Silver. `MAIN:0x020C9CE8`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–13:59, 21:00–21:59 | Falcomon 16.67% · Yokomon 16.67% · Airdramon 11.11% · Greymon 11.11% · Patamon 11.11% · Peckmon 11.11% · Unimon 11.11% · Gotsumon 5.56% · Parrotmon 5.56% | Confirmed · `MAIN:0x020A10C0` |
| Spring | 14:00–20:59 | Falcomon 16.67% · Yokomon 16.67% · Airdramon 11.11% · Greymon 11.11% · Patamon 11.11% · Peckmon 11.11% · Unimon 11.11% · Gotsumon 5.56% · Parrotmon 5.56% | Confirmed · `MAIN:0x020A1144` |
| Summer | 07:00–13:59, 21:00–21:59 | Unimon 14.29% · Airdramon 9.52% · Birdramon 9.52% · Greymon 9.52% · Patamon 9.52% · Peckmon 9.52% · Tokomon 9.52% · Yokomon 9.52% · Etemon 4.76% · Falcomon 4.76% · Gotsumon 4.76% · Parrotmon 4.76% | Confirmed · `MAIN:0x020A167E` |
| Summer | 14:00–20:59 | Unimon 14.29% · Airdramon 9.52% · Birdramon 9.52% · Greymon 9.52% · Patamon 9.52% · Peckmon 9.52% · Tokomon 9.52% · Yokomon 9.52% · Etemon 4.76% · Falcomon 4.76% · Gotsumon 4.76% · Parrotmon 4.76% | Confirmed · `MAIN:0x020A16D2` |
| Autumn | 07:00–13:59, 21:00–21:59 | Birdramon 20.00% · Tokomon 20.00% · Airdramon 10.00% · Falcomon 10.00% · Gotsumon 10.00% · Patamon 10.00% · Unimon 10.00% · Yokomon 10.00% | Confirmed · `MAIN:0x020A0FF0` |
| Autumn | 14:00–20:59 | Birdramon 16.67% · Saberdramon 16.67% · Tokomon 16.67% · Airdramon 8.33% · Falcomon 8.33% · Gotsumon 8.33% · Patamon 8.33% · Unimon 8.33% · Yokomon 8.33% | Confirmed · `MAIN:0x020A119C` |
| Winter | 07:00–13:59, 21:00–21:59 | Tokomon 33.33% · Airdramon 11.11% · Gotsumon 11.11% · Patamon 11.11% · SnowAgumon 11.11% · Unimon 11.11% · Yokomon 11.11% | Confirmed · `MAIN:0x020A0EEA` |
| Winter | 14:00–20:59 | Tokomon 30.00% · Saberdramon 20.00% · Airdramon 10.00% · Gotsumon 10.00% · Patamon 10.00% · Unimon 10.00% · Yokomon 10.00% | Confirmed · `MAIN:0x020A0EFC` |

## Magma Mountain

**Gold** · Reach Gold. `MAIN:0x020C9D0C`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 10:00–16:59 | GeoGreymon 13.33% · Mokumon 13.33% · Lynxmon 10.00% · Agumon 6.67% · Botamon 6.67% · Coronamon 6.67% · DemiMeramon 6.67% · Koromon 6.67% · Meramon 6.67% · Tyrannomon 6.67% · Gotsumon 3.33% · Guilmon 3.33% · MetalGreymon (Virus) 3.33% · RedVegiemon 3.33% · Triceramon 3.33% | Confirmed · `MAIN:0x020A19B0` |
| Spring | 07:00–09:59, 17:00–21:59 | GeoGreymon 16.67% · Mokumon 16.67% · Lynxmon 12.50% · Agumon 8.33% · Botamon 8.33% · Koromon 8.33% · Tyrannomon 8.33% · Gotsumon 4.17% · Guilmon 4.17% · MetalGreymon (Virus) 4.17% · RedVegiemon 4.17% · Triceramon 4.17% | Confirmed · `MAIN:0x020A1566` |
| Summer | 10:00–16:59 | DemiMeramon 11.11% · Koromon 11.11% · Meramon 11.11% · Mokumon 11.11% · Lynxmon 8.33% · Agumon 5.56% · Botamon 5.56% · Coronamon 5.56% · GeoGreymon 5.56% · Guilmon 5.56% · Tyrannomon 5.56% · Gotsumon 2.78% · MetalGreymon (Virus) 2.78% · RedVegiemon 2.78% · Sunmon 2.78% · Triceramon 2.78% | Confirmed · `MAIN:0x020A1A1A` |
| Summer | 07:00–09:59, 17:00–21:59 | Koromon 16.00% · Mokumon 16.00% · Lynxmon 12.00% · Agumon 8.00% · Botamon 8.00% · GeoGreymon 8.00% · Guilmon 8.00% · Tyrannomon 8.00% · Gotsumon 4.00% · MetalGreymon (Virus) 4.00% · RedVegiemon 4.00% · Triceramon 4.00% | Confirmed · `MAIN:0x020A159E` |
| Autumn | 10:00–16:59 | Koromon 15.00% · Agumon 10.00% · DemiMeramon 10.00% · Meramon 10.00% · Mokumon 10.00% · Tyrannomon 10.00% · Birdramon 5.00% · Coronamon 5.00% · GeoGreymon 5.00% · Gotsumon 5.00% · RedVegiemon 5.00% · Sunmon 5.00% · Triceramon 5.00% | Confirmed · `MAIN:0x020A188E` |
| Autumn | 07:00–09:59, 17:00–21:59 | Koromon 21.43% · Agumon 14.29% · Mokumon 14.29% · Tyrannomon 14.29% · Birdramon 7.14% · GeoGreymon 7.14% · Gotsumon 7.14% · RedVegiemon 7.14% · Triceramon 7.14% | Confirmed · `MAIN:0x020A1170` |
| Winter | 10:00–16:59 | DemiMeramon 18.18% · Mokumon 18.18% · Tyrannomon 18.18% · Agumon 9.09% · Birdramon 9.09% · Gotsumon 9.09% · Meramon 9.09% · Triceramon 9.09% | Confirmed · `MAIN:0x020A1004` |
| Winter | 07:00–09:59, 17:00–21:59 | Mokumon 25.00% · Tyrannomon 25.00% · Agumon 12.50% · Birdramon 12.50% · Gotsumon 12.50% · Triceramon 12.50% | Confirmed · `MAIN:0x020A0EA4` |

## Sizzling Desert

**Red** · Reach Red. `MAIN:0x020C9D30`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 12:00–19:59 | Togemon 23.53% · Lynxmon 17.65% · Armadillomon 11.76% · Candlemon 11.76% · Punimon 11.76% · DemiMeramon 5.88% · Mokumon 5.88% · Tapirmon 5.88% · Tsunomon 5.88% | Confirmed · `MAIN:0x020A10EC` |
| Spring | 07:00–11:59, 20:00–21:59 | Togemon 30.77% · Lynxmon 23.08% · Armadillomon 15.38% · Punimon 15.38% · Mokumon 7.69% · Tsunomon 7.69% | Confirmed · `MAIN:0x020A0E94` |
| Summer | 12:00–19:59 | DemiMeramon 16.00% · Mokumon 16.00% · Candlemon 12.00% · Punimon 12.00% · Togemon 12.00% · Armadillomon 8.00% · Coronamon 8.00% · Lynxmon 8.00% · Monochromon 4.00% · Tapirmon 4.00% | Confirmed · `MAIN:0x020A11F4` |
| Summer | 07:00–11:59, 20:00–21:59 | Mokumon 26.67% · Punimon 20.00% · Togemon 20.00% · Armadillomon 13.33% · Lynxmon 13.33% · Monochromon 6.67% | Confirmed · `MAIN:0x020A0E84` |
| Autumn | 12:00–19:59 | Airdramon 12.50% · DemiMeramon 12.50% · Falcomon 12.50% · Gotsumon 12.50% · Kapurimon 12.50% · Monochromon 12.50% · Zurumon 12.50% · Coronamon 6.25% · Togemon 6.25% | Confirmed · `MAIN:0x020A107E` |
| Autumn | 07:00–11:59, 20:00–21:59 | Airdramon 13.33% · Falcomon 13.33% · Gotsumon 13.33% · Kapurimon 13.33% · Monochromon 13.33% · Zurumon 13.33% · Moonmon 6.67% · SkullGreymon 6.67% · Togemon 6.67% | Confirmed · `MAIN:0x020A10AA` |
| Winter | 12:00–19:59 | Kapurimon 20.00% · Monochromon 20.00% · Zurumon 20.00% · Airdramon 10.00% · Falcomon 10.00% · Gotsumon 10.00% · Tsunomon 10.00% | Confirmed · `MAIN:0x020A0EC6` |
| Winter | 07:00–11:59, 20:00–21:59 | Kapurimon 12.50% · Monochromon 12.50% · Yuramon 12.50% · Zurumon 12.50% · Airdramon 6.25% · Devimon 6.25% · Falcomon 6.25% · Gotsumon 6.25% · Moonmon 6.25% · Phantomon 6.25% · SkullGreymon 6.25% · Tsunomon 6.25% | Confirmed · `MAIN:0x020A15BA` |

## Clear Oasis

**Gold** · Reach Gold. `MAIN:0x020C9D54`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–13:59, 21:00–21:59 | Ankylomon 9.09% · Centarumon 9.09% · Dragomon 9.09% · Gargomon 9.09% · Meramon 9.09% · Nyokimon 9.09% · ShogunGekomon 9.09% · SuperStarmon 9.09% · Unimon 9.09% · Cherrymon 4.55% · Lillymon 4.55% · Piximon 4.55% · Triceramon 4.55% | Confirmed · `MAIN:0x020A1744` |
| Spring | 14:00–20:59 | Ankylomon 10.00% · Centarumon 10.00% · Dragomon 10.00% · Gargomon 10.00% · Moonmon 10.00% · Nyokimon 10.00% · ShogunGekomon 10.00% · SuperStarmon 10.00% · Unimon 10.00% · Cherrymon 5.00% · Triceramon 5.00% | Confirmed · `MAIN:0x020A1448` |
| Summer | 07:00–13:59, 21:00–21:59 | Ankylomon 10.00% · Centarumon 10.00% · Dragomon 10.00% · Gargomon 10.00% · Meramon 10.00% · Nyokimon 10.00% · ShogunGekomon 10.00% · SuperStarmon 10.00% · Unimon 10.00% · Lillymon 5.00% · Piximon 5.00% | Confirmed · `MAIN:0x020A13E0` |
| Summer | 14:00–20:59 | Ankylomon 11.11% · Centarumon 11.11% · Dragomon 11.11% · Gargomon 11.11% · Moonmon 11.11% · Nyokimon 11.11% · ShogunGekomon 11.11% · SuperStarmon 11.11% · Unimon 11.11% | Confirmed · `MAIN:0x020A1118` |
| Autumn | 07:00–13:59, 21:00–21:59 | Airdramon 22.22% · Nyokimon 22.22% · Tortomon 22.22% · Etemon 11.11% · Monzaemon 11.11% · Piximon 11.11% | Confirmed · `MAIN:0x020A0E74` |
| Autumn | 14:00–20:59 | Airdramon 15.38% · Devidramon 15.38% · Nyokimon 15.38% · Seadramon 15.38% · Tortomon 15.38% · Etemon 7.69% · MegaSeadramon 7.69% · Monzaemon 7.69% | Confirmed · `MAIN:0x020A0FC8` |
| Winter | 07:00–13:59, 21:00–21:59 | Airdramon 18.18% · Cherrymon 18.18% · Nyokimon 18.18% · Tortomon 18.18% · Monzaemon 9.09% · Piximon 9.09% · Triceramon 9.09% | Confirmed · `MAIN:0x020A0F32` |
| Winter | 14:00–20:59 | Airdramon 13.33% · Cherrymon 13.33% · Devidramon 13.33% · Nyokimon 13.33% · Seadramon 13.33% · Tortomon 13.33% · MegaSeadramon 6.67% · Monzaemon 6.67% · Triceramon 6.67% | Confirmed · `MAIN:0x020A112E` |

## Linka Ruins

**Champ** · Reach Champ. `MAIN:0x020C9D78`

| Season | In-game entry time | Digimon and pool share | Evidence |
| --- | --- | --- | --- |
| Spring | 07:00–07:59, 16:00–21:59 | Coronamon 13.33% · Guardromon 13.33% · Salamon 13.33% · Sunmon 13.33% · Knightmon 6.67% · Lillymon 6.67% · Piximon 6.67% · Psychemon 6.67% · Rapidmon 6.67% · Scorpiomon 6.67% · Veemon 6.67% | Confirmed · `MAIN:0x020A147C` |
| Spring | 08:00–15:59 | BlackAgumon 15.38% · Guardromon 15.38% · Salamon 15.38% · Devidramon 7.69% · Knightmon 7.69% · Psychemon 7.69% · Rapidmon 7.69% · Scorpiomon 7.69% · Veemon 7.69% · Wizardmon 7.69% | Confirmed · `MAIN:0x020A12E4` |
| Summer | 07:00–07:59, 16:00–21:59 | Coronamon 10.00% · Guardromon 10.00% · MetalGreymon (Virus) 10.00% · Monzaemon 10.00% · Salamon 10.00% · Sunmon 10.00% · Veemon 10.00% · Knightmon 5.00% · Lillymon 5.00% · Piximon 5.00% · Psychemon 5.00% · Rapidmon 5.00% · Scorpiomon 5.00% | Confirmed · `MAIN:0x020A1762` |
| Summer | 08:00–15:59 | BlackAgumon 11.11% · Guardromon 11.11% · MetalGreymon (Virus) 11.11% · Monzaemon 11.11% · Salamon 11.11% · Veemon 11.11% · Devidramon 5.56% · Knightmon 5.56% · Psychemon 5.56% · Rapidmon 5.56% · Scorpiomon 5.56% · Wizardmon 5.56% | Confirmed · `MAIN:0x020A1662` |
| Autumn | 07:00–07:59, 16:00–21:59 | Tapirmon 10.00% · Veemon 10.00% · Coronamon 6.67% · Guardromon 6.67% · Icemon 6.67% · MetalGreymon (Virus) 6.67% · Parrotmon 6.67% · Piximon 6.67% · Salamon 6.67% · Scorpiomon 6.67% · SnowAgumon 6.67% · Sunmon 6.67% · Knightmon 3.33% · Lillymon 3.33% · Psychemon 3.33% · Rapidmon 3.33% | Confirmed · `MAIN:0x020A19D2` |
| Autumn | 08:00–15:59 | Veemon 9.68% · BlackAgumon 6.45% · Guardromon 6.45% · Icemon 6.45% · Lunamon 6.45% · MetalGreymon (Virus) 6.45% · Moonmon 6.45% · Parrotmon 6.45% · Phantomon 6.45% · Salamon 6.45% · Scorpiomon 6.45% · Yuramon 6.45% · Devidramon 3.23% · Knightmon 3.23% · Petitmon 3.23% · Psychemon 3.23% · Rapidmon 3.23% · Wizardmon 3.23% | Confirmed · `MAIN:0x020A1A64` |
| Winter | 07:00–07:59, 16:00–21:59 | Guardromon 10.53% · Icemon 10.53% · Parrotmon 10.53% · Salamon 10.53% · Scorpiomon 10.53% · SnowAgumon 10.53% · Tapirmon 10.53% · YukimiBotamon 10.53% · Knightmon 5.26% · Psychemon 5.26% · Rapidmon 5.26% | Confirmed · `MAIN:0x020A14CA` |
| Winter | 08:00–15:59 | BlackAgumon 8.70% · Guardromon 8.70% · Icemon 8.70% · Lunamon 8.70% · Moonmon 8.70% · Parrotmon 8.70% · Salamon 8.70% · Scorpiomon 8.70% · Yuramon 8.70% · Devidramon 4.35% · Knightmon 4.35% · Psychemon 4.35% · Rapidmon 4.35% · Wizardmon 4.35% | Confirmed · `MAIN:0x020A192C` |

## Where to find each Digimon

Pick a listed area and season, then check the area table for the clock window. Day and Night here mean the game's two area lists. When both list the same seasons, visit at any hunt hour. The index includes all 216 hatched Digimon. Digimon without an ordinary pool entry are covered by the [evolution chart](evolution-chart.md).

| Digimon | Stage | Ordinary hunt locations | Evidence |
| --- | --- | --- | --- |
| Agumon | Rookie | [Drive Savanna](#drive-savanna) — Spring, Autumn<br>[Magma Mountain](#magma-mountain) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Airdramon | Champion | [Jagged Rocks](#jagged-rocks) — all seasons<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter<br>[Clear Oasis](#clear-oasis) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Akatorimon | Champion | [S. Bridge Valley](#s-bridge-valley) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Andromon | Ultimate | [Mecha Plant](#mecha-plant) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Angemon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C412C` |
| Angewomon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C61A8` |
| Ankylomon | Champion | [Drive Savanna](#drive-savanna) — all seasons<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Apollomon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8AE8` |
| Armadillomon | Rookie | [Dina Plains](#dina-plains) — Autumn, Winter<br>[Drive Savanna](#drive-savanna) — all seasons<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Aruraumon | Rookie | [Boot Jungle](#boot-jungle) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Bakemon | Champion | [Chrome Mines](#chrome-mines) — Summer (night)<br>[Mecha Plant](#mecha-plant) — Summer (night)<br>[Sewer Road](#sewer-road) — Summer (night) | Confirmed · `MAIN:0x020CCB04` |
| BanchoLeomon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8014` |
| Bebydomon | In-Training II | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C2974` |
| Big Mamemon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C6A6C` |
| Birdramon | Champion | [S. Bridge Valley](#s-bridge-valley) — Spring, Summer, Autumn<br>[Jagged Rocks](#jagged-rocks) — Summer, Autumn<br>[Magma Mountain](#magma-mountain) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Biyomon | Rookie | [Modular Forest](#modular-forest) — Summer, Autumn<br>[Boot Jungle](#boot-jungle) — Autumn, Winter<br>[S. Bridge Valley](#s-bridge-valley) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| BlackAgumon | Rookie | [Chrome Mines](#chrome-mines) — Autumn (night)<br>[Linka Ruins](#linka-ruins) — all seasons (night) | Confirmed · `MAIN:0x020CCB04` |
| BlackRapidmon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C78DC` |
| BlackWarGreymon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C82A8` |
| BlueMeramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7960` |
| Botamon | In-Training I | [Drive Savanna](#drive-savanna) — all seasons<br>[Magma Mountain](#magma-mountain) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Brakedramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8A64` |
| Bukamon | In-Training II | [Slippery Swamp](#slippery-swamp) — Autumn, Winter<br>[Wave Coast](#wave-coast) — all seasons<br>[Snow Land](#snow-land) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Candlemon | Rookie | [Mecha Plant](#mecha-plant) — Autumn, Winter (day)<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer (day) | Confirmed · `MAIN:0x020CCB04` |
| Centarumon | Champion | [S. Bridge Valley](#s-bridge-valley) — all seasons<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Cherrymon | Ultimate | [Modular Forest](#modular-forest) — Spring, Summer, Autumn<br>[Boot Jungle](#boot-jungle) — Autumn, Winter<br>[Clear Oasis](#clear-oasis) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| Choromon | In-Training I | [Drive Savanna](#drive-savanna) — all seasons<br>[Mecha Plant](#mecha-plant) — all seasons<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Clockmon | Champion | [Mecha Plant](#mecha-plant) — Summer, Autumn, Winter<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Coredramon (Vaccine) | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C58E4` |
| Coredramon (Virus) | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5968` |
| Coronamon | Rookie | [Magma Mountain](#magma-mountain) — Spring, Summer, Autumn (day)<br>[Sizzling Desert](#sizzling-desert) — Summer, Autumn (day)<br>[Linka Ruins](#linka-ruins) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Crescemon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C77D4` |
| Crowmon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7228` |
| Cyberdramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C63B8` |
| Darcmon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C4D08` |
| DarkTyrannomon | Champion | [Chrome Mines](#chrome-mines) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| DemiDevimon | Rookie | [Modular Forest](#modular-forest) — Winter (night)<br>[S. Bridge Valley](#s-bridge-valley) — Winter (night)<br>[Chrome Mines](#chrome-mines) — Spring, Summer (night)<br>[Sewer Road](#sewer-road) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| DemiMeramon | In-Training II | [Magma Mountain](#magma-mountain) — all seasons (day)<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Deramon | Ultimate | [Boot Jungle](#boot-jungle) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Devidramon | Champion | [Chrome Mines](#chrome-mines) — Winter (night)<br>[Clear Oasis](#clear-oasis) — Autumn, Winter (night)<br>[Linka Ruins](#linka-ruins) — all seasons (night) | Confirmed · `MAIN:0x020CCB04` |
| Devimon | Champion | [Sizzling Desert](#sizzling-desert) — Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| Dianamon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8B6C` |
| Divermon | Ultimate | [Wave Coast](#wave-coast) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Dracomon | Rookie | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C39F4` |
| Dragomon | Ultimate | [Wave Coast](#wave-coast) — Summer, Autumn<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Eaglemon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7CFC` |
| Elecmon | Rookie | [Dina Plains](#dina-plains) — Spring, Summer<br>[S. Bridge Valley](#s-bridge-valley) — Spring, Summer<br>[Chrome Mines](#chrome-mines) — all seasons<br>[Mecha Plant](#mecha-plant) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Etemon | Ultimate | [S. Bridge Valley](#s-bridge-valley) — Spring, Summer<br>[Jagged Rocks](#jagged-rocks) — Summer<br>[Clear Oasis](#clear-oasis) — Autumn | Confirmed · `MAIN:0x020CCB04` |
| Falcomon | Rookie | [Jagged Rocks](#jagged-rocks) — Spring, Summer, Autumn<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Firamon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C59EC` |
| Flaremon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7750` |
| Floramon | Rookie | [Boot Jungle](#boot-jungle) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Frigimon | Champion | [Snow Land](#snow-land) — Spring, Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Gabumon | Rookie | [Snow Land](#snow-land) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Gallantmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8C74` |
| GaoGamon | Champion | [Drive Savanna](#drive-savanna) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Gaomon | Rookie | [Dina Plains](#dina-plains) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Garbagemon | Ultimate | [Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Gargomon | Champion | [Drive Savanna](#drive-savanna) — all seasons<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Garudamon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C62B0` |
| Garurumon (Vaccine) | Champion | [Snow Land](#snow-land) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Garurumon (Virus) | Champion | [Snow Land](#snow-land) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Gatomon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C4E94` |
| Gazimon | Rookie | [Modular Forest](#modular-forest) — Spring, Summer<br>[Chrome Mines](#chrome-mines) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Gekomon | Champion | [Slippery Swamp](#slippery-swamp) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| GeoGreymon | Champion | [Magma Mountain](#magma-mountain) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Geremon | Champion | [Slippery Swamp](#slippery-swamp) — Spring, Summer<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Gesomon | Champion | [Wave Coast](#wave-coast) — all seasons<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| GigaSeadramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7B70` |
| Gizamon | Rookie | [Slippery Swamp](#slippery-swamp) — all seasons<br>[Sewer Road](#sewer-road) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| Goburimon | Rookie | [Boot Jungle](#boot-jungle) — Winter<br>[S. Bridge Valley](#s-bridge-valley) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Gomamon | Rookie | [Wave Coast](#wave-coast) — Autumn, Winter<br>[Snow Land](#snow-land) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Gotsumon | Rookie | [Chrome Mines](#chrome-mines) — all seasons<br>[Jagged Rocks](#jagged-rocks) — all seasons<br>[Magma Mountain](#magma-mountain) — all seasons<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| GranKuwagamon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7BF4` |
| Greymon | Champion | [Jagged Rocks](#jagged-rocks) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Groundramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C76CC` |
| Growlmon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5F14` |
| Gryphonmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7C78` |
| Guardromon | Champion | [Mecha Plant](#mecha-plant) — Spring, Summer, Autumn<br>[Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Guilmon | Rookie | [Magma Mountain](#magma-mountain) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Gururumon | Champion | [Snow Land](#snow-land) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Hagurumon | Rookie | [Mecha Plant](#mecha-plant) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| HerculesKabuterimon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8434` |
| HiAndromon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7F90` |
| IceDevimon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5AF4` |
| Icemon | Champion | [Mecha Plant](#mecha-plant) — Winter<br>[Snow Land](#snow-land) — all seasons<br>[Linka Ruins](#linka-ruins) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Ikkakumon | Champion | [Snow Land](#snow-land) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Imperialdramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8BF0` |
| Kabuterimon | Champion | [Boot Jungle](#boot-jungle) — all seasons (day) | Confirmed · `MAIN:0x020CCB04` |
| Kamemon | Rookie | [Slippery Swamp](#slippery-swamp) — Summer, Autumn<br>[Wave Coast](#wave-coast) — Spring, Summer<br>[Sewer Road](#sewer-road) — Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Kapurimon | In-Training II | [Chrome Mines](#chrome-mines) — Spring, Summer<br>[Mecha Plant](#mecha-plant) — all seasons<br>[Sewer Road](#sewer-road) — Spring, Summer<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Kiwimon | Champion | [Drive Savanna](#drive-savanna) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Knightmon | Ultimate | [Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Kokatorimon | Champion | [Dina Plains](#dina-plains) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Koromon | In-Training II | [Drive Savanna](#drive-savanna) — all seasons<br>[Magma Mountain](#magma-mountain) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Kunemon | Rookie | [Dina Plains](#dina-plains) — Spring, Summer (day)<br>[Modular Forest](#modular-forest) — Autumn, Winter (day)<br>[Boot Jungle](#boot-jungle) — Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Kuwagamon | Champion | [Boot Jungle](#boot-jungle) — all seasons (day) | Confirmed · `MAIN:0x020CCB04` |
| Kyubimon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C45D0` |
| LadyDevimon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7438` |
| Lekismon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5A70` |
| Leomon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C57DC` |
| Lillymon | Ultimate | [Boot Jungle](#boot-jungle) — Spring (day)<br>[Clear Oasis](#clear-oasis) — Spring, Summer (day)<br>[Linka Ruins](#linka-ruins) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Lunamon | Rookie | [Linka Ruins](#linka-ruins) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| Lynxmon | Champion | [Drive Savanna](#drive-savanna) — Summer, Autumn<br>[Magma Mountain](#magma-mountain) — Spring, Summer<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| MachGaogamon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C6D84` |
| Machinedramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C85C0` |
| MagnaAngemon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C6D00` |
| Mamemon | Ultimate | [Mecha Plant](#mecha-plant) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Mammothmon | Ultimate | [Snow Land](#snow-land) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Megadramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C6F94` |
| MegaGargomon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7F0C` |
| MegaKabuterimon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5F98` |
| MegaSeadramon | Ultimate | [Wave Coast](#wave-coast) — Spring, Summer (night)<br>[Clear Oasis](#clear-oasis) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| Meramon | Champion | [Magma Mountain](#magma-mountain) — all seasons (day)<br>[Clear Oasis](#clear-oasis) — Spring, Summer (day) | Confirmed · `MAIN:0x020CCB04` |
| MetalEtemon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8644` |
| MetalGarurumon (Data) | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C86C8` |
| MetalGarurumon (Virus) | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C874C` |
| MetalGreymon (Vaccine) | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C709C` |
| MetalGreymon (Virus) | Ultimate | [Magma Mountain](#magma-mountain) — Spring, Summer<br>[Linka Ruins](#linka-ruins) — Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| MetalSeadramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C87D0` |
| MetalTyrannomon | Ultimate | [Chrome Mines](#chrome-mines) — Summer, Autumn, Winter<br>[Mecha Plant](#mecha-plant) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| MirageGaogamon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C853C` |
| Mojyamon | Champion | [Snow Land](#snow-land) — all seasons (night) | Confirmed · `MAIN:0x020CCB04` |
| Mokumon | In-Training I | [S. Bridge Valley](#s-bridge-valley) — all seasons<br>[Chrome Mines](#chrome-mines) — Autumn, Winter<br>[Magma Mountain](#magma-mountain) — all seasons<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Monochromon | Champion | [Drive Savanna](#drive-savanna) — Winter<br>[Chrome Mines](#chrome-mines) — Autumn, Winter<br>[Sizzling Desert](#sizzling-desert) — Summer, Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Monzaemon | Ultimate | [Mecha Plant](#mecha-plant) — Spring, Autumn, Winter<br>[Clear Oasis](#clear-oasis) — Autumn, Winter<br>[Linka Ruins](#linka-ruins) — Summer | Confirmed · `MAIN:0x020CCB04` |
| Moonmon | In-Training II | [Sizzling Desert](#sizzling-desert) — Autumn, Winter (night)<br>[Clear Oasis](#clear-oasis) — Spring, Summer (night)<br>[Linka Ruins](#linka-ruins) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| Motimon | In-Training II | [Modular Forest](#modular-forest) — Spring, Summer<br>[Boot Jungle](#boot-jungle) — all seasons<br>[Slippery Swamp](#slippery-swamp) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Mushroomon | Rookie | [Modular Forest](#modular-forest) — Spring, Summer, Autumn<br>[Boot Jungle](#boot-jungle) — Spring, Summer<br>[Slippery Swamp](#slippery-swamp) — all seasons<br>[Chrome Mines](#chrome-mines) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Numemon | Champion | [Boot Jungle](#boot-jungle) — Spring, Summer<br>[Slippery Swamp](#slippery-swamp) — Autumn, Winter<br>[Chrome Mines](#chrome-mines) — Summer, Autumn<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Nyaromon | In-Training II | [Dina Plains](#dina-plains) — Spring, Summer<br>[Modular Forest](#modular-forest) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Nyokimon | In-Training I | [Dina Plains](#dina-plains) — Spring, Summer, Autumn<br>[Drive Savanna](#drive-savanna) — Spring, Summer, Autumn<br>[Modular Forest](#modular-forest) — Spring, Summer<br>[Clear Oasis](#clear-oasis) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Ogremon | Champion | [Modular Forest](#modular-forest) — all seasons<br>[Chrome Mines](#chrome-mines) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Okuwamon | Ultimate | [Boot Jungle](#boot-jungle) — Summer (day) | Confirmed · `MAIN:0x020CCB04` |
| Otamamon | Rookie | [Slippery Swamp](#slippery-swamp) — all seasons<br>[Sewer Road](#sewer-road) — Autumn | Confirmed · `MAIN:0x020CCB04` |
| Pabumon | In-Training I | [Dina Plains](#dina-plains) — Autumn, Winter<br>[Modular Forest](#modular-forest) — Autumn, Winter<br>[Slippery Swamp](#slippery-swamp) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Pagumon | In-Training II | [Modular Forest](#modular-forest) — Spring, Summer (night) | Confirmed · `MAIN:0x020CCB04` |
| Palmon | Rookie | [Modular Forest](#modular-forest) — Spring, Summer<br>[Boot Jungle](#boot-jungle) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Pandamon | Ultimate | [Modular Forest](#modular-forest) — Spring, Summer<br>[S. Bridge Valley](#s-bridge-valley) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Parrotmon | Ultimate | [Boot Jungle](#boot-jungle) — Spring, Summer<br>[S. Bridge Valley](#s-bridge-valley) — Autumn, Winter<br>[Jagged Rocks](#jagged-rocks) — Spring, Summer<br>[Linka Ruins](#linka-ruins) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Patamon | Rookie | [S. Bridge Valley](#s-bridge-valley) — Spring, Summer, Autumn<br>[Jagged Rocks](#jagged-rocks) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Peckmon | Champion | [S. Bridge Valley](#s-bridge-valley) — Autumn, Winter<br>[Jagged Rocks](#jagged-rocks) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Petitmon | In-Training I | [Linka Ruins](#linka-ruins) — Autumn (night) | Confirmed · `MAIN:0x020CCB04` |
| Phantomon | Ultimate | [Modular Forest](#modular-forest) — Winter (night)<br>[Chrome Mines](#chrome-mines) — Winter (night)<br>[Sewer Road](#sewer-road) — Winter (night)<br>[Sizzling Desert](#sizzling-desert) — Winter (night)<br>[Linka Ruins](#linka-ruins) — Autumn (night) | Confirmed · `MAIN:0x020CCB04` |
| Pharaohmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C81A0` |
| Phoenixmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C84B8` |
| Pichimon | In-Training I | [Slippery Swamp](#slippery-swamp) — all seasons<br>[Wave Coast](#wave-coast) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Piedmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8098` |
| Piximon | Ultimate | [Boot Jungle](#boot-jungle) — Spring (day)<br>[Clear Oasis](#clear-oasis) — all seasons (day)<br>[Linka Ruins](#linka-ruins) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Poyomon | In-Training I | [Dina Plains](#dina-plains) — Autumn, Winter<br>[Slippery Swamp](#slippery-swamp) — all seasons<br>[Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Preciomon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C83B0` |
| PrinceMamemon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C832C` |
| Psychemon | Rookie | [Boot Jungle](#boot-jungle) — all seasons<br>[Snow Land](#snow-land) — Winter<br>[Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Pukumon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8224` |
| Punimon | In-Training I | [Dina Plains](#dina-plains) — Spring, Summer<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Puppetmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C811C` |
| Rapidmon | Ultimate | [Drive Savanna](#drive-savanna) — Spring, Summer, Autumn<br>[Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Raremon | Champion | [Wave Coast](#wave-coast) — all seasons (night)<br>[Mecha Plant](#mecha-plant) — Summer, Autumn (night)<br>[Sewer Road](#sewer-road) — all seasons (night) | Confirmed · `MAIN:0x020CCB04` |
| RedVegiemon | Champion | [Boot Jungle](#boot-jungle) — all seasons<br>[Magma Mountain](#magma-mountain) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Renamon | Rookie | [Boot Jungle](#boot-jungle) — Winter | Confirmed · `MAIN:0x020CCB04` |
| RizeGreymon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C72AC` |
| Rosemon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C8854` |
| Saberdramon | Champion | [Chrome Mines](#chrome-mines) — Spring, Summer (night)<br>[Jagged Rocks](#jagged-rocks) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| SaberLeomon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7D80` |
| Salamon | Rookie | [Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Scorpiomon | Ultimate | [Linka Ruins](#linka-ruins) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Seadramon | Champion | [Wave Coast](#wave-coast) — all seasons (night)<br>[Clear Oasis](#clear-oasis) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| Shellmon | Champion | [Wave Coast](#wave-coast) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| ShineGreymon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7E04` |
| ShogunGekomon | Ultimate | [Slippery Swamp](#slippery-swamp) — Summer, Autumn<br>[Wave Coast](#wave-coast) — Spring<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| SkullGreymon | Ultimate | [Chrome Mines](#chrome-mines) — Spring (night)<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| SkullMammothmon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7E88` |
| SkullMeramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C664C` |
| Slayerdramon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C89E0` |
| SnowAgumon | Rookie | [Snow Land](#snow-land) — Spring, Autumn, Winter (day)<br>[Jagged Rocks](#jagged-rocks) — Winter (day)<br>[Linka Ruins](#linka-ruins) — Autumn, Winter (day) | Confirmed · `MAIN:0x020CCB04` |
| Socerimon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5C80` |
| Starmon | Champion | [Mecha Plant](#mecha-plant) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| Sukamon | Champion | [Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Sunmon | In-Training II | [Magma Mountain](#magma-mountain) — Summer, Autumn (day)<br>[Linka Ruins](#linka-ruins) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| SuperStarmon | Ultimate | [Mecha Plant](#mecha-plant) — Autumn, Winter<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Tanemon | In-Training II | [Modular Forest](#modular-forest) — Spring, Summer<br>[Boot Jungle](#boot-jungle) — Spring, Summer, Autumn<br>[Slippery Swamp](#slippery-swamp) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Tapirmon | Rookie | [Drive Savanna](#drive-savanna) — Autumn, Winter (day)<br>[Sizzling Desert](#sizzling-desert) — Spring, Summer (day)<br>[Linka Ruins](#linka-ruins) — Autumn, Winter (day) | Confirmed · `MAIN:0x020CCB04` |
| Tentomon | Rookie | [Boot Jungle](#boot-jungle) — Spring, Summer, Autumn (day) | Confirmed · `MAIN:0x020CCB04` |
| Terriermon | Rookie | [Drive Savanna](#drive-savanna) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Thundermon | Champion | [Mecha Plant](#mecha-plant) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Togemon | Champion | [Sizzling Desert](#sizzling-desert) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Tokomon | In-Training II | [Dina Plains](#dina-plains) — Autumn, Winter<br>[S. Bridge Valley](#s-bridge-valley) — Autumn, Winter<br>[Jagged Rocks](#jagged-rocks) — Summer, Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Tortomon | Champion | [Clear Oasis](#clear-oasis) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| ToyAgumon | Rookie | [Chrome Mines](#chrome-mines) — Spring, Summer (day)<br>[Mecha Plant](#mecha-plant) — all seasons (day) | Confirmed · `MAIN:0x020CCB04` |
| Triceramon | Ultimate | [Dina Plains](#dina-plains) — Summer, Autumn<br>[Magma Mountain](#magma-mountain) — all seasons<br>[Clear Oasis](#clear-oasis) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| Tsukaimon | Rookie | [S. Bridge Valley](#s-bridge-valley) — Winter (night)<br>[Sewer Road](#sewer-road) — Spring, Summer (night) | Confirmed · `MAIN:0x020CCB04` |
| Tsunomon | In-Training II | [Dina Plains](#dina-plains) — Spring, Summer<br>[Snow Land](#snow-land) — Spring, Summer<br>[Sizzling Desert](#sizzling-desert) — Spring, Winter | Confirmed · `MAIN:0x020CCB04` |
| Tyrannomon | Champion | [Drive Savanna](#drive-savanna) — Spring, Summer, Autumn<br>[Magma Mountain](#magma-mountain) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Unimon | Champion | [Jagged Rocks](#jagged-rocks) — all seasons<br>[Clear Oasis](#clear-oasis) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Vademon | Ultimate | [Sewer Road](#sewer-road) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Valkyrimon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7A68` |
| Veedramon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5E90` |
| Veemon | Rookie | [Drive Savanna](#drive-savanna) — Winter<br>[S. Bridge Valley](#s-bridge-valley) — Spring, Summer<br>[Linka Ruins](#linka-ruins) — Spring, Summer, Autumn | Confirmed · `MAIN:0x020CCB04` |
| Vegiemon | Champion | [Modular Forest](#modular-forest) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| VictoryGreymon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C895C` |
| Vikemon (in-game: PileVolcanomon) | Mega | No ordinary pool entry. [Zudomon evolution](evolution-chart.md#ultimate) · `MAIN:0x020A2E70` | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C79E4` |
| WarGreymon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7AEC` |
| WaruMonzaemon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C74BC` |
| WereGarurumon (Vaccine) | Ultimate | [Snow Land](#snow-land) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| WereGarurumon (Virus) | Ultimate | [Snow Land](#snow-land) — Spring, Summer | Confirmed · `MAIN:0x020CCB04` |
| Whamon | Ultimate | [Wave Coast](#wave-coast) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |
| Wingdramon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C7648` |
| Wizardmon | Champion | [Mecha Plant](#mecha-plant) — Winter (night)<br>[Linka Ruins](#linka-ruins) — all seasons (night) | Confirmed · `MAIN:0x020CCB04` |
| Woodmon | Champion | [Boot Jungle](#boot-jungle) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Yokomon | In-Training II | [Dina Plains](#dina-plains) — Spring, Summer<br>[Boot Jungle](#boot-jungle) — all seasons<br>[S. Bridge Valley](#s-bridge-valley) — all seasons<br>[Jagged Rocks](#jagged-rocks) — all seasons | Confirmed · `MAIN:0x020CCB04` |
| Youkomon | Champion | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C5650` |
| YukimiBotamon | In-Training I | [Snow Land](#snow-land) — Autumn, Winter (day)<br>[Linka Ruins](#linka-ruins) — Winter (day) | Confirmed · `MAIN:0x020CCB04` |
| Yuramon | In-Training I | [Dina Plains](#dina-plains) — Winter (night)<br>[Modular Forest](#modular-forest) — Autumn, Winter (night)<br>[Boot Jungle](#boot-jungle) — Winter (night)<br>[Snow Land](#snow-land) — Spring, Summer (night)<br>[Sizzling Desert](#sizzling-desert) — Winter (night)<br>[Linka Ruins](#linka-ruins) — Autumn, Winter (night) | Confirmed · `MAIN:0x020CCB04` |
| ZeedGarurumon | Mega | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C88D8` |
| Zudomon | Ultimate | No ordinary pool entry | Confirmed · `MAIN:0x020CCB04`, `MAIN:0x020C6544` |
| Zurumon | In-Training I | [Modular Forest](#modular-forest) — Autumn, Winter<br>[Slippery Swamp](#slippery-swamp) — Spring, Summer<br>[Sewer Road](#sewer-road) — all seasons<br>[Sizzling Desert](#sizzling-desert) — Autumn, Winter | Confirmed · `MAIN:0x020CCB04` |

## Source tables

- USA YDIE. 16 ordinary hunt areas × 4 seasons × 2 scene variants = 128 pools. The 1,342 pool entries list 142 distinct Digimon. The tutorial uses separate scene 32.
- **Area and unlock** · Gate rows at `MAIN:0x020C9B5C`. `MAIN:0x02066F08` initializes the starter gates. `OV08:0x02114A58` queues new gates, `OV08:0x021163C0` saves the unlock, and `OV12:0x02116A98` checks it. Title Match visibility and names use `MAIN:0x02088998` and `MAIN:0x020CD608`.
- **Time and season** · `OV18:0x021175D8` freezes the clock. `OV12:0x02114C10` and `OV12:0x0211627C` pick the scene by gate and hour. `MAIN:0x0207B3C0` returns the season, with four eight-day seasons at `MAIN:0x020C9050`.
- **Roster and shares** · `OV00:0x02121D9C` looks up the pool through `MAIN:0x020CCB04`. `OV00:0x0212312C` expands starting weights and applies saved reductions. `MAIN:0x020C1978` supplies stages and species keys. `OV00:0x0212E82C` uses the USA text bank for names.
- ROM SHA-256 `992d80a2cfde56743c6ec93649719f5f65efc77faefe98a0b98ef82f71bacc02`.
