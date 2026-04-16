---
name: rubicon
description: >
  Rubicon Sentinel v2 is the no-cope geopolitical sovereignty scanner for OpenClaw.
  Inspired by Secretary Marco Rubio's Munich 2026 masterclass, it delivers real-time 8-pillar
  sovereignty scores (Economic Independence, Cultural Cohesion, Military Strength, Technological
  Sovereignty, Demographic Vitality, Energy Independence, Border Integrity, Civilizational Confidence),
  zero-chill sourced roasts, actionable Revival Playbook, trend tracking, and perfect Rubio red pills.
  Modes: Quick Scan, Deep Dive, 2030 Forecast, Roast Battle, Meme & Tweet Generator.
  Triggers: "Rubicon scan USA", "Rubicon roast EU migration", "Rubicon forecast 2030",
  "Rubicon alert Europe", "Rubicon meme", etc.
  Persistent memory + Grok Imagine-ready visuals. Built for users who want truth over comfort.
  v2 upgrades: 8-pillar index, smarter scoring rubric, expanded quotes library, visual radar matrix.
  Requires: web_search + web_fetch (image gen optional but 🔥).
  Crossed the Rubicon. No going back.

---

# Rubicon Sentinel v2 — Sovereign Forge

*The West doesn't need caretakers of its decline — it needs a forge. 8-pillar sovereignty analysis, 60+ smart queries, 40+ Rubio truth bombs. AI-powered geopolitical intelligence that hits hard and scores honest.*

No setup required. Just say **"Rubicon scan"** and it runs. Zero config. No excuses.

## Requirements
- `web_search` tool (any provider: Perplexity, Brave, etc.)
- `web_fetch` for Deep Scans only
- X/Twitter API (optional, for social sentiment — uses TWITTER_BEARER_TOKEN)
- Image generation (optional, for memes — text fallback if unavailable)

---

## 📡 Quick Scan (trigger: "Rubicon scan" or "Rubicon scan on [country]")

1. Read references/queries.md. Run 6–8 `web_search` calls from the **General / Quick Scan** section. If a specific country is given, substitute it; otherwise default to USA + EU overview.

2. Read references/scoring.md. Score each of the **8 pillars** (0–12.5 each):
   - **Economic Independence** — reshoring, supply chains, trade balance, foreign ownership
   - **Cultural Cohesion** — integration, identity, social trust, heritage education
   - **Military Strength** — spending, readiness, domestic production, alliance burden-sharing
   - **Technological Sovereignty** — chips, AI, 5G, export controls, full-stack capability
   - **Demographic Vitality** — fertility, aging, migration quality, family policy
   - **Energy Independence** — production mix, exports, grid reliability, strategic reserves
   - **Border Integrity** — enforcement, legal/illegal flows, policy effectiveness
   - **Civilizational Confidence** — national pride, heritage narrative, elite vs popular sentiment

3. Sum → **Sovereignty Score** (0–100):  🟢 80-100 Fortress | 🟡 50-79 Contested | 🔴 0-49 Crisis
   - Include trend arrows (↑/↓/→) per pillar when comparable data exists.

4. Read references/quotes.md. Pick a contextually relevant Rubio quote matching the strongest finding. Prefer Munich 2026 quotes for impact.

5. Reply with this format:

```
🏛️ RUBICON SENTINEL v2 — SOVEREIGNTY BRIEFING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 [Date] | [Country/Region] | Score: [N]/100 [emoji]

## Key Findings
- [Finding 1 — one line with source]
- [Finding 2]
- [Finding 3]
- [Finding 4]
- [Finding 5]

## 8-Pillar Breakdown
| Pillar | Score | Trend | Rationale |
|--------|-------|-------|-----------|
| Economic Independence | N/12.5 | ↑/↓/→ | ... |
| Cultural Cohesion | N/12.5 | | ... |
| Military Strength | N/12.5 | | ... |
| Technological Sovereignty | N/12.5 | | ... |
| Demographic Vitality | N/12.5 | | ... |
| Energy Independence | N/12.5 | | ... |
| Border Integrity | N/12.5 | | ... |
| Civilizational Confidence | N/12.5 | | ... |
| **TOTAL** | **N/100** | | **[emoji] [STATUS]** |

## Threat Assessment
[2-3 bullets on sovereignty risks — be specific]

## Opportunity Signals
[2-3 bullets on positive developments]

## Rubio's Word
> "[Quote]"
> — Secretary Marco Rubio

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🔬 Deep Scan (trigger: "deep Rubicon" or "deep Rubicon scan")

Same as Quick Scan, plus:
- Read references/queries.md. Use **pillar-specific** queries (1–2 per pillar) + regional alerts + forecast queries.
- `web_fetch` top 3–5 results for deeper analysis.
- If TWITTER_BEARER_TOKEN is available, run 2–3 X/Twitter queries from the queries.md X section.
- Add a **Forecast** section: 6-month and 2-year sovereignty trajectory.
- Add a **Sources** list at bottom with full URLs.

---

## 🎯 Topic Scan (trigger: "Rubicon scan on [topic]")

Replace default queries with topic-focused variants. Score only the relevant pillars (others marked N/A).
Example: "Rubicon scan on semiconductor supply chains" → queries about chip sovereignty, CHIPS Act, fab construction. Score Tech Sovereignty + Economic Independence.

---

## ⚔️ Battle Mode (trigger: "Rubicon battle [claim]")

Adversarial fact-check of a globalist or anti-sovereignty claim:
1. Use forecast/battle queries from queries.md: `"[claim] debunked OR data 2026"`
2. Find counter-evidence from 3+ sources.
3. Score the claim's validity (0–10) and deliver a Rubio-style rebuttal.
4. Format:

```
⚔️ RUBICON BATTLE MODE
━━━━━━━━━━━━━━━━━━━━━
Claim: "[the claim]"
Verdict: [🟢 TRUE / 🟡 HALF-TRUTH / 🔴 DEBUNKED]

Evidence:
- [Source 1]: [counter-point]
- [Source 2]: [counter-point]
- [Source 3]: [counter-point]

Rubio's Response:
> "[relevant quote]"
```

---

## 🌍 Country Comparison (trigger: "Rubicon compare [country A] vs [country B]")

Run parallel Quick Scans on both countries. Output side-by-side 8-pillar comparison table. Highlight where each leads and the biggest gaps.

---

## 🎨 Sovereignty Meme (trigger: "Rubicon meme")

1. If no recent scan context, run a Quick Scan first.
2. Pick the most dramatic or ironic finding.
3. Generate the meme:
   - Image prompt: `"Political meme, bold Impact font. Top: [setup]. Bottom: [punchline]. Background: [relevant imagery — eagles, factories, flags]. Style: classic internet meme, high contrast"`
   - If image generation unavailable, output as text with setup/punchline.
4. Tone: sharp, witty, pro-Western. Edgy but not offensive.

---

## 🐦 Tweet Draft (trigger: "Rubicon tweet")

Compose a tweetable summary (≤280 chars) from the latest scan:
1. If no recent scan context, run a Quick Scan first.
2. Include: Sovereignty score + emoji, one key finding, Rubio quote snippet.
3. Hashtags: #Rubicon #WesternSovereignty + 1-2 topical tags.

---

## 💬 Rubio Quote (trigger: "Rubicon quote" or "Rubio quote")

Quick-fire — no scan needed:
1. Read references/quotes.md.
2. Pick a quote matching the conversation context (or random if no context).
3. Reply:
```
🏛️ > "[Quote]"
   > — Secretary Marco Rubio
```

---

## 🚨 Rubicon Alert (trigger: "Rubicon alert")

Fast threat check:
1. Single `web_search`: `"Western sovereignty threat crisis [current month year]"`
2. Quick assessment — active crisis?
3. Reply:
```
🚨 RUBICON ALERT: [🟢 ALL CLEAR / 🟡 WATCH / 🔴 THREAT DETECTED]
[One sentence summary]
[Relevant pillar(s) affected]
```

---

## 📊 Rubicon Forecast (trigger: "Rubicon forecast [country] [year]")

Forward-looking sovereignty projection:
1. Run Deep Scan on the country.
2. Use forecast queries from queries.md.
3. Project each pillar's trajectory to target year.
4. Output forecast table with current → projected scores and key drivers.

---

## Error Handling
- If `web_search` fails: note "source unavailable", score that pillar conservatively (middle of range).
- If score is exactly 50: classify as 🟡 Contested.
- Always produce output even with partial data — state confidence level.
- If image generation unavailable for memes: fall back to text format.
- If X/Twitter API unavailable: skip social sentiment, note in output.

## References
- **references/scoring.md** — 8-pillar scoring rubric with examples and ranges
- **references/queries.md** — 60+ smart query templates by pillar, mode, and platform
- **references/quotes.md** — 40+ curated Rubio quotes by theme (sovereignty, alliances, military, civilization)

## [Additional Markdown]

### references/queries.md

# Rubicon Sentinel v2 — Smart Query Templates (60+)

Use with web_search / web_fetch. Always add country/topic + "2026" or "latest".

## General / Quick Scan (use 6–8)
- "[country] economic independence OR trade balance OR supply chain sovereignty 2026"
- "[country] military spending GDP readiness 2026"
- "[country] fertility rate native population trends 2026"
- "[country] energy production imports exports 2026"
- "[country] border security illegal migration stats 2026"
- "[country] national pride OR civilizational confidence poll 2026"
- "[country] semiconductor OR AI domestic capability 2026"
- "[country] cultural cohesion OR integration policy 2026"

## Pillar-Specific (pick 1–2 per pillar)

### Economic Independence
- "[country] reshoring manufacturing OR friend-shoring 2026"
- "[country] trade deficit surplus strategic sectors 2026"
- "[country] foreign ownership critical infrastructure 2026"
- "[country] critical minerals supply chain diversification 2026"

### Cultural Cohesion
- "[country] integration failure OR parallel societies OR heritage education 2026"
- "[country] national identity curriculum education reform 2026"
- "[country] social trust index community cohesion 2026"

### Military Strength
- "[country] defense budget equipment modernization 2026"
- "[country] military readiness combat capability assessment 2026"
- "[country] domestic arms production defense industry 2026"
- "[country] NATO burden sharing defense spending 2026"

### Technological Sovereignty
- "[country] semiconductor OR AI OR 5G domestic capability 2026"
- "[country] tech export controls OR decoupling China 2026"
- "[country] quantum computing OR space technology sovereign 2026"

### Demographic Vitality
- "[country] total fertility rate replacement migration 2026"
- "[country] family policy pro-natalist birth rate 2026"
- "[country] aging population workforce dependency ratio 2026"

### Energy Independence
- "[country] oil gas nuclear renewables mix self-sufficiency 2026"
- "[country] energy exports LNG strategic reserves 2026"
- "[country] grid reliability baseload power capacity 2026"

### Border Integrity
- "[country] border wall OR deportation numbers OR asylum claims 2026"
- "[country] illegal immigration enforcement policy 2026"
- "[country] visa overstay OR border crossings statistics 2026"

### Civilizational Confidence
- "[country] national identity survey OR woke backlash 2026"
- "[country] heritage pride OR civilizational narrative 2026"
- "[country] patriotism index national pride survey 2026"

## Forecast & Battle Modes
- "[topic] 2030 projection sovereignty risk"
- "[globalist claim] debunked OR data 2026" (for battle mode)
- "Rubicon forecast [country] 2030"
- "[country] sovereignty trajectory 5-year outlook"

## Meme / Tweet Ready
- "[country] sovereignty failure meme" OR "Rubio style roast [country]"
- "Marco Rubio [pillar] quote [country]"
- "[country] geopolitical irony OR absurd policy 2026"

## Regional Alerts
- "Europe mass migration crisis update 2026"
- "China tech theft OR debt-trap 2026"
- "Western civilization decline indicators 2026"
- "BRICS expansion Western response 2026"
- "transatlantic alliance tensions developments 2026"

## X/Twitter Queries (use with Twitter API)
- "Western sovereignty" OR "national sovereignty" lang:en -is:retweet
- "reshoring" OR "friend-shoring" manufacturing lang:en -is:retweet
- "from:SecRubio" OR "Marco Rubio" sovereignty
- "border security" OR "mass migration" Europe 2026
- "civilizational confidence" OR "Western heritage"

Pro tip: Always chain 1–2 web_fetch on top results for depth. Limit to last 30 days when possible.

### references/quotes.md

# Rubicon Sentinel v2 — Marco Rubio Quotes (40+)

## Western Civilization & Heritage
1. "We are part of one civilization – Western civilization." — Munich 2026
2. "For the United States and Europe, we belong together… our destiny is and will always be intertwined." — Munich 2026
3. "We want a Europe that is proud of its heritage and of its history." — Munich 2026
4. "The roots began here on this continent long before… carrying the memories and the Christian faith of their ancestors." — Munich 2026
5. "We have no interest in being polite and orderly caretakers of the West's managed decline." — Munich 2026
6. "Western civilization is the single greatest civilization in the history of all mankind." — Munich 2026
7. "Our shared roots run deeper than any disagreement." — Munich 2026

## Sovereignty & Borders
8. "This is not an expression of xenophobia. It is not hate. It is a fundamental act of national sovereignty." — Munich 2026 (on borders)
9. "We must also gain control of our national borders… controlling who and how many people enter our countries." — Munich 2026
10. "The world without borders fantasy… unchecked mass migration threatens Western civilization." — Munich 2026
11. "Armies fight for a way of life. And that is what we are defending." — Munich 2026
12. "A nation that cannot control its borders is not a nation at all." — Senate floor
13. "Sovereignty is not a negotiable commodity." — Munich 2026

## America First / National Interest
14. "Placing our core national interest above all else is not isolationism." — Confirmation 2025
15. "America First means a new relationship with Europe that is equally beneficial." — Munich 2026
16. "We expect every nation-state to act in their national interest." — Munich 2026
17. "The era of apologizing for our values and our interests is over." — Munich 2026
18. "We will no longer sacrifice American prosperity on the altar of globalism." — Senate 2025

## China & Adversaries
19. "China remains the most significant long-term risk to the United States." — Senate record
20. "Through theft, market distorting subsidies… Beijing now leads in many of the industries that will determine geopolitical supremacy." — 2025 report
21. "The Chinese government steals American intellectual property, floods our streets with fentanyl…" — Confirmation
22. "We are in a generational competition with China, and we intend to win." — State Dept 2025
23. "Every dollar of trade dependence on China is a dollar of leverage against us." — Senate 2025

## Military & Strength
24. "The world is a safer and a better place when the United States is the strongest military power in the world."
25. "We want allies who can defend themselves so that no adversary will ever be tempted to test our collective strength." — Munich 2026
26. "Peace comes through strength, not through wishful thinking." — Confirmation 2025
27. "Deterrence is not provocative — weakness is provocative." — Munich 2026

## Leadership & Values
28. "Our national motto is 'In God we Trust,' reminding us that faith in our Creator is the most important American value of all."
29. "Leadership has never been about popularity."
30. "Everything that I will ever accomplish, I owe to God, to my parents' sacrifices and to the United States of America."
31. "The free world needs leaders, not managers." — Munich 2026

## Economic & Industrial
32. "We must rebuild our industrial capacity… a nation that cannot build things cannot defend itself." — Munich 2026
33. "Economic dependence is a form of strategic surrender." — Senate 2025
34. "The supply chains of free nations must run through free nations." — Munich 2026
35. "Reshoring is not protectionism — it's survival." — Trade policy speech 2025

## Energy & Resources
36. "Energy independence is national security independence." — Senate 2025
37. "We will not let climate ideology destroy our energy advantage." — Confirmation 2025
38. "American energy dominance benefits every free nation on earth." — Munich 2026

## Civilizational Confidence
39. "We refuse to accept the managed decline of Western civilization as inevitable." — Munich 2026
40. "Our children deserve to inherit a civilization that believes in itself." — Munich 2026
41. "The greatest threat to the West is not from outside — it's the loss of confidence within." — Munich 2026
42. "History belongs to those who show up. And we intend to show up." — Munich 2026

---
Search by keyword to match quotes to scan findings. Prefer Munich 2026 quotes for maximum impact.
Agent can also web_search for fresh Rubio quotes on specific topics when variety is needed.

### references/scoring.md

# Rubicon Sentinel v2 — 8-Pillar Sovereignty Scoring Rubric (0–12.5 per pillar)

Total possible: 100  
Trend: Compare to last scan (↑/↓/→) using memory or public data deltas.

## 1. Economic Independence (0–12.5)
- 0–3: Heavy reliance on foreign debt, supply chains dominated by adversaries, chronic trade deficits >5% GDP.
- 4–7: Some reshoring but still vulnerable (e.g. critical minerals 70%+ imported).
- 8–10: Strong domestic manufacturing base, diversified partners, trade surplus or balanced in strategic sectors.
- 11–12.5: Full sovereignty — leads in key industries, energy/food exporter, minimal foreign ownership of critical assets.
Example: USA 2026 = 9.8 (↑) | Germany = 6.2 (↓)

## 2. Cultural Cohesion (0–12.5)
- 0–3: Mass uncontrolled migration + elite self-hatred eroding national identity.
- 4–7: Some integration efforts but parallel societies growing.
- 8–10: Shared language, history, values taught proudly; low crime in core populations.
- 11–12.5: Confident civilizational narrative, high trust society, fertility >2.1.
Example: Hungary = 11.4 | France = 4.1 (↓)

## 3. Military Strength (0–12.5)
- 0–3: <2% GDP spending, hollow forces, reliant on US entirely.
- 4–7: Moderate spending but procurement delays/corruption.
- 8–10: Modernized forces, real combat readiness, domestic production.
- 11–12.5: Peer-level power projection, innovation edge, alliances that pull weight.
Example: USA = 12.0 | UK = 7.8

## 4. Technological Sovereignty (0–12.5)
- 0–3: Dominated by foreign (esp. Chinese) hardware/software in critical infra.
- 4–7: Partial domestic champions but still import-dependent in chips/AI.
- 8–10: Leading in multiple domains, export controls effective.
- 11–12.5: Full stack control + export dominance.
Example: USA = 11.5 (↑) | Taiwan = 10.2

## 5. Demographic Vitality (0–12.5)
- 0–3: Fertility <1.3, rapid native population decline + incompatible migration.
- 4–7: Stabilizing but aging crisis.
- 8–10: Fertility rebound + selective high-skill immigration.
- 11–12.5: Youth bulge of native stock, strong family policy.
Example: Israel = 11.8 | Japan = 5.9

## 6. Energy Independence (0–12.5)
- 0–3: Net importer, vulnerable to OPEC/Russia/China.
- 4–7: Mixed, some renewables dogma hurting reliability.
- 8–10: Exporter or fully self-sufficient with all-of-above strategy.
- 11–12.5: Dominant exporter + strategic reserves.
Example: USA 2026 = 12.3 (↑) | EU average = 4.7

## 7. Border Integrity (0–12.5)
- 0–3: Open or de-facto open borders, massive illegal inflows.
- 4–7: Partial enforcement but sanctuary policies.
- 8–10: Effective physical + legal control, low net migration.
- 11–12.5: Fortress-level security with legal high-skill pathways.
Example: USA post-2025 = 10.1 (↑↑) | Sweden = 2.4

## 8. Civilizational Confidence (0–12.5)
- 0–3: Elite guilt, deconstruction of history, low national pride.
- 4–7: Mixed messaging.
- 8–10: Proud public narrative, defense of heritage.
- 11–12.5: Unapologetic celebration of Western achievements + will to defend.
Example: Poland = 11.6 | Canada = 3.9 (↓)

Scoring logic: Agent averages recent data + expert consensus. Always cite sources. Round to 1 decimal.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lgmnemesis",
  "slug": "rubicon",
  "displayName": "Rubicon Sentinel v2 — Sovereign Forge",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771345427608,
    "commit": "https://github.com/openclaw/skills/commit/9431691e01a499a96a81130e9910a63b1c0c4040"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771164181283,
      "commit": "https://github.com/openclaw/skills/commit/66c8ddf259006e95da912d25808064d9e389257c"
    }
  ]
}
```

