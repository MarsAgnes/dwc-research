# Digimon World Championship FAQ answers

These answers cover the USA Nintendo DS release (YDIE). They follow the question list in [strayfang007’s GameFAQs FAQ v1.8](https://gamefaqs.gamespot.com/boards/943756-digimon-world-championship/45836974); they do not copy that FAQ’s text beyond the question titles.

**Confirmed** means the game’s code or data supports the answer. **Partial** means it depends on the situation or has an open question. **Hypothesis** means it remains untested, or is a matter of opinion. These labels come from static analysis, not from live play. Questions #36, #41, #59, and #60 in particular still need in-game checks.

**Continue** means restarting the game and choosing **Continue** on the title screen. Species #187 is written as **Vikemon (in-game: PileVolcanomon)**. Addresses use the form `MODULE:0xADDR`.

## Game basics

### 1. What is Digimon World Championship?

**Confirmed** · It's a Digimon raising game in the spirit of the original virtual pets. You catch wild Digimon, look after them, train them, and watch them Digivolve as they grow. Then you send your team into battles and tournaments, where they fight on their own. Eventually your Digimon grow old and turn back into eggs, and the cycle starts again.

*Evidence* · `OV10:0x02118D48`, `OV19:0x0211D494`

### 2. How does it compare with Dawn, Dusk, or Digimon World DS?

**Partial** · Opinion-based. It feels like a virtual-pet game with tournaments.

*Evidence* · `OV10:0x02118D48`, `OV19:0x0211D494`

### 3. What does a typical day look like?

**Confirmed** · The day runs from 07:00 to 22:00. Title Match and Championship entry closes at 15:10. You can still start an ordinary hunt later in the day.

*Evidence* · `MAIN:0x0207B13C`, `OV10:0x0211A244`, `OV10:0x02119D80`, `OV18:0x02117100`

## Digivolving

### 4. What triggers Digivolution?

**Confirmed** · The game checks whether your Digimon can Digivolve at a few moments: when it finishes a session in a training cage, and when you come back to the raising screen (for example after a hunt or a battle). Battles count toward routes that need a number of battles or wins. Getting old enough also triggers its own check, even if you do nothing.

*Evidence* · `OV18:0x02121AC4`, `OV18:0x0211F5CC`, `OV18:0x0211F560`, `OV19:0x02116048` · [Lifespan and growth](lifespan-and-growth.md#when-digivolution-is-checked)

### 5. Why won’t my Digimon evolve?

**Confirmed** · Check the route’s requirements, your Tamer Rank, and your free roster Memory. When several routes qualify, the game checks them in a set order.

*Evidence* · `OV18:0x0211A2B4`, `OV18:0x0211ACE0`, `OV18:0x0211A994`, `OV18:0x0211AA34` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 6. I already meet the requirements. Why am I still waiting?

**Confirmed** · The game only checks once each time the raising screen loads, so if your Digimon met the requirements after that check, just waiting won't do anything. Put it in a training cage and let it finish a session, or leave the raising screen (go on a hunt, for example) and come back.

*Evidence* · `OV18:0x021192BC`, `OV18:0x0211F5CC`, `OV18:0x02121AC4` · [Lifespan and growth](lifespan-and-growth.md#when-digivolution-is-checked)

### 7. What’s the point of reverting to an egg?

**Confirmed** · Your Digimon keeps its nature and remembered forms. The reversion also raises its reversion count, which some new routes require.

*Evidence* · `MAIN:0x020631E4`, `MAIN:0x02063308`, `OV18:0x0211E0D8`, `OV18:0x0211A880`

### 8. Can I prevent my Digimon from reverting to an egg?

**Confirmed** · Yes, for a while. Every stage from In-Training up to Ultimate can get one lifespan extension per form; eggs and Megas can't. Your Digimon has a hidden care score from 0 to 100, and it needs at least 50 when it gets old for the extension to kick in. Feeding it until it's full, petting it, treating it, training it, resting it in the Hot Springs, and keeping it in a cage with a friendly Digimon all raise the score, while injuries and new illnesses lower it. If your Digimon qualifies to Digivolve but your Tamer Rank is too low, it can get the extension then instead. Megas can't be extended, so every Mega eventually turns back into an egg.

*Evidence* · `OV18:0x0211ADD4`, `OV18:0x0211A9B8`, `OV18:0x0211A2A4` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions)

### 9. How do I lengthen my Digimon’s lifespan by evolving it?

**Confirmed** · Forward Digivolution resets growth to zero, clears the old extension, and gives the new form its own lifespan. Waiting can trigger an age-based evolution first.

*Evidence* · `MAIN:0x02063388`, `MAIN:0x020635F4`, `OV18:0x0211EB5C`, `OV18:0x0211F560` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions)

### 10. How long until a Mega reverts?

**Confirmed** · Every Digimon has a hidden age counter called growth. While you raise it, growth goes up by 1 for every 2 in-game minutes (about 450 over a full day from 07:00 to 22:00), and the game adds a bonus of 540 overnight when the next day starts at 07:00. Time spent hunting or battling counts too, at 1 per minute. A Mega reverts to an egg at the first age check after its growth passes 30,240. If a Mega stays in its cage and you play full days, that's about 990 growth a day, so it reverts on the morning of day 31.

*Evidence* · `MAIN:0x020C1978`, `OV18:0x0211F4E8`, `OV18:0x0211C72C`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#how-growth-rises)

### 11. Why did my Digimon evolve into an unexpected form?

**Confirmed** · An earlier route may have qualified first. If the evolution came from age, the game can use a remembered form instead.

*Evidence* · `OV18:0x0211A288`, `OV18:0x0211AB4C` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 12. What can my Digimon become just by passing time?

**Confirmed** · The age check can choose the regular route or one of two remembered forms for the next stage. If no route qualifies, it can pick the newest remembered form.

*Evidence* · `OV18:0x0211AA94`, `OV18:0x0211AB4C`, `OV18:0x0211AD7C` · [Evolution chart](evolution-chart.md#reading-the-rows)

### 13. How do I get Slayerdramon or Brakedramon?

**Confirmed** · Wingdramon needs 60 Vaccine AP for Slayerdramon. Groundramon needs 60 Virus AP for Brakedramon. Both need 18 battles, one egg reversion, Gold rank or higher, and room in roster Memory.

*Evidence* · `MAIN:0x020A335C`, `MAIN:0x020A3398`, `OV18:0x0211A994`, `MAIN:0x020E324C` · [Evolution chart](evolution-chart.md#ultimate)

### 14. What counts as a battle for Digivolution?

**Confirmed** · A finished round counts for each roster Digimon that fought, even on a loss. Temporary generated Password teams are the exception. Ring training can add a battle without a win.

*Evidence* · `OV19:0x02115F50`, `OV19:0x02116048`, `OV18:0x0211C3CC`

### 15. How long does the passing-time requirement take?

**Confirmed** · Each form has a growth limit you must pass. Ordinary raising gives one point per two credited game minutes. Hunts, battles, and overnight growth can change the calendar wait.

*Evidence* · `MAIN:0x020C1978`, `OV18:0x02125CE8`, `OV18:0x0211F4E8`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#how-growth-rises)

### 16. Does exactly 50% win rate count?

**Confirmed** · At least 50% qualifies. Five wins in ten passes the ratio check. The route can also have a separate minimum battle count.

*Evidence* · `OV18:0x0211A864`, `OV18:0x0211A7D4`

### 17. How do I get penalties?

**Confirmed** · An ordinary injury adds one penalty, and becoming ill during live raising adds two. Forward Digivolution clears them. Winter adds injury risk to a specific extra cage effect.

*Evidence* · `OV18:0x02121BB4`, `OV18:0x0211CCEC`, `OV18:0x0211EB44`, `MAIN:0x020A0C68` · [Lifespan and growth](lifespan-and-growth.md)

### 18. Where do I find AP, and does it reset?

**Confirmed** · Track the hidden AP gains and losses in your training messages. Hidden AP starts at zero on each new form. Elemental resistances follow their own carryover rules.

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

**Confirmed** · If a Digimon dies from neglect, ten counted battles are enough for the ordinary path to give you an egg. Ultimate and Mega also qualify. An earlier form with fewer battles can be lost.

*Evidence* · `OV18:0x021237F8`, `OV18:0x0211E034`, `MAIN:0x020617B4` · [Evolution chart](evolution-chart.md#eggs)

## Training and care

### 23. What are the Tamer Ranks?

**Confirmed** · Green, Blue, Red, White, Bronze, Silver, Gold, Platinum, Champ, and Master. Win the Championship finals for Champ. At Champ, complete all 61 Title Matches for Master.

*Evidence* · `MAIN:0x020E3230`, `OV08:0x02114DE0`, `OV08:0x02114EB4`

### 24. Does my Digimon keep training in the same Gym?

**Confirmed** · It trains once when it settles in. Let it settle in a different kind of cage before moving it back. Injury, illness, or very low HP can block the session.

*Evidence* · `OV18:0x02120564`, `OV18:0x02120F1C`, `OV18:0x02120E80`

### 25. What do the battle stats do?

**Confirmed** · HP keeps you in the fight and TP pays for moves. Attack raises damage. Defense protects against neutral hits and resistances protect against elements. Speed shortens attack cooldown. Wisdom makes the AI reconsider sooner.

*Evidence* · `MAIN:0x020636A8`, `OV19:0x0211C570`, `OV19:0x021240F0`, `OV19:0x0211D40C` · [Battle system](battle-system.md)

### 26. Which resistance is each color?

**Confirmed** · From left to right, red is Heat, blue-violet is Cold, yellow is Thunder, sky blue is Light, and pink is Darkness.

*Evidence* · `MAIN:0x02088098`, `MAIN:0x02088268`

### 27. Where are the hidden family and attribute stats?

**Confirmed** · Watch the training messages. They show how much a hidden stat changed. Keep your own running total for the current form.

*Evidence* · `OV18:0x0211B8D4`, `OV18:0x02127EB8`

### 28. How do I tell resistance and development apart?

**Confirmed** · The colored strip shows elemental resistances. Use the training messages to track development AP for routes that ask for Dragon, Beast, Vaccine, or similar values.

*Evidence* · `MAIN:0x02088078`, `OV18:0x02127EB8`, `OV18:0x0211A288`

### 29. What do the eight natures change?

**Confirmed** · Docile targets the most active foe and Cool the least. Selfish and Lazy start with a random foe slot. Hasty and Coward look for the lowest current HP. Zealous targets the highest Attack and Daring the highest Defense. Nature also affects automatic orders, support moves, and some cage behavior.

*Evidence* · `OV19:0x02137A2C`, `OV19:0x02137A4C`, `MAIN:0x02062060`, `OV18:0x0211D828`

### 30. What do the signs above my Digimon mean?

**Confirmed** · Music notes mean singing, Zzz means sleep, a bandage means injury, and a needle means illness. Scribbles mean stress, and meat means hunger. Stars and a circle can mean collapse from low HP or neglect.

*Evidence* · `OV18:0x02118A5C`, `OV18:0x02118A7C`, `OV18:0x02118AA4`, `OV18:0x02118AC8`, `OV18:0x0211F674`

### 31. What does Protein do?

**Confirmed** · It boosts Attack for part of the next ordinary battle. The more it eats, the longer the boost can last. Normal feeding adds one injury-risk point per 16 portions.

*Evidence* · `MAIN:0x0205EEAC`, `OV19:0x0211BE98`, `OV18:0x02120180`

### 32. What are the Digimon stages?

**Confirmed** · Egg, In-Training I, In-Training II, Rookie, Champion, Ultimate, and Mega. In-Training II is the first stage eligible for ordinary battles.

*Evidence* · `MAIN:0x020C1978`, `OV10:0x02117A00`

### 33. What extra effects do cages have?

**Confirmed** · A training cage picks one possible result per session. The Gym can raise Attack and lower Defense together. Recovery cages give timed help. Ring training can add a battle to the record.

*Evidence* · `MAIN:0x020C9888`, `MAIN:0x0204F410`, `OV18:0x0211B77C`, `OV18:0x0211EA08`, `OV18:0x0211C3CC`

### 34. Where do I get more cages?

**Confirmed** · Check the shop after rank promotions and after winning specific Title Matches. Mini Gym is stocked from the start. Ring requires Master.

*Evidence* · `MAIN:0x020E1670`, `OV08:0x02114968`, `OV08:0x02116398`

### 35. How many times can I upgrade a cage?

**Confirmed** · Twice. A cage starts at level 1. Gold unlocks level 2, and Champ unlocks level 3.

*Evidence* · `MAIN:0x02066C7C`, `MAIN:0x020E3244`, `MAIN:0x02066CC4`

### 36. Can I cap all of a Digimon’s stats?

**Partial** · Ordinary training trades one stat against another. The calculated Wingdramon-to-Slayerdramon route at 99 egg reversions reaches all eleven caps. It still needs a full gameplay check.

*Evidence* · `OV18:0x0211B77C`, `MAIN:0x02062A08`, `MAIN:0x02063048`

### 37. How do seasons affect training?

**Confirmed** · Summer improves ordinary training gains and softens losses. Winter can add injury risk to one extra cage effect. Its ordinary stat changes match spring and autumn.

*Evidence* · `MAIN:0x020A0DB8`, `MAIN:0x020A0C68`, `OV18:0x0211B77C`, `OV18:0x0211C0EC`

## Hunting

### 38. How do I catch a wild Digimon?

**Confirmed** · Equip a suitable rope, draw a loop around the Digimon, and pull until its hunt meter is empty. Tap it with the hand when it’s ready. Use an Ultima Rope for Ultimates. Pulling too long can break the rope.

*Evidence* · `OV00:0x0211BDC8`, `MAIN:0x020C9ED2`, `OV00:0x021144A4`, `OV00:0x02119310`, `OV00:0x0211DB00`

### 39. Why can’t I use my newly bought hunting tool?

**Confirmed** · On the Hunt globe, open Settings and equip the tool in its slot. Put a new rope in the first slot to use it on the next hunt.

*Evidence* · `OV12:0x0211B1C4`, `OV12:0x0211B1D4`, `OV00:0x02121B34`

### 40. Why can’t I catch any more Digimon?

**Confirmed** · Your Hunt Memory Card may be full. The largest card you own gives 32, 64, or 96 G. Buy a bigger card or free space by releasing a held Digimon.

*Evidence* · `MAIN:0x02066CCC`, `OV00:0x02119310`

### 41. Where do I find Petitmon, and how do I start the Dragon line?

**Partial** · Win the Championship finals to unlock Linka Ruins. Hunt there in autumn from 08:00 to 15:59 for a rare Petitmon, or try reverting a wild-caught Otamamon with its history intact. Petitmon evolves through Bebydomon, Dracomon, and Coredramon.

*Evidence* · `MAIN:0x020C9D78`, `OV12:0x0211627C`, `MAIN:0x020A1CA4`, `MAIN:0x020A1BEC`, `OV18:0x0211E908` · [Linka Ruins](encounter-guide.md#linka-ruins)

### 42. Why is it daytime in one area when it’s night elsewhere?

**Confirmed** · Each area has its own day and night hours. The game picks the map using the location and the hour when you confirm entry.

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

**Confirmed** · Move with the D-pad and toggle control with START. B, Y, X, and A use attack slots 1–4, with fallbacks for missing moves. R uses your first SP move and L your second.

*Evidence* · `OV19:0x0211816C`, `OV19:0x02118990`

### 47. Do I need every evolution route to get 100% Digipedia?

**Confirmed** · Register all 216 non-egg species. Route discovery is separate. Both 214 and 215 species still show 99%.

*Evidence* · `MAIN:0x020F0C2C`, `OV04:0x02113790`

### 48. What do the battle orders do?

**Confirmed** · Normal Attack favors basic attacks, Special Attack favors specials, and Support favors SP moves. The fighter’s usable moves, TP, timing, and random rolls also matter.

*Evidence* · `OV19:0x0211D494`, `OV19:0x02137AC8`, `OV19:0x02137B34` · [Battle system](battle-system.md#ai-moves-and-offensive-targets)

### 49. Where can I see my support moves?

**Confirmed** · Open your Digimon’s stats and look for the two SP lines in the upper-right column. An empty slot says None.

*Evidence* · `MAIN:0x02087D48`, `MAIN:0x02087D6C`

### 50. How are support moves chosen?

**Confirmed** · Both SP slots come from your Digimon’s current form and nature. Evolving picks both again. For USA Megas, the first SP is fixed by species and the second depends on nature.

*Evidence* · `MAIN:0x02062060`, `MAIN:0x02063538`, `OV18:0x0211EB08`

### 51. Why do Gallantmon and Imperialdramon sometimes stop attacking?

**Confirmed** · Their free attacks count as specials, and their basic attack slots are empty. Normal and Special orders can leave them unable to attack early. Selfish follows the same Special Attack rules. Support can choose a free strike earlier if there’s enough TP.

*Evidence* · `MAIN:0x020E0374`, `MAIN:0x020E04AC`, `OV19:0x02137A50`, `OV19:0x02137B34`, `OV19:0x0211D568`

### 52. Which Digimon count as Vegetation?

**Confirmed** · Seas of Emeralds accepts Palmon, Floramon, Mushroomon, Aruraumon, Woodmon, Togemon, Vegiemon, RedVegiemon, and Cherrymon.

*Evidence* · `MAIN:0x020CD3B0`, `MAIN:0x020919AC`

### 53. Where and when can I enter the Championship or preliminaries?

**Confirmed** · Choose Battle → Championship on Autumn 5 from 07:00 through 15:09. At Bronze or above, clear a preliminary in years 1–3 to qualify for finals in year 4. Win three straight rounds in a preliminary and five in the finals. Preliminary qualification carries over to future finals.

*Evidence* · `OV10:0x02119950`, `OV10:0x02119D80`, `OV08:0x02114DD8`, `OV08:0x02114E88`, `OV08:0x02114EB4`, `MAIN:0x0205FB24`

### 54. Which Digimon is strongest?

**Partial** · You can compare the sum of the six stat caps, the biggest single hit against the same target, or damage over a whole fight. The last one depends on TP and how often attacks land.

*Evidence* · `MAIN:0x02061AF4`, `OV19:0x0211C674`, `OV19:0x0211D494` · [Battle system](battle-system.md#faq-54-what-strongest-measures)

### 55. What team should I use?

**Hypothesis** · Opinion-based. Try two attackers and a healer if you value recovery, or three attackers if you want to focus on quick knockouts.

*Evidence* · `OV19:0x0211D630`, `OV19:0x0211D08C`, `OV19:0x0211C674` · [Battle system](battle-system.md#faq-55-two-attackers-and-a-healer-or-three-attackers)

### 56. Can I restart and try again after losing a battle?

**Confirmed** · Yes. Restart the game and choose Continue on the title screen to load the same in-game save. The game rebuilds its random sequence, so the same choices can repeat the fight. Try changing your orders.

*Evidence* · `MAIN:0x02069A80`, `MAIN:0x0206A498`, `OV19:0x0211D520`

## Extra tips

### 57. How do I earn more bits?

**Confirmed** · Win Free Battles or repeat Title Matches. Repeat wins still pay, and the usual entry fee applies. You can also accept a sale offer for a Digimon.

*Evidence* · `MAIN:0x02088630`, `OV10:0x02119E14`, `OV08:0x02114C08`, `MAIN:0x0208BB00`

### 58. How do I sell a Digimon?

**Confirmed** · Accept an offer from your mail. Title Match and Championship wins can lead to offers. The game also checks at 10:00, 15:00, and 20:00 during raising when the mail queue and cooldown allow.

*Evidence* · `OV19:0x02115E28`, `OV18:0x0212D6B8`, `MAIN:0x0208BB00`

### 59. How do I keep a favorite Digimon longer?

**Partial** · An eligible Ultimate can get 5,760 extra growth. That adds six days on the full raising schedule, or five if you end every day at 15:10 or noon. Care, compatible cage mates, and some wins can help it qualify.

*Evidence* · `OV18:0x0211ADD4`, `OV18:0x0211AE08`, `MAIN:0x020849C0`, `MAIN:0x02084B74` · [Lifespan and growth](lifespan-and-growth.md#lifespan-extensions) · [Care score](care-score.md)

### 60. What’s the best time of year to have a Mega?

**Partial** · For the saved Slayerdramon example, Spring 5, Summer 3, Winter 6, and Winter 8 each cover 38 eligible Title Matches on full raising days before counting battle time. The best date changes with your Digimon and routine.

*Evidence* · `MAIN:0x02088998`, `MAIN:0x020919AC`, `OV18:0x0211F4E8` · [Lifespan and growth](lifespan-and-growth.md)

### 61. How do I find a particular Digimon?

**Confirmed** · Use the encounter table for wild locations and the evolution chart for routes. Species #187 is **Vikemon (in-game: PileVolcanomon)** on Zudomon’s route.

*Evidence* · `MAIN:0x020CCB04`, `MAIN:0x020A2E70` · [Evolution chart](evolution-chart.md#ultimate) · [Encounter table](data/ordinary-hunt-encounters.csv)

