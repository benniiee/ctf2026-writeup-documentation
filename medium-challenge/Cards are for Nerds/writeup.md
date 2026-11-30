# Cards are for Nerds

## Understanding the challenge

This challenge gives us a ZIP file containing 10 cropped screenshots of Magic: The Gathering cards. Some of the crops show a full card, while others only show artwork, flavor text, rules text, or the bottom part of the card.

The goal is to identify all 10 cards using Scryfall, take the first letter of each card's English name in order from 01 to 10, and combine the letters into the flag.

The useful information is already inside the images. Each crop has a clue, such as flavor text, rules text, a type line, an artist name, a set code, a collector number, or the artwork itself. Scryfall was useful for searching these details, while Google Image Search helped when I needed to identify artwork or recognize which crossover set the card came from.

My plan was:

- Look at each image and write down every readable clue
- Search for the exact card on Scryfall
- Use advanced filters when the normal search returned too many results
- Take the first letter of each card name and combine them into the flag

## Process

I started with the simplest searches and moved to more specific filters when the results were too broad. The advanced searches were especially useful for set codes, collector numbers, flavor text, and card types.

### Image 01 — Indicate

The first image showed the flavor text **"You." — Sorin Markov**. I searched for the quote and the character name using Scryfall's flavor-text filter:

```text
ft:"Sorin Markov"
```

This led to **Indicate**, which gives the letter **I**.

![Image 01 — Indicate](image.png)

### Image 02 — Lightning Bolt

This image showed Thor artwork and was from a Marvel crossover card. I used Google Image Search to identify the character and then checked the matching Marvel card on Scryfall.

The card was **Lightning Bolt**, giving the letter **L**.

![Image 02 — Lightning Bolt](image2.png)

### Image 03 — Opt

The image contained flavor text referring to **Captain Storm**. I searched for the phrase using Scryfall's flavor-text filter:

```text
ft:"Captain Storm"
```

This identified the card as **Opt**, giving the letter **O**.

![Image 03 — Opt](image3.png)

### Image 04 — Vampiric Tutor

This crop only showed the bottom part of the card. The readable details were:

- Set code: `DMR`
- Collector number: `108`
- Artist: Raymond Swanland

Searching by set and collector number narrowed it down to **Vampiric Tutor**, giving the letter **V**.

```text
set:dmr cn:108
```

![Image 04 — Vampiric Tutor](image4.png)

### Image 05 — Elvish Mystic

This image showed a **Creature — Elf Druid** with a mana ability. I searched using the creature type and the visible ability text.

The card was **Elvish Mystic**, giving the letter **E**.

![Image 05 — Elvish Mystic](image5.png)

### Image 06 — Counterspell

The card text says **"Counter target spell."** The bottom of the card also showed the set code `DSC`, collector number `114`, and artist Zack Stella.

Searching by the set and collector number gave **Counterspell**, giving the letter **C**.

```text
set:dsc cn:114
```

![Image 06 — Counterspell](image6.png)

### Image 07 — Arcane Signet

This image showed a blood-stained crate with a handprint and partial lettering. The visible text was enough to search within the Star Trek Commander set, and the artwork matched **Arcane Signet**.

The card gives the letter **A**.

```text
set:trc name:/^a/
```

![Image 07 — Arcane Signet](image7.png)

### Image 08 — Rampant Growth

This image showed several people in purple clothing standing above a futuristic settlement. The green card frame and the Star Trek Commander artwork helped narrow the result down.

I searched the set for green cards beginning with `R` and compared the artwork:

```text
set:trc name:/^r/ c:g
```

The card was **Rampant Growth**, giving the letter **R**.

![Image 08 — Rampant Growth](image8.png)

### Image 09 — Dark Ritual

The artwork showed Doctor Doom and the rules text contained **"Add {B}{B}{B}."** Searching the rules text and checking the Marvel crossover print identified **Dark Ritual**.

```text
o:"Add {B}{B}{B}"
```

This gives the letter **D**.

![Image 09 — Dark Ritual](image9.png)

### Image 10 — Swords to Plowshares

The last image showed an older man walking through a garden or field. The artwork matched the Star Trek Commander card **Swords to Plowshares**.

This gives the letter **S**.

```text
set:trc name:/^s/
```

![Image 10 — Swords to Plowshares](image10.png)

## Card list

| Image | Clue used | Card | Letter |
|---|---|---|---|
| 01 | Flavor text: "You." — Sorin Markov | Indicate | I |
| 02 | Thor artwork from a Marvel crossover card | Lightning Bolt | L |
| 03 | Flavor text referring to Captain Storm | Opt | O |
| 04 | `DMR`, collector number `108`, Raymond Swanland | Vampiric Tutor | V |
| 05 | Creature — Elf Druid with a mana ability | Elvish Mystic | E |
| 06 | "Counter target spell", `DSC`, collector number `114` | Counterspell | C |
| 07 | Star Trek Commander crate artwork | Arcane Signet | A |
| 08 | Star Trek Commander artwork with a green frame | Rampant Growth | R |
| 09 | Doctor Doom artwork and `Add {B}{B}{B}` | Dark Ritual | D |
| 10 | Star Trek Commander garden artwork | Swords to Plowshares | S |

## Result

After identifying all 10 cards and taking the first letter of each card name in order, the letters spelled **ILOVECARDS**.

The flag is:

```text
U7{ilovecards}
```
