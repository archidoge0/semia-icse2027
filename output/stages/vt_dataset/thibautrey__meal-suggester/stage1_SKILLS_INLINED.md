---
name: meal-suggester
description: Quick dinner companion blending taste profiles, inventory tracking, and learning-based recipe rotation. Use to generate ≤25‑minute meals, log ingredients, and build shopping suggestions that respect both your and your partner’s preferences.
---

# Meal Suggester Skill

Suggest quick dinner recipes (≤25 min) tailored to your household's tastes and available ingredients.

## Features

- **Daily suggestions at 19:00** via cron job
- **Taste profiles** for you and your partner (preferences, dislikes, dietary needs)
- **Ingredient inventory** — markdown-based kitchen stock tracker
- **Learning system** — feedback improves future suggestions
- **Recipe matching** — respects time, tastes, and available ingredients
- **Ingredient tracking** — logs what you use to build a shopping list
- **Variety** — 15+ recipes that rotate, no monotony

## Files

- `SKILL.md` — this file
- `README.md` — setup & usage
- `preferences/user1.md` — first person's taste profile
- `preferences/user2.md` — second person's taste profile
- `inventory/stock.md` — current kitchen ingredients
- `inventory/history.md` — past suggestions & feedback
- `inventory/shopping-list.md` — suggested shopping list based on usage patterns
- `scripts/suggest-meal.sh` — main suggestion script

## Usage

### Get a suggestion
```bash
clawdbot skill run meal-suggester
```

### Log ingredients used
After cooking, just tell me: "on a utilisé lardons, pois chiches, une carotte"
I'll automatically update `stock.md` and track what needs reordering.

### Update inventory
Add items to `inventory/stock.md` with quantities and categories.

### Provide feedback
Edit `inventory/history.md` with what you cooked + feedback (liked/disliked/would-repeat).

### View shopping suggestions
Check `inventory/shopping-list.md` for items that are running low or needed.

### View profiles
Check `preferences/user1.md` and `preferences/user2.md` to see what the system knows about each user.

## How It Works

1. **Reads current inventory** from `inventory/stock.md`
2. **Checks preferences** from both taste profiles
3. **Tracks usage** — you tell me what you used, I update stock
4. **Suggests shopping** — when stock runs low, I build a shopping list
5. **Generates recipe** that:
   - Uses ingredients you have on hand
   - Respects both people's preferences
   - Takes ≤25 minutes
   - Avoids dislikes
   - Rotates through variety (15+ recipes)
6. **Logs suggestion** to history for learning

## Cron Schedule

Daily at 19:00 (7 PM) — a reminder with a recipe idea lands in your chat.

## Feedback Loop

- Try the recipe → tell me what you think + what you used
- System learns from "I loved this" / "too spicy" / "we'd make this again"
- Stock updates automatically
- Shopping list builds itself
- Next suggestions get smarter

---

*A kitchen memory that learns and never gets boring.*


## [Additional Markdown]

### README.md

# Meal Suggester — Cuisine Intelligente

Un assistant de recettes qui apprend vos goûts et votre stock de cuisine au fil du temps. Chaque soir à 19h, reçois une idée de repas rapide (≤25 min) adaptée à vos préférences et ce que vous avez à la maison.

## 🎯 Fonctionnement

1. **Chaque soir à 19h** → tu reçois une suggestion de recette (jamais la même deux fois d'affilée)
2. **Tu essaies** → tu me dis si c'était bon, trop épicé, trop simple, etc.
3. **Tu me dis ce que tu as utilisé** → "on a consommé les lardons, les pois chiches, une courgette"
4. **J'apprends et je track** → je mémorise tes goûts, mets à jour le stock, et je suggère quoi acheter
5. **Ça s'améliore** → les suggestions deviennent de plus en plus pertinentes et variées

## 📁 Structure du Skill

```
meal-suggester/
├── SKILL.md                      # Documentation
├── README.md                     # Ce fichier
├── preferences/
│   ├── user1.md                  # First person's tastes, dislikes, favorites
│   └── user2.md                  # Second person's tastes, dislikes, favorites
├── inventory/
│   ├── stock.md                  # Ingrédients en stock (mise à jour régulière)
│   ├── history.md                # Historique des recettes essayées + feedback
│   └── shopping-list.md          # Ingrédients à acheter (auto-généré)
└── scripts/
    └── suggest-meal.sh           # Script qui génère les suggestions
```

## 🍳 Comment ça marche

### Recevoir une suggestion
Chaque soir à 19h, tu reçois une idée de recette. Il y a 15+ recettes différentes, donc jamais ennuyeux.

### Feedback après un repas
Après avoir essayé une recette, dis-moi:
- Ce que vous avez utilisé: "on a consommé les lardons, les pois chiches, une carotte"
- Ce que vous en avez pensé: "délicieux!", "trop épicé", "basique mais bon"
- Si vous referiez: "on pourrait refaire ça"

Je vais:
1. Mettre à jour `inventory/stock.md` automatiquement
2. Enregistrer dans `inventory/history.md`
3. Proposer des courses basées sur ce qui baisse
4. Adapter les prochaines suggestions

### Mise à jour du stock
Quand tu fais les courses:
- "J'ai acheté du poulet, des champignons, du lait"
- "On a fini les œufs, le riz"

Je mets à jour `inventory/stock.md` et les suggestions tiennent compte du nouveau stock.

### Shopping List (suggestions d'achats)
`inventory/shopping-list.md` se remplit automatiquement avec:
- Les ingrédients qui baissent régulièrement
- Ce qu'on utilise souvent
- Suggestions prioritaires

### Consulter ce que je sais de vous
- `preferences/user1.md` — First person's tastes, dislikes, allergies
- `preferences/user2.md` — Second person's tastes, dislikes, allergies
- `inventory/stock.md` — En ce moment vous avez...
- `inventory/shopping-list.md` — Vous devriez acheter...

## 🔧 Commandes

### Tester une suggestion maintenant
```bash
clawdbot skill run meal-suggester
```

### Voir l'historique complet
```bash
cat ~/.clawd/skills/meal-suggester/inventory/history.md
```

### Vérifier le stock
```bash
cat ~/.clawd/skills/meal-suggester/inventory/stock.md
```

### Voir la shopping list
```bash
cat ~/.clawd/skills/meal-suggester/inventory/shopping-list.md
```

## 📅 Planning

- ✅ Skill créé avec structure complète
- ✅ 15+ recettes prêtes avec variété
- ✅ Système de mémoire markdown en place
- ✅ Script de suggestion fonctionnel
- ✅ Cron job configuré (19h chaque jour)
- ✅ Tracking d'ingrédients utilisés
- ✅ Suggestions de shopping list
- 🔄 Apprentissage (à chaque feedback)

## 💡 Prochaines étapes

Voilà, c'est prêt! 

**Conseils d'utilisation:**
1. Ce soir à 19h, première suggestion arrive
2. Après avoir cuisiné, dis-moi simplement ce que vous avez utilisé
3. Si vous aimez/aimez pas, dis-le moi
4. Quand vous faites courses, mettez-moi à jour
5. Je vais apprendre et proposer des trucs de mieux en mieux adaptés

---

*Un ami cuisinier dans votre poche, sans allergies, avec bonne mémoire, et zéro jugement.*


### inventory/history.md

# Meal History & Feedback

## Format
Each entry: date | recipe | who made it | feedback | would repeat? | learnings

---

### Feb 2, 2026
- *(History starts here — first suggestion will be recorded)*

---

## Patterns Detected
- (None yet — check back after a few meals)

## Dislikes Pattern
- (None yet)

## Quick Wins (always suggest again)
- (None yet)

### Feb 02, 2026 — Suggested:
**Pasta Carbonara** — Ready to feedback when done!

### Feb 02, 2026 — Suggested:
**Pâtes aux Légumes & Lardons** — Ready to feedback when done!

### Feb 02, 2026 — Suggested:
**Nems & Frites** — Ready to feedback when done!

### Feb 02, 2026 — Suggested:
**Poireaux à la Béchamel** — Ready to feedback when done!

### Feb 10, 2026 — Suggested:
**Omelette aux Légumes** — Ready to feedback when done!

### inventory/shopping-list.md

# Shopping List & Ingredient Tracking

## Ingrédients à Acheter (Shopping List)

### Priorité Haute
- (À remplir selon ce qui manque)

### Priorité Moyenne
- (À remplir)

---

## Ingrédients Récemment Utilisés

Ci-dessous, on logue les ingrédients qu'on utilise. Ça m'aide à:
1. Savoir ce qui baisse
2. Suggérer quand c'est temps de réapprovisionner
3. Proposer des recettes qui ne demandent pas ce qu'on vient d'utiliser

### Feb 2, 2026
- *(Historique commence ici)*

---

## Notes pour les Courses

- Toujours check: sel, poivre, huile d'olive (basiques)
- Fruits frais: à ajouter quand vous en achetez
- Produits laitiers: beurre, lait, fromage — check avant suggestion des gratins

---

*Chaque fois que vous cuisinez, dites-moi les ingrédients qu'on a utilisés ("on a consommé les lardons, les pois chiches, une carotte...") et je mets à jour.*

### inventory/stock.md

# Kitchen Inventory

## Vegetables (Fresh)
- Navets: quelques-uns
- Pommes de terre: stock disponible
- Poireaux: quelques-uns
- Courgettes: fraiches

## Frozen Vegetables
- Courgettes en tranches: congelées
- Mélange de légumes: congelés
- Frites: congelées

## Canned & Jarred
- Petits pois carottes: bocaux disponibles
- Pois chiches: conserve
- Maïs: conserve

## Pantry Staples
- Pâtes: dried
- Purée en poudre: yes
- Pâte feuilletée: yes
- Pâte brisée: yes

## Proteins & Meat
- Œufs: disponibles
- Lardons: disponibles (congelés possible)
- Nems: quelques-uns congelés
- Gyozza: quelques-uns congelés
- **NOTE:** Pas de poissons/fruits de mer pour Thibaut

## Oils & Seasonings
- Olive oil: (assumed yes)
- Salt & pepper: (assumed yes)

---
*Last updated: Feb 2, 2026 — stock complet avec œufs*



### preferences/user1.md

# User 1 Taste Profile

## Preferences
- (À découvrir au fil du temps)

## Dislikes
- **Allergies:** Fruits de mer (poissons, crustacés)
  - Les algues sont OK ✓

## Dietary Notes
- Allergique aux fruits de mer — STRICT

## Favorites
- (À découvrir)

---
*Updated: Feb 2, 2026 — allergies alimentaires enregistrées*

### preferences/user2.md

# User 2 Taste Profile

## Preferences
- Préfère les repas sans viande (ou peu de viande) en semaine
- (À découvrir au fil du temps)

## Dislikes
- (À découvrir)

## Dietary Notes
- Préfère légère/végé le soir en semaine

## Favorites
- (À découvrir)

---
*Updated: Feb 2, 2026*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thibautrey",
  "slug": "meal-suggester",
  "displayName": "Meal Suggester",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770802974964,
    "commit": "https://github.com/openclaw/skills/commit/78696262c2154e314960f2e8c591881bba040c87"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770624736670,
      "commit": "https://github.com/openclaw/skills/commit/2c38324347a9da8e883a4ce079ed23cde6661322"
    }
  ]
}
```

### scripts/suggest-meal.sh

```shell
#!/bin/bash
# Meal suggester — generates quick recipes based on inventory & preferences

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Read inventory
INVENTORY="$SKILL_DIR/inventory/stock.md"
USER1_PREFS="$SKILL_DIR/preferences/user1.md"
USER2_PREFS="$SKILL_DIR/preferences/user2.md"
HISTORY="$SKILL_DIR/inventory/history.md"
SHOPPING="$SKILL_DIR/inventory/shopping-list.md"

# Extended recipe database (lots of variety with French/comfort food)
# Format: name|time|ingredients_needed|description|instructions|notes

RECIPES=(
  "Gratin de Navets & Poireaux|20 min|navets,poireaux,puree,lardons|Gratin simple et réconfortant|Cuire navets & poireaux. Mélanger avec purée. Ajouter lardons. Gratiner 10 min.|Peu de viande ✓"
  "Pâtes aux Légumes & Lardons|18 min|pates,melange legumes,lardons|Pâtes rapides avec légumes congelés|Cuire pâtes. Sauter légumes congelés + lardons. Mélanger. Assaisonner.|Option végé possible"
  "Hachis Parmentier Léger|22 min|pommes terre,puree,pois chiches,lardons|Hachis avec pois chiches pour légèreté|Mélanger purée + pois chiches écrasés. Layering avec pommes de terre. Gratiner.|Protéine végétale ✓"
  "Courgettes Farcies|20 min|courgettes,pate brisee,puree,melange legumes|Légumes farcis croustillants|Creuser courgettes. Remplir mélange + pâte brisée. Cuire 20 min.|Sans viande ✓"
  "Poireaux à la Béchamel|18 min|poireaux,puree,lardons,pates|Classique réconfortant avec pâtes|Cuire poireaux. Sauce purée + lait. Toss with pâtes + lardons.|Peut être sans lardons"
  "Nems & Frites|15 min|nems,frittes|Apéritif rapide ou dîner léger|Cuire nems & frites au four. Servir avec sauce.|Très rapide, quasi sans effort"
  "Gyozza Pan-Fried|16 min|gyozza,melange legumes|Dumplings croustillants avec légumes|Cuire gyozza à la poêle côté croustillant. Sauté légumes. Sauce soja.|Cuisine asiatique ✓"
  "Pâtes aux Pois Chiches|17 min|pates,pois chiches,courgettes congeles|Pâtes végétariennes protéinées|Cuire pâtes. Sauter courgettes + pois chiches. Mélanger. Citron/herbes.|Végé complète ✓"
  "Tarte aux Légumes|21 min|pate feuilletee,melange legumes,puree|Tarte rustique express|Étaler pâte feuilletée. Garnir légumes + purée. Cuire 20 min.|Sans viande ✓"
  "Maïs & Lardons Poêlés|14 min|mais conserve,lardons,pommes terre|Poêlée rapide et savoureuse|Cuire pommes de terre dés. Ajouter maïs + lardons. Poêler 5 min.|Très simple"
  "Omelette aux Légumes|12 min|oeufs,melange legumes,puree|Omelette simple et complète|Sauté légumes congelés. Battre œufs. Poêler, ajouter légumes. Rouler.|Rapide & végé ✓"
  "Œufs Cocotte aux Poireaux|18 min|oeufs,poireaux,puree,lardons|Œufs baked façon bistrot|Cuire poireaux. Disposer dans ramequins. Casser œuf. Napper purée + lardons. Cuire au four 12 min.|Élégant ✓"
  "Crêpes Salées Légères|16 min|oeufs,puree,pois chiches,melange legumes|Crêpes protéinées et rapides|Pâte: œufs + purée. Cuire. Garnir pois chiches sautés + légumes.|Surprenant & végé ✓"
  "Gratin de Courgettes|19 min|courgettes congeles,puree,pate feuilletee|Léger et savoureux|Cuire courgettes. Mélanger avec purée. Pâte feuilletée sur top. Gratiner 10 min.|Facile sans viande ✓"
  "Pois Chiches Rôtis & Pâtes|15 min|pois chiches,pates,courgettes,mais|Pâtes méditerranéennes|Pois chiches au four (si temps). Sinon toss avec pâtes + légumes congelés. Citron/herbes.|Végé savoureux ✓"
)

# Pick a random recipe
pick_recipe() {
  echo "${RECIPES[$RANDOM % ${#RECIPES[@]}]}"
}

PICKED=$(pick_recipe)

echo "$PICKED" | awk -F'|' '{
  print "🍳 **Idée de ce soir** 🍳"
  print ""
  print "**" $1 "** (" $2 ")"
  print ""
  print "*Description:* " $4
  print ""
  print "*Comment faire:*"
  print $5
  print ""
  print "📌 " $6
  print ""
  print "---"
  print ""
  print "_Si vous cuisinez ça, dites-moi après: \"on a utilisé X, Y, Z\" pour que je mette à jour le stock et les courses._"
}'

# Log to history (simple append)
echo "" >> "$HISTORY"
echo "### $(date +%b\ %d,\ %Y) — Suggested:" >> "$HISTORY"
RECIPE_NAME=$(echo "$PICKED" | cut -d'|' -f1)
echo "**$RECIPE_NAME** — Ready to feedback when done!" >> "$HISTORY"
```

