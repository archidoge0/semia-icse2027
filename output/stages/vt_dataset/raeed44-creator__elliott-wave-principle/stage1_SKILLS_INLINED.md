---
name: elliott-wave-principle
description: Provides expert guidance on applying the Elliott Wave Principle to financial market analysis. Use when the user asks about wave counting, identifying impulse waves, corrective patterns (zigzags, flats, triangles), Fibonacci retracements, wave guidelines (alternation, channeling, volume), wave personality, or any Elliott Wave concepts. This skill includes detailed reference files covering rules, patterns, and examples.
---

# Elliott Wave Principle Skill

This skill helps you apply the Elliott Wave Principle to analyze financial market price data. It contains reference files with detailed rules, pattern descriptions, and guidelines.

## Quick Start

- If the user provides a chart or price data and asks for wave analysis, first determine the trend direction and look for the basic 5‑wave pattern (impulse) followed by a 3‑wave correction.
- Use the reference files to verify rules and identify specific patterns.

## Reference Files

The following files are available in the `references/` directory. Load them as needed based on the user’s question.

- **[basic-principles.md](references/basic-principles.md)** – Fundamental concepts: the 5‑3 wave structure, motive vs. corrective mode, wave degrees, labeling conventions.
- **[impulse-waves.md](references/impulse-waves.md)** – Rules for impulse waves (no overlap, wave 3 not shortest, etc.), extensions, truncations, diagonal triangles (ending and leading).
- **[corrective-patterns.md](references/corrective-patterns.md)** – Detailed descriptions of zigzags (single, double, triple), flats (regular, expanded, running), triangles (contracting, expanding), and combinations (double/triple threes).
- **[guidelines.md](references/guidelines.md)** – Key guidelines: alternation, channeling, volume characteristics, wave personality, and practical application tips.
- **[fibonacci-relationships.md](references/fibonacci-relationships.md)** – Fibonacci ratios in wave relationships (retracements, multiples, time sequences), how to apply them for price targets.
- **[glossary.md](references/glossary.md)** – Definitions of Elliott Wave terms (e.g., throw‑over, truncation, apex, etc.).

## How to Use This Skill

1. **Understand the user’s request**: Determine if they need wave counting, pattern identification, or explanation of concepts.
2. **Load relevant reference(s)**: For example, if the user asks about a specific corrective pattern, load `corrective-patterns.md`. If they ask about wave counting rules, load `impulse-waves.md` and `basic-principles.md`.
3. **Apply the rules**: Use the information to analyze the provided price data. Remember that the Wave Principle is probabilistic; multiple interpretations may be valid.
4. **Provide reasoning**: Explain your wave count, referencing the rules and guidelines used.

## Important Notes

- Always prioritize the **rules** (e.g., wave 3 cannot be shortest, wave 4 cannot overlap wave 1 in an impulse) over guidelines.
- When in doubt, consult the glossary for term definitions.
- The examples in the reference files illustrate typical patterns; actual market patterns may vary.
- For a comprehensive understanding, you may load multiple references. The files are designed to be modular; load only what you need to keep context efficient.

## [Additional Markdown]

### references/basic-principles.md

# Basic Principles of the Elliott Wave Principle

## The 5‑3 Pattern

- **Impulsive waves** (motive mode) move in the same direction as the trend of one larger degree. They subdivide into **five waves**.
- **Corrective waves** move against the trend of one larger degree. They subdivide into **three waves** (or a variation thereof).

A complete cycle consists of an impulsive wave (5 waves) followed by a corrective wave (3 waves). These cycles link together to form larger versions of the same pattern.

## Wave Degrees

Waves are categorized by relative size. Elliott named nine degrees, from largest to smallest:

- Grand Supercycle
- Supercycle
- Cycle
- Primary
- Intermediate
- Minor
- Minute
- Minuette
- Subminuette

Labels indicate the degree and function:

| Degree              | 5s With the Trend | 3s Against the Trend |
|---------------------|-------------------|----------------------|
| Grand Supercycle    | [I] [II] [III] [IV] [V] | [A] [B] [C] |
| Supercycle          | (I) (II) (III) (IV) (V) | (A) (B) (C) |
| Cycle               | I II III IV V          | A B C       |
| Primary             | [1] [2] [3] [4] [5]    | [A] [B] [C] |
| Intermediate        | (1) (2) (3) (4) (5)    | (a) (b) (c) |
| Minor               | 1 2 3 4 5              | A B C       |
| Minute              | [i] [ii] [iii] [iv] [v]| [a] [b] [c] |
| Minuette            | (i) (ii) (iii) (iv) (v)| (a) (b) (c) |
| Subminuette         | i ii iii iv v          | a b c       |

*Note: Brackets [ ] are used for Primary and Grand Supercycle degrees; parentheses ( ) for Intermediate and Supercycle degrees.*

## Motive vs. Corrective Mode

- **Motive mode**: Waves that propel the market in the direction of the larger trend. They are always five‑wave structures (impulses or diagonal triangles).
- **Corrective mode**: Waves that interrupt the larger trend. They are three‑wave structures or combinations thereof (zigzags, flats, triangles, double/threes).

## Relative Direction

A wave’s function is determined by its direction relative to the next larger trend:

- **Actionary wave** – trends in the same direction as the wave of one larger degree. Labeled with odd numbers (1,3,5) and letters (A,C,E,W,Y,Z).
- **Reactionary wave** – trends opposite to the wave of one larger degree. Labeled with even numbers (2,4) and letters (B,D,X).

All reactionary waves develop in corrective mode. Most actionary waves develop in motive mode, but some (e.g., waves in diagonal triangles, A waves in flats, etc.) develop in corrective mode – these are called **actionary‑corrective** waves.

### references/corrective-patterns.md

# Corrective Patterns

Corrections are more varied than impulses. They always unfold in three waves or a combination of three‑wave structures.

## Zigzag (5‑3‑5)

- Single zigzag: A‑B‑C, where A and C are impulses (5‑wave), B is a corrective (3‑wave).
- In a bull market, the top of wave B is noticeably lower than the start of wave A.
- Double zigzag: W‑X‑Y, where W and Y are zigzags, X is any corrective (often another zigzag).
- Triple zigzag: W‑X‑Y‑X‑Z.

## Flat (3‑3‑5)

In a flat, wave A lacks force and subdivides into 3 waves, B retraces most of A (often reaching or exceeding A’s start), and C subdivides into 5 waves.

- **Regular flat**: B ends about at the level of A’s start; C ends slightly beyond A.
- **Expanded flat (irregular)**: B exceeds A’s start; C ends substantially beyond A.
- **Running flat**: B well beyond A’s start, but C fails to reach the end of A (rare; occurs in very strong markets).

## Triangle (3‑3‑3‑3‑3)

Five overlapping waves labelled a‑b‑c‑d‑e, each subdividing into 3 waves. Triangles are usually sideways and indicate a balance of forces.

- **Contracting triangles**: symmetrical, ascending, descending – boundary lines converge.
- **Expanding (reverse symmetrical) triangle**: boundary lines diverge.
- **Running triangle**: wave b exceeds the start of wave a (a type of contracting triangle).
- Triangles almost always precede the final actionary wave of the larger pattern (wave 4, wave B, or final X).
- After a triangle, a “thrust” often follows, approximately equal to the widest part of the triangle.

## Combinations (Double Threes and Triple Threes)

Two or three simple corrective patterns combined, labelled W‑X‑Y (double) or W‑X‑Y‑X‑Z (triple). X waves are corrective (usually zigzags). Rules:

- Only one zigzag per combination.
- Only one triangle per combination, and it must appear as the final pattern.
- Examples: zigzag‑flat, flat‑triangle, flat‑flat‑flat, etc.

## Depth of Corrections

- Corrections (especially fourth waves) tend to end within the price territory of the previous fourth wave of lesser degree.
- Zigzags (especially second waves) may retrace deeply into the prior second wave area.
- Following a fifth‑wave extension, the correction often finds support at the low of wave two of the extension.

### references/fibonacci-relationships.md

# Fibonacci Relationships

The Fibonacci sequence (1,1,2,3,5,8,13,21,34,55,89,144,…) and the Golden Ratio φ = 0.618 (and its inverse 1.618) appear throughout market patterns.

## Retracements

- **Sharp corrections** (zigzags, double zigzags) often retrace **61.8%** or **50%** of the preceding wave.
- **Sideways corrections** (flats, triangles, combinations) often retrace **38.2%** of the preceding impulse wave (especially as wave 4).
- Wave 2 of an impulse often retraces 61.8% of wave 1; wave 4 often retraces 38.2% of wave 3.

## Multiples Within Impulses

- When wave 3 is extended, waves 1 and 5 tend toward **equality** or a **0.618** relationship.
- Wave 5 may be related to the distance from wave 1 through wave 3 by **0.618** or **1.618** (especially when wave 5 is extended).
- Wave 4 often divides the total impulse into the Golden Section: the portion after wave 4 is 0.382 (if wave 5 not extended) or 0.618 (if wave 5 extended) of the whole.

## Multiples Within Corrections

- **Zigzag**: Wave C often equals wave A, or is 1.618 times wave A.
- **Expanded flat**: Wave C is often 1.618 times wave A. Wave B may be 1.236 or 1.382 times wave A.
- **Triangle**: Alternate waves (e.g., c = 0.618 a, d = 0.618 b, e = 0.618 c) are common. In expanding triangles, the multiple is 1.618.
- **Combinations**: Net travel of one simple pattern may equal another or be 0.618 times it.

## Time Sequences

Fibonacci time periods often appear between important turning points. Examples from the PDF:

- 1921 to 1929 = 8 years
- 1929 to 1942 = 13 years
- 1932 to 1937 = 5 years (55 months)
- 1962 to 1974 = 12 years (not Fibonacci, but many others fit)

Use time relationships as confirmation, not as primary signals.

## Practical Application

When multiple Fibonacci relationships converge at the same price level, the likelihood of a reversal increases. Always base measurements on orthodox (pattern) terminations, not nominal extremes.

### references/glossary.md

# Glossary of Elliott Wave Terms

- **Alternation (guideline)** – If wave 2 is a sharp correction, wave 4 will usually be sideways, and vice versa.
- **Apex** – Intersection of the two boundary lines of a contracting triangle.
- **Corrective wave** – A three‑wave pattern (or combination) that moves opposite the larger trend.
- **Diagonal triangle (ending)** – Wedge‑shaped pattern with overlap, occurring in wave 5 or C; subdivides 3‑3‑3‑3‑3.
- **Diagonal triangle (leading)** – Wedge‑shaped pattern with overlap, occurring in wave 1 or A; subdivides 5‑3‑5‑3‑5.
- **Double three** – Combination of two simple sideways corrections (W‑X‑Y).
- **Double zigzag** – Two zigzags separated by an X wave.
- **Equality (guideline)** – In a five‑wave sequence, when wave 3 is longest, waves 1 and 5 tend to be equal.
- **Expanded flat** – Flat correction where wave B exceeds the start of wave A.
- **Failure (truncated fifth)** – Fifth wave fails to exceed the extreme of wave 3.
- **Flat** – Sideways correction labelled A‑B‑C, subdividing 3‑3‑5.
- **Impulse wave** – A five‑wave pattern subdividing 5‑3‑5‑3‑5, with no overlap of waves 1 and 4.
- **Motive wave** – Any five‑wave pattern that makes progress (impulse or diagonal triangle).
- **Orthodox top/bottom** – The end of a pattern, which may differ from the nominal price extreme.
- **Overlap** – Wave 4 entering the price territory of wave 1 (forbidden in impulses, allowed in diagonals).
- **Previous fourth wave** – The area where corrective patterns often terminate.
- **Running flat** – B wave well beyond A’s start, but C fails to reach A’s end (rare).
- **Sharp correction** – A corrective pattern that does not contain a price extreme beyond the prior impulse wave.
- **Sideways correction** – A corrective pattern that contains a price extreme beyond the prior impulse wave.
- **Throw‑over** – Brief penetration of a trendline on heavy volume at the end of a wave.
- **Triangle** – Corrective pattern subdividing 3‑3‑3‑3‑3, labelled a‑b‑c‑d‑e; trendlines converge (or diverge).
- **Truncated fifth** – See Failure.
- **Zigzag** – Sharp correction labelled A‑B‑C, subdividing 5‑3‑5.

### references/guidelines.md

# Guidelines (Probabilistic Observations)

## Alternation

- **Within impulses**: If wave 2 is a sharp correction (zigzag), wave 4 will likely be sideways (flat, triangle, combination) – and vice versa.
- **Within corrections**: If wave A is a flat, wave B will likely be a zigzag (or more complex), and vice versa. Complexity may also alternate.

## Channeling

- Draw a channel by connecting the ends of waves 1 and 3, then a parallel line touching wave 2. This often marks the boundary for wave 4.
- After wave 4 completes, adjust the channel using waves 2 and 4 to estimate wave 5.
- Use semilogarithmic scale for long‑term channels; arithmetic is acceptable for short‑term moves.

## Volume

- Volume typically peaks in wave 3 and diminishes in wave 5 (unless wave 5 extends).
- In ending diagonals, volume decreases during the pattern but spikes at the throw‑over.
- At lower degrees, volume in a fifth wave below Primary degree is usually less than in wave 3. If equal or greater, a fifth‑wave extension may be forming.

## Wave Personality (Mass Psychology)

- **Wave 1**: Often a basing process; many still believe the prior trend is intact; short‑selling common.
- **Wave 2**: Sharp retracement, fear returns; often tests the prior low; volume dries up.
- **Wave 3**: Strongest and broadest; clear trend; highest volume; most extended.
- **Wave 4**: Sideways; builds base for final leg; non‑confirmations may appear.
- **Wave 5**: Less dynamic than wave 3; optimism high but breadth narrow; may diverge with momentum.
- **Wave A**: Believed to be a pullback; technically damaging cracks appear.
- **Wave B**: “Phony” rally; sucker play; often narrow participation; unconfirmed by other averages.
- **Wave C**: Destructive; persistent and broad; resembles wave 3 in the opposite direction.
- **Wave D** (in triangles): Phony advance; often accompanied by increased volume.
- **Wave E** (in triangles): False breakdown; strongly bearish sentiment, but signals reversal.

## Throw‑over / Throw‑under

A throw‑over occurs when wave 5 briefly pierces the upper trendline on heavy volume, immediately reversing. A throw‑under (false breakdown) may precede a throw‑over.

## Right Look

A wave count must conform to the appropriate illustration; forcing a five‑wave count where a three‑wave pattern is obvious leads to errors. The overall shape and internal count must be consistent.

### references/impulse-waves.md

# Impulse Waves

## Rules (must not be violated)

1. **Wave 2 never retraces more than 100% of wave 1.**
2. **Wave 3 always travels beyond the end of wave 1.**
3. **Wave 3 is never the shortest among waves 1, 3 and 5.**
4. **Wave 4 never enters the price territory of wave 1** (i.e., no overlap in non‑leveraged cash markets).

## Guidelines (typical but not mandatory)

- Wave 3 is often the longest and is the most frequently extended wave.
- Waves 1 and 5 tend toward equality or a .618 relationship when wave 3 is extended.
- Parallel trend channels can be drawn to contain the impulse.

## Extensions

An extension is an elongated impulse with exaggerated subdivisions. Only one of the three actionary subwaves (1, 3 or 5) normally extends.

- If wave 3 extends, waves 1 and 5 are often simple and roughly equal.
- An extension may produce a total of 9 waves of similar size (e.g., when the extended wave subdivides clearly).
- Extensions warn of dramatic reversals after completion.

## Truncated Fifth (Failure)

A truncated fifth occurs when wave 5 fails to move beyond the end of wave 3. It often follows a powerful third wave and signals weakness.

## Diagonal Triangles

### Ending Diagonal

- Occurs in wave 5 or wave C (rarely).
- Wedge‑shaped within two converging lines.
- Subdivides **3‑3‑3‑3‑3** (all subwaves are zigzags or variations).
- Wave 4 almost always **overlaps** wave 1.
- Often ends with a brief “throw‑over” of the trendline.
- Bullish ending diagonals are followed by sharp declines; bearish ones by sharp advances.

### Leading Diagonal

- Occurs in wave 1 of an impulse or wave A of a zigzag.
- Also wedge‑shaped with converging lines and overlap of waves 1 and 4.
- Subdivides **5‑3‑5‑3‑5** (the subwaves in the direction of the larger trend are fives, the others are threes).
- Indicates continuation rather than termination.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "raeed44-creator",
  "slug": "elliott-wave-principle",
  "displayName": "elliott-wave-principle",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771552860301,
    "commit": "https://github.com/openclaw/skills/commit/2e7106a8f7d860cfe5a0a0335f15b004e75ecac0"
  },
  "history": []
}
```

