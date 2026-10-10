# Digimon World Championship FAQ answers

These answers cover the USA Nintendo DS release (YDIE). They follow the question list in [strayfang007’s GameFAQs FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974); they do not copy that FAQ’s text beyond the question titles.

These answers come from reading the USA game’s code and data, not from playing through every case in a live game. (Researchers call this *static analysis*.) That is why a few answers still need an in-game check, especially #36, #41, #59, and #60.

**Confirmed** means the game’s code or data supports the answer. **Partial** means it depends on the situation or has an open question. **Hypothesis** means it remains untested, or is a matter of opinion.

Each answer ends with *Evidence*: the places in the program where the rule was found. `MAIN` is the main program. `OV` plus a number (for example `OV18`) is an overlay, a chunk of code the Nintendo DS loads for one mode such as raising, hunting, or battle. Addresses are written `MODULE:0xADDR`. You can skip the evidence lines unless you want to check a finding.

**Continue** means restarting the game and choosing **Continue** on the title screen.

## Quick glossary

- **Stages:** Egg, In-Training I, In-Training II, Rookie, Champion, Ultimate, and Mega (see #32).
- **Growth:** a hidden age counter. A Digimon reverts to an egg when its growth passes the limit for its current stage (see #10).
- **AP:** hidden development points (Vaccine, Virus, Dragon, Beast, and similar) that evolution routes ask for. You can only see changes to them in training messages (see #18 and #20).
- **Tamer Rank:** your trainer rank, from Green up to Master (see #23). It limits which stages you can evolve into and how much roster Memory you have.
- **Roster Memory (G):** the space your raised team may use, measured in G. The cap rises with Tamer Rank (Green 64 G up to 200 G at Champ and Master; full table under “Rank gates” in the [evolution chart](evolution-chart.md#rank-gates)). An evolution can fail if the new Digimon would not fit.
- **Hunt Memory Card:** a different G limit, for the wild Digimon you catch (see #40). It is not the same as roster Memory.
- **Route:** one evolution path, with its own requirements. The game checks a Digimon’s routes in the order the [evolution chart](evolution-chart.md#reading-the-rows) lists them.
- **Forward Digivolution:** evolving to the next stage, as opposed to reverting to an egg.
- **Remembered Digimon:** Digimon this one has already been. The game can pick them again when it evolves from age or hatches (see #11 and #12).
- **Memorivolution** (fan term, not used in the game): a Digivolution the Digimon remembers from a past life. Instead of a regular route, it evolves into a remembered Digimon (see #11 and #12).
- **Ring:** a late-game training cage that needs Master rank. It can add a battle to a Digimon’s record without a win (see #33 and #34).
- **TP:** the resource that pays for special moves in battle.
- **Species #187** is written as **Vikemon (in-game: PileVolcanomon)**.

## Game basics

### 1. What is Digimon World Championship?

**Confirmed** · It's a Digimon raising game in the spirit of the original virtual pets. You catch wild Digimon, look after them, train them, and watch them Digivolve as they grow. Then you send your team into battles and tournaments, where they fight on their own. Eventually your Digimon grow old and turn back into eggs, and the cycle starts again.

*Evidence* · `OV10:0x02118D48`, `OV19:0x0211D494`

### 2. How does it compare with Dawn, Dusk, or Digimon World DS?

**Partial** · Opinion-based. The code we traced has no story campaign, so it feels more like a virtual-pet game with tournaments than an adventure. In ordinary battles you only give orders and your team fights on its own (see #44). The code cannot tell us which game you will enjoy more.

*Evidence* · (Opinion answer; these show how the game works, not which you will prefer.) `OV10:0x02118D48`, `OV19:0x0211D494`

### 3. What does a typical day look like?

**Confirmed** · The day runs from 07:00 to 22:00. A typical day is raising and training from 07:00, entering a Title Match or the Championship while entry is open, and starting an ordinary hunt later if you want. Title Match and Championship entry is open through 15:09 and closes at 15:10. You can still start an ordinary hunt after that. The day ends at 22:00.

*Evidence* · `MAIN:0x0207B13C`, `OV10:0x0211A244`, `OV10:0x02119D80`, `OV18:0x02117100`

## Digivolving

### 4. What triggers Digivolution?

**Confirmed** · The game checks whether your Digimon can Digivolve at a few moments: when it finishes a session in a training cage, and when you come back to the raising screen (for example after a hunt or a battle). Battles count toward routes that need a number of battles or wins. Getting old enough also triggers its own check, even if you do nothing.

*Evidence* · `OV18:0x02121AC4`, `OV18:0x0211F5CC`, `OV18:0x0211F560`, `OV19:0x02116048` · [Lifespan and growth](lifespan-and-growth.md#when-digivolution-is-checked)

### 5. Why won’t my Digimon evolve?

**Confirmed** · Check three things: the route’s requirements on the [evolution chart](evolution-chart.md#reading-the-rows), your Tamer Rank (see #23), and your free roster Memory. Roster Memory is the G cap for your current rank. Your other roster Digimon’s G plus the new Digimon’s G must fit under it, so raise your rank or release a Digimon if you are over. It is not the Hunt Memory Card in #40. When several routes qualify, the game checks them in the chart’s order and takes the first one that qualifies. If that route then fails the rank or Memory check, the game does not try the next route. If you already meet a route and nothing is happening, see #6.

*Evidence* · `OV18:0x0211A2B4`, `OV18:0x0211ACE0`, `OV18:0x0211A994`, `OV18:0x0211AA34` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 6. I already meet the requirements. Why am I still waiting?

**Confirmed** · The game only checks once each time the raising screen loads, so if your Digimon met the requirements after that check, just waiting won't do anything. Put it in a training cage and let it finish a session, or leave the raising screen (go on a hunt, for example) and come back.

*Evidence* · `OV18:0x021192BC`, `OV18:0x0211F5CC`, `OV18:0x02121AC4` · [Lifespan and growth](lifespan-and-growth.md#when-digivolution-is-checked)

### 7. What’s the point of reverting to an egg?

**Confirmed** · Your Digimon keeps its nature and its remembered Digimon (Digimon it has already been), which a later Memorivolution can bring back (see #11 and #12). The reversion also raises its reversion count, which some new routes require (for example, #13 needs one).

*Evidence* · `MAIN:0x020631E4`, `MAIN:0x02063308`, `OV18:0x0211E0D8`, `OV18:0x0211A880`

### 8. Can I prevent my Digimon from reverting to an egg?

**Confirmed** · Yes, for a while. Every stage from In-Training up to Ultimate (see #32) can get one lifespan extension per stage; eggs and Megas can't. Your Digimon has a hidden care score from 0 to 100, and it needs at least 50 when it gets old for the extension to kick in. Feeding it until it's full, petting it, treating it, training it, resting it in the Hot Springs, and keeping it in a cage with a friendly Digimon all raise the score, while injuries and new illnesses lower it. If your Digimon qualifies to Digivolve but your Tamer Rank (see #23) is too low, it can get the extension then instead. Megas can't be extended, so every Mega eventually turns back into an egg.

*Evidence* · `OV18:0x0211ADD4`, `OV18:0x0211A9B8`, `OV18:0x0211A2A4` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions)

### 9. How do I lengthen my Digimon’s lifespan by evolving it?

**Confirmed** · Evolve it forward before it reverts. Forward Digivolution resets that Digimon’s hidden age counter (growth, see #10) to zero, clears the old lifespan extension, and gives the new stage its own lifespan. If you only wait, an age-based evolution can happen first, and it may not be the route you planned (see #11 and #12).

*Evidence* · `MAIN:0x02063388`, `MAIN:0x020635F4`, `OV18:0x0211EB5C`, `OV18:0x0211F560` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions)

### 10. How long until a Mega reverts?

**Confirmed** · Every Digimon has a hidden age counter called growth. While you raise it, growth goes up by 1 for every 2 in-game minutes (about 450 over a full day from 07:00 to 22:00), and the game adds a bonus of 540 overnight when the next day starts at 07:00. Time spent hunting or battling counts too, at 1 per minute. A Mega reverts to an egg at the first age check after its growth passes 30,240. If a Mega stays in its cage and you play full days, that's about 990 growth a day, so it reverts on the morning of day 31.

*Evidence* · `MAIN:0x020C1978`, `OV18:0x0211F4E8`, `OV18:0x0211C72C`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#how-growth-rises)

### 11. Why did my Digimon evolve into an unexpected Digimon?

**Confirmed** · The game uses the first route, in the chart’s order, whose requirements are already met. An earlier route can win even if you also qualify for the one you wanted. If that first route then fails the rank or Memory check, the game does not fall through to the next one. If the evolution came from age, a Memorivolution can happen instead, into a remembered Digimon (a Digimon this one has already been); see #12. To aim for a Digimon, meet that route’s requirements and avoid meeting an earlier route on the chart. If you already qualify and nothing happens, see #6.

*Evidence* · `OV18:0x0211A288`, `OV18:0x0211AB4C` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 12. What can my Digimon become just by passing time?

**Confirmed** · When a Digimon grows old enough, the age check can use the regular route or a Memorivolution into one of two remembered Digimon (Digimon it has already been) for the next stage. If no route qualifies, the Memorivolution can still pick the newest remembered Digimon.

*Evidence* · `OV18:0x0211AA94`, `OV18:0x0211AB4C`, `OV18:0x0211AD7C` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 13. How do I get Slayerdramon or Brakedramon?

**Confirmed** · Wingdramon needs 60 Vaccine AP (hidden development points; see #18) for Slayerdramon. Groundramon needs 60 Virus AP for Brakedramon. Both also need 18 counted battles (see #14), one egg reversion, Gold rank or higher, and enough free roster Memory for the new Digimon (32 G). That is your team’s G cap at your rank, not the Hunt Memory Card in #40. Release a roster Digimon or raise your rank if you are over the cap.

*Evidence* · `MAIN:0x020A335C`, `MAIN:0x020A3398`, `OV18:0x0211A994`, `MAIN:0x020E324C` · [Evolution chart](evolution-chart.md#ultimate)

### 14. What counts as a battle for Digivolution?

**Confirmed** · A finished battle counts for each of your roster Digimon that fought, even on a loss. The exception is Password Battle (the exact name in the game’s Battle menu), where the game builds a temporary team from a password and does not update roster records. Ring training (the late-game cage in #33) can add a battle without a win.

*Evidence* · `OV19:0x02115F50`, `OV19:0x02116048`, `OV18:0x0211C3CC`, `OV10:0x02118E18`

### 15. How long does the passing-time requirement take?

**Confirmed** · Each stage has a growth limit you must pass. Before any lifespan extension, those limits are 1,440 for In-Training I, 5,760 for In-Training II, 11,520 for Rookie, 17,280 for Champion, and 24,480 for Ultimate (the Mega limit is in #10). Ordinary raising gives one growth point per two in-game minutes. Hunts, battles, minutes skipped by ending a day early (see #59), and the overnight bonus change how many calendar days the wait takes.

*Evidence* · `MAIN:0x020C1978`, `OV18:0x02125CE8`, `OV18:0x0211F4E8`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#how-growth-rises)

### 16. Does exactly 50% win rate count?

**Confirmed** · At least 50% qualifies. Five wins in ten passes the ratio check. The route can also have a separate minimum battle count.

*Evidence* · `OV18:0x0211A864`, `OV18:0x0211A7D4`

### 17. How do I get penalties?

**Confirmed** · An ordinary injury adds one penalty, and becoming ill during live raising adds two. Forward Digivolution clears them, so earn penalties on the Digimon whose route needs them (for example, Bebydomon’s route to Otamamon needs 3; see #41). In winter, 18 cages can add one extra point to accumulated injury risk when their injury-risk effect applies: Empty Lot, Playground, Stadium, Dojo, Gym, Volcano, Jungle, Shrine, Graveyard, Desert, Ice, Power Plant, Temple, Ring, Mini Playground, Mini Gym, Mini Volcano, and Cave. That extra point can push a Digimon past the threshold where the game starts rolling for injury.

*Evidence* · `OV18:0x02121BB4`, `OV18:0x0211CCEC`, `OV18:0x0211EB44`, `MAIN:0x020A0C68`, `MAIN:0x020C9888`, `OV18:0x0211C0EC` · [Lifespan and growth](lifespan-and-growth.md)

### 18. Where do I find AP, and does it reset?

**Confirmed** · Track the hidden AP gains and losses in your training messages (see #20). All eleven hidden development AP totals reset to zero on each new stage. Elemental resistances work differently: the new stage’s Digimon starts with its own resistance values and inherits roughly a quarter of the previous Digimon’s progress above its minimum for each element. Prior egg reversions can add a separate bonus. See #19 and #21 for how resistance and AP differ.

*Evidence* · `OV18:0x02127EB8`, `MAIN:0x020927C4`, `MAIN:0x020634E4`, `MAIN:0x02062584`

### 19. What do the colors on a Digimon’s stats mean?

**Confirmed** · Left to right, they show Heat, Cold, Thunder, Light, and Darkness resistance. Each color shows its share of the total.

*Evidence* · `MAIN:0x02088098`, `MAIN:0x02088268`

### 20. Where can I see Dragon, Beast, Virus, and the other hidden stats?

**Confirmed** · The running totals are hidden. Keep track of the changes by name and amount in the training messages.

*Evidence* · `OV18:0x0211B8D4`, `OV18:0x02127EB8`

### 21. What’s the difference between resistance and AP?

**Confirmed** · Elemental resistances protect against attacks of that element. Hidden development AP, such as Beast or Vaccine, helps meet evolution requirements.

*Evidence* · `OV19:0x0211C570`, `OV18:0x0211A288`

### 22. How do I force a Digimon to revert?

**Confirmed** · If a Digimon dies from neglect, the usual reversion gives you an egg if it has at least ten counted battles (see #14), or if it is an Ultimate or Mega. An earlier Digimon with fewer than ten battles can be lost instead of returning as an egg, so do not try this on a young Digimon that has not fought enough. The same egg path can also run when a Digimon gets old and cannot evolve or be extended.

*Evidence* · `OV18:0x021237F8`, `OV18:0x0211E034`, `MAIN:0x020617B4` · [Evolution chart](evolution-chart.md#eggs)

## Training and care

### 23. What are the Tamer Ranks?

**Confirmed** · The ranks are Green, Blue, Red, White, Bronze, Silver, Gold, Platinum, Champ, and Master. Promotions up to Platinum come from winning different Title Matches: at least 17 different wins reach Gold and 20 reach Platinum, and repeat wins do not count again. The exact counts for the earlier ranks are not listed here yet. Win the Championship finals for Champ. At Champ, complete all 61 Title Matches for Master.

*Evidence* · `MAIN:0x020E3230`, `OV08:0x02114DE0`, `OV08:0x02114EB4`

### 24. Does my Digimon keep training in the same Gym?

**Confirmed** · It trains once when it settles in. Let it settle in a different kind of cage before moving it back. Injury, illness, or very low HP can block the session.

*Evidence* · `OV18:0x02120564`, `OV18:0x02120F1C`, `OV18:0x02120E80`

### 25. What do the battle stats do?

**Confirmed** · HP keeps you in the fight, and TP pays for moves. Attack raises damage. Defense protects against neutral hits, and resistances protect against elements. Speed shortens the wait between attacks. Wisdom makes your Digimon choose a new action sooner.

*Evidence* · `MAIN:0x020636A8`, `OV19:0x0211C570`, `OV19:0x021240F0`, `OV19:0x0211D40C` · [Battle system](battle-system.md)

### 26. Which resistance is each color?

**Confirmed** · From left to right, red is Heat, blue-violet is Cold, yellow is Thunder, sky blue is Light, and pink is Darkness.

*Evidence* · `MAIN:0x02088098`, `MAIN:0x02088268`

### 27. Where are the hidden family and attribute stats?

**Confirmed** · Watch the training messages. They show how much a hidden stat changed. Keep your own running total for the current stage.

*Evidence* · `OV18:0x0211B8D4`, `OV18:0x02127EB8`

### 28. How do I tell resistance and development apart?

**Confirmed** · The colored strip shows elemental resistances. Use the training messages to track development AP for routes that ask for Dragon, Beast, Vaccine, or similar values.

*Evidence* · `MAIN:0x02088078`, `OV18:0x02127EB8`, `OV18:0x0211A288`

### 29. What do the eight natures change?

**Confirmed** · Docile targets the most active foe and Cool the least. Selfish and Lazy start with a random foe slot. Hasty and Coward look for the lowest current HP. Zealous targets the highest Attack and Daring the highest Defense. If you do not set an order, Docile, Zealous, and Coward default to Normal Attack; Selfish, Hasty, and Daring default to Special Attack; Lazy and Cool default to Support (see #48). Nature also affects support moves (see #50) and some cage behavior.

*Evidence* · `OV19:0x02137A2C`, `OV19:0x02137A4C`, `MAIN:0x02062060`, `OV18:0x0211D828`

### 30. What do the signs above my Digimon mean?

**Confirmed** · Music notes mean singing, Zzz means sleep, a bandage means injury, and a needle means illness. Scribbles mean stress, and meat means hunger. Stars and a circle can mean collapse from low HP or neglect.

*Evidence* · `OV18:0x02118A5C`, `OV18:0x02118A7C`, `OV18:0x02118AA4`, `OV18:0x02118AC8`, `OV18:0x0211F674`

### 31. What does Protein do?

**Confirmed** · It boosts Attack for part of the next ordinary battle. The more it eats, the longer the boost can last. Feeding also builds a hidden injury-risk meter: every 16 portions eaten (one food item is 16 portions) adds one point, and a higher meter raises the chance of an injury after training or a battle.

*Evidence* · `MAIN:0x0205EEAC`, `OV19:0x0211BE98`, `OV18:0x02120180`

### 32. What are the Digimon stages?

**Confirmed** · Egg, In-Training I, In-Training II, Rookie, Champion, Ultimate, and Mega. In-Training II is the first stage eligible for ordinary battles.

*Evidence* · `MAIN:0x020C1978`, `OV10:0x02117A00`

### 33. What extra effects do cages have?

**Confirmed** · A training cage picks one possible result per session. The Gym can raise Attack and lower Defense together. Care cages (Mini Infirmary, Infirmary, Hot Springs, Zoo, and Ranch) work differently: they give timed help while your Digimon stays there, mostly restoring HP and lowering a stress-like meter (the Zoo raises that meter instead). Ring training (see #34) can add a battle to the record without a win.

*Evidence* · `MAIN:0x020C9888`, `MAIN:0x0204F410`, `OV18:0x0211B77C`, `OV18:0x0211EA08`, `OV18:0x0211C3CC`

### 34. Where do I get more cages?

**Confirmed** · Check the shop after rank promotions and after winning certain Title Matches. Each of these 16 Title Match wins makes its cage available for purchase. Mini Gym is stocked from the start. Ring requires Master rank (see #23).

| Date | Title Match | Cage |
| --- | --- | --- |
| Spring 7 | Challenge Gears | Forest |
| Spring 7 | Saint Soldiers | Flower Garden |
| Summer 2 | Summer of Mirages | Desert |
| Summer 3 | Aqua Centurion | Mini Beach |
| Summer 4 | Volcano Striker | Volcano |
| Summer 8 | Aqua Crusher | Beach |
| Autumn 2 | Autumn Survivor | Gym |
| Autumn 3 | Metal Armageddon | Power Plant |
| Autumn 4 | Access Trooper | Stadium |
| Autumn 5 | Rainbow Flyer | Mini Flower Garden |
| Autumn 6 | Sky Walkers | Mountain |
| Autumn 7 | Captain Region | Dojo |
| Autumn 8 | Vector Partition | Temple |
| Winter 3 | Blizzard Dominion | Ice |
| Winter 3 | Core Breaker | Cave |
| Winter 7 | Nightmare Head | Graveyard |

*Evidence* · `MAIN:0x020E1670`, `MAIN:0x020CD608`, `OV08:0x02114968`, `OV08:0x02116398`

### 35. How many times can I upgrade a cage?

**Confirmed** · Twice. A cage starts at level 1. Gold unlocks level 2, and Champ unlocks level 3.

*Evidence* · `MAIN:0x02066C7C`, `MAIN:0x020E3244`, `MAIN:0x02066CC4`

### 36. Can I cap all of a Digimon’s stats?

**Partial** · Ordinary training trades one stat against another. “All eleven caps” means the six stats (HP, TP, Attack, Defense, Wisdom, and Speed) plus the five elemental resistances. The calculated Wingdramon-to-Slayerdramon route at 99 egg reversions reaches all eleven. It still needs a full gameplay check.

*Evidence* · `OV18:0x0211B77C`, `MAIN:0x02062A08`, `MAIN:0x02063048`

### 37. How do seasons affect training?

**Confirmed** · Summer improves ordinary training gains and softens losses. Winter’s ordinary stat changes match spring and autumn, but winter adds one point of injury risk when the injury-risk effect of one of the 18 cages in #17 applies.

*Evidence* · `MAIN:0x020A0DB8`, `MAIN:0x020A0C68`, `OV18:0x0211B77C`, `OV18:0x0211C0EC`

## Hunting

### 38. How do I catch a wild Digimon?

**Confirmed** · Equip a suitable rope, draw a loop around the Digimon, and pull until its hunt meter is empty. Tap it with the hand when it’s ready. Use an Ultima Rope for Ultimates. Pulling too long can break the rope.

*Evidence* · `OV00:0x0211BDC8`, `MAIN:0x020C9ED2`, `OV00:0x021144A4`, `OV00:0x02119310`, `OV00:0x0211DB00`

### 39. Why can’t I use my newly bought hunting tool?

**Confirmed** · On the Hunt globe, open Settings and equip the tool in its slot. Put a new rope in the first slot to use it on the next hunt.

*Evidence* · `OV12:0x0211B1C4`, `OV12:0x0211B1D4`, `OV00:0x02121B34`

### 40. Why can’t I catch any more Digimon?

**Confirmed** · Your Hunt Memory Card may be full. The largest card you own holds 32, 64, or 96 G of caught Digimon (G is the space each one takes). Buy a bigger card or free space by releasing a held Digimon. This is separate from the roster Memory in #5.

*Evidence* · `MAIN:0x02066CCC`, `OV00:0x02119310`

### 41. Where do I find Petitmon, and how do I start the Dragon line?

**Partial** · Win the Championship finals to reach Champ and unlock Linka Ruins. Hunt there in autumn from 08:00 to 15:59 (Linka Ruins’ “night” window; see #42) for a rare Petitmon. Another option, still being checked: a wild-caught Otamamon may carry a remembered Petitmon, so reverting it to an egg may hatch a Petitmon. The full catch-to-hatch steps have not been traced end to end. Petitmon evolves to Bebydomon, then Dracomon, then Coredramon, but keep Bebydomon under 3 penalties. With 3 or more, its first route is Otamamon, and the game takes that route instead of the Dracomon one (see #5 and #17).

*Evidence* · `MAIN:0x020C9D78`, `OV12:0x0211627C`, `MAIN:0x020A1CA4`, `MAIN:0x020A1BEC`, `OV18:0x0211E908` · [Linka Ruins](encounter-guide.md#linka-ruins)

### 42. Why is it daytime in one area when it’s night elsewhere?

**Confirmed** · Each area has its own day and night hours, and the game picks the map using the location and the hour when you confirm entry. Mid-day can be “night” in some areas. Check the [encounter guide](encounter-guide.md) for an area’s windows before you hunt.

*Evidence* · `OV12:0x02114C10`, `OV12:0x021162FC`, `MAIN:0x020C9B5C` · [Encounter guide](encounter-guide.md)

### 43. Where does a particular wild Digimon appear?

**Confirmed** · Search the encounter table by name. Pick a listed area, season, and day or night window. Those conditions make it possible for the Digimon to appear.

*Evidence* · `MAIN:0x020CCB04`, `OV00:0x0212312C`, `OV00:0x02121FC4` · [Encounter table](data/ordinary-hunt-encounters.csv)

## Battling

### 44. Why can’t I control my Digimon in battle?

**Confirmed** · You give orders before the fight and the AI picks the moves. Manual control is a separate unlock. See #45.

*Evidence* · `OV19:0x0211D494`, `OV19:0x0211816C`

### 45. How do I unlock manual control of one Digimon?

**Confirmed** · Reach Gold rank or higher and register all 216 Digipedia species. Save in-game, restart the game, and choose Continue on the title screen. In an eligible battle, press START to toggle control of your first occupied slot.

*Evidence* · `MAIN:0x0208F1F4`, `MAIN:0x0206A56C`, `OV19:0x02117888`, `OV19:0x0211816C`

### 46. What are the manual battle buttons?

**Confirmed** · Move with the D-pad and toggle control with START. B, Y, X, and A use attack slots 1–4, with these fallbacks if a slot is empty: Y falls back from slot 2 to 1; X tries slots 3, 2, then 1; A falls back from slot 4 to 1; B only tries slot 1. If none of those slots has an attack, the button queues nothing. If a slot has an attack but you are short on TP, the game will not switch to a cheaper move. R uses your first SP move and L your second.

*Evidence* · `OV19:0x0211816C`, `OV19:0x02118990`, `OV19:0x02118A64`–`OV19:0x02118DB0`, `OV19:0x02123D80`

### 47. Do I need every evolution route to get 100% Digipedia?

**Confirmed** · Register all 216 non-egg species. Route discovery is separate. Both 214 and 215 species still show 99%.

*Evidence* · `MAIN:0x020F0C2C`, `OV04:0x02113790`

### 48. What do the battle orders do?

**Confirmed** · Normal Attack favors basic attacks, Special Attack favors specials, and Support favors SP moves. Which move is actually used also depends on the fighter’s usable moves, remaining TP, timing, and chance.

*Evidence* · `OV19:0x0211D494`, `OV19:0x02137AC8`, `OV19:0x02137B34` · [Battle system](battle-system.md#ai-moves-and-offensive-targets)

### 49. Where can I see my support moves?

**Confirmed** · Open your Digimon’s stats and look for the two SP lines in the upper-right column. An empty slot says None.

*Evidence* · `MAIN:0x02087D48`, `MAIN:0x02087D6C`

### 50. How are support moves chosen?

**Confirmed** · Both SP slots come from the Digimon it is now and its nature. Evolving picks both again. For USA Megas, the first SP is fixed by species and the second depends on nature.

*Evidence* · `MAIN:0x02062060`, `MAIN:0x02063538`, `OV18:0x0211EB08`

### 51. Why do Gallantmon and Imperialdramon sometimes stop attacking?

**Confirmed** · Gallantmon’s Slash and Imperialdramon’s Punch are built-in free strikes that the game treats as specials. Each spends 0 TP, and they have no basic attacks equipped. Under a Normal Attack or Special Attack order, they can sit out the early part of a fight without attacking, because the AI still needs at least 1 current TP and a positive allowance from its battle order to pick either move. Selfish natures follow the same Special Attack rules. A Support order can pick a free strike earlier if they have at least 1 current TP. Under manual control, B can launch these moves even at 0 TP.

*Evidence* · `MAIN:0x020E0374`, `MAIN:0x020E04AC`, `OV19:0x02137A50`, `OV19:0x02137B34`, `OV19:0x0211D568`, `OV19:0x02123D80`

### 52. Which Digimon count as Vegetation?

**Confirmed** · Seas of Emeralds is a Title Match that only accepts Vegetation Digimon: Palmon, Floramon, Mushroomon, Aruraumon, Woodmon, Togemon, Vegiemon, RedVegiemon, and Cherrymon.

*Evidence* · `MAIN:0x020CD3B0`, `MAIN:0x020919AC`

### 53. Where and when can I enter the Championship or preliminaries?

**Confirmed** · Choose Battle → Championship on Autumn 5. Entry is open from 07:00 through 15:09 and closes at 15:10. At Bronze or above, clear a preliminary in years 1–3 to qualify for finals in year 4. Win three straight rounds in a preliminary and five in the finals. Preliminary qualification carries over to future finals.

*Evidence* · `OV10:0x02119950`, `OV10:0x02119D80`, `OV08:0x02114DD8`, `OV08:0x02114E88`, `OV08:0x02114EB4`, `MAIN:0x0205FB24`

### 54. Which Digimon is strongest?

**Partial** · There is no single confirmed overall winner. By the sum of the six stat caps (HP, TP, Attack, Defense, Wisdom, and Speed), Slayerdramon and Gallantmon tie at 7,735. By the biggest single hit against a capped Slayerdramon, ZeedGarurumon leads at 1,957. Damage over a whole fight depends on TP and how often attacks land, and that comparison is not settled here. The worked figures are in the battle system page.

*Evidence* · `MAIN:0x02061AF4`, `OV19:0x0211C674`, `OV19:0x0211D494` · [Battle system](battle-system.md#faq-54-what-strongest-measures)

### 55. What team should I use?

**Hypothesis** · Opinion-based. Try two attackers and a healer if you value recovery, or three attackers if you want to focus on quick knockouts. The code cannot tell us which you will prefer.

*Evidence* · (Opinion answer; these show how the game works, not which you will prefer.) `OV19:0x0211D630`, `OV19:0x0211D08C`, `OV19:0x0211C674` · [Battle system](battle-system.md#faq-55-two-attackers-and-a-healer-or-three-attackers)

### 56. Can I restart and try again after losing a battle?

**Confirmed** · Yes. Restart the game and choose Continue on the title screen to load the same in-game save. The game rebuilds its sequence of random outcomes from the save, so the same choices can make the fight play out the same way. Try changing your orders.

*Evidence* · `MAIN:0x02069A80`, `MAIN:0x0206A498`, `OV19:0x0211D520`

## Extra tips

### 57. How do I earn more bits?

**Confirmed** · Win Free Battles or repeat Title Matches. Repeat wins still pay, and the usual entry fee applies. You can also accept a sale offer for a Digimon.

*Evidence* · `MAIN:0x02088630`, `OV10:0x02119E14`, `OV08:0x02114C08`, `MAIN:0x0208BB00`

### 58. How do I sell a Digimon?

**Confirmed** · Accept an offer from your mail. Title Match and Championship wins can lead to offers. During raising, the game also checks at 10:00, 15:00, and 20:00 and can send an offer if there is room in your mail and any offer cooldown has expired.

*Evidence* · `OV19:0x02115E28`, `OV18:0x0212D6B8`, `MAIN:0x0208BB00`

### 59. How do I keep a favorite Digimon longer?

**Partial** · Only stages from In-Training up to Ultimate can get a lifespan extension, one per stage (see #8). For an Ultimate it adds 5,760 growth. That is six days on the full raising schedule (see #10), or five if you end every day early with End Day at 15:10 or noon, because the skipped minutes count at one growth per minute instead of one per two minutes. To qualify, the hidden care score must be 50 or higher when the Digimon gets old. Feeding, petting, treating, training, the Hot Springs, and a compatible cage mate all raise it (see #8). If it qualifies to Digivolve but your Tamer Rank is too low, it can get the extension then instead. Megas cannot be extended, so to keep a favorite Mega, plan around its fixed limit in #10.

*Evidence* · `OV18:0x0211ADD4`, `OV18:0x0211AE08`, `MAIN:0x020849C0`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions) · [Care score](care-score.md)

### 60. What’s the best time of year to have a Mega?

**Partial** · The aim is to have your Mega alive for as many Title Matches as you can. For the saved Slayerdramon example, Spring 5, Summer 3, Winter 6, and Winter 8 each cover 38 eligible Title Matches on full raising days before counting battle time. The best date changes with your Digimon and routine, so treat this as a worked example, not a universal date.

*Evidence* · `MAIN:0x02088998`, `MAIN:0x020919AC`, `OV18:0x0211F4E8` · [Lifespan and growth](lifespan-and-growth.md)

### 61. How do I find a particular Digimon?

**Confirmed** · Use the encounter table for wild locations and the evolution chart for routes. Species #187 is **Vikemon (in-game: PileVolcanomon)** on Zudomon’s route.

*Evidence* · `MAIN:0x020CCB04`, `MAIN:0x020A2E70` · [Evolution chart](evolution-chart.md#ultimate) · [Encounter table](data/ordinary-hunt-encounters.csv)

