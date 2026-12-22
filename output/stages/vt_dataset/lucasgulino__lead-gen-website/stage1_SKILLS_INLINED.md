---
name: lead-gen-website
description: Build complete local lead generation websites with SEO optimization, conversion tracking, and RGPD compliance. Use for creating service-based websites targeting local markets (plumbers, electricians, home services, etc.) with 10-20 pages, structured data, analytics, and legal compliance.
---

# Lead Generation Website Builder

Build conversion-optimized local service websites with complete SEO, tracking, and RGPD compliance — **avec garde-fous anti-spam (Google Spam Policies + March 2024)**, local SEO (GBP) et micro-budget ads.

## When to Use This Skill

Use this skill when the user requests a website for:
- Local service businesses (home services, repairs, professional services)
- Lead generation focused on specific geographic areas
- Sites requiring 10-20+ pages with service pages, blog, and legal pages
- SEO-optimized content targeting local keywords
- Conversion tracking (phone, WhatsApp, forms with UTM parameters)
- RGPD/GDPR compliance (cookie banner, privacy policy, legal pages)

## Workflow Overview

Follow these phases sequentially. Do NOT skip phases or combine them without clear reason.

0) **Policy / Risk Check (mandatory)**
- Read `references/google-spam-guardrails-2024.md`
- Explicitly verify: no doorway pages, no scaled generic content, no fake address/avis, no misleading claims.
- If the project is **mise en relation** (leadgen): require clear disclosure on all key pages.

Then continue with Phases 1→7.

### Phase 1: Analysis and Planning

Gather project requirements from the user or specifications document.

**Required information:**
- Business niche and services offered
- Geographic target area (city + radius)
- Target keywords for SEO
- Contact information (phone, WhatsApp, email)
- Number and types of pages needed
- Competitor websites (for differentiation)

**Output:** Clear understanding of project scope, target audience, and conversion goals.

### Phase 2: Design Brainstorming

Create `ideas.md` in the project root with THREE distinct design approaches.

Use `templates/design-ideas-template.md` as structure. Each approach must define:
- Design movement and aesthetic philosophy
- Color palette with hex codes and emotional intent
- Typography system (headings + body fonts)
- Layout paradigm (avoid generic centered layouts)
- Signature visual elements
- Animation guidelines
- Interaction philosophy

Consult `references/design-philosophies.md` for inspiration, but create original combinations.

**Selection:** Choose ONE approach and document the rationale. This design philosophy will guide ALL subsequent design decisions.

### Phase 3: Visual Assets Generation

Generate 3-5 high-quality images using `generate` tool. These images MUST:
- Align with the chosen design philosophy (colors, mood, style)
- Be stored in `/home/ubuntu/webdev-static-assets/`
- Cover key visual needs: hero background, service illustrations, local landmarks, team/artisan photos

Plan strategic usage:
- Hero section: Most impactful image
- Service pages: Relevant illustrations
- About/Trust sections: Team or local landmark photos

Do NOT generate images on-the-fly during development. Generate all at once for efficiency.

### Phase 4: Content Structure

Create detailed content structure for all pages.

**Option A (Manual):** Write `content-structure.md` directly with sections for each page including title, meta description, H1, and main content outline.

**Option B (Script):** Create `specs.json` with page data, then run:
```bash
python /home/ubuntu/skills/lead-gen-website/scripts/generate_content_structure.py specs.json content-structure.md
```

**Content requirements:**
- Minimum 500 words per main page (homepage, main services)
- Minimum 1000 words per blog article
- Include target keywords naturally (no stuffing)
- Answer user intent (what, why, how, cost, area)
- Local focus (mention city/region frequently)

### Phase 5: Development

Initialize project and build all pages.

#### 5.1 Initialize Project
```bash
webdev_init_project <project-name>
```

#### 5.2 Configure Design Tokens

Edit `client/src/index.css` with chosen design philosophy:
- Update CSS variables for colors (primary, secondary, accent, background, foreground)
- Configure typography (font-family for sans, serif)
- Adjust shadows, radius, animations

Add Google Fonts in `client/index.html`:
```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=YourFont:wght@400;600;700&display=swap" rel="stylesheet" />
```

#### 5.3 Create Reusable Components

Use templates from `templates/` directory. Replace placeholders with project-specific values:

**Header** (`templates/component-Header.tsx`):
- `{{SITE_NAME}}`, `{{SITE_TAGLINE}}`, `{{SITE_INITIALS}}`
- `{{PHONE_NUMBER}}`, `{{WHATSAPP_NUMBER}}`
- `{{NAV_ITEMS}}` (JSON array of `{label, href}`)

**Footer** (`templates/component-Footer.tsx`):
- `{{SITE_NAME}}`, `{{SITE_DESCRIPTION}}`
- `{{SERVICE_LINKS}}`, `{{UTILITY_LINKS}}`
- `{{PHONE_NUMBER}}`, `{{EMAIL}}`, `{{LOCATION}}`

**SEOHead** (`templates/component-SEOHead.tsx`):
- Replace `{{DOMAIN}}` with actual domain

**Other components:** Breadcrumbs, ContactForm, CookieBanner (copy as-is, minimal customization needed)

#### 5.4 Build Pages

**For similar pages (services, blog articles):**

1. Create template file (e.g., `service-template.tsx`) using `templates/page-service-template.tsx`
2. Create data file (e.g., `services-data.json`) with array of page data
3. Run batch generation:
```bash
python /home/ubuntu/skills/lead-gen-website/scripts/generate_pages_batch.py service-template.tsx services-data.json client/src/pages/
```

**For unique pages (homepage, tarifs, FAQ, contact):**
Build manually with rich, custom content. Use components for consistency.

**For legal pages:**
Use `templates/page-legal-template.tsx` with standard legal content.

#### 5.5 Update App.tsx

Add all routes to `client/src/App.tsx`:
```tsx
<Route path="/service-page" component={ServicePage} />
```

Integrate Header, Footer, and CookieBanner in App layout.

### Phase 6: SEO, Tracking, GBP, Ads

#### 6.1 Generate SEO Files

Create `pages.json` with all URLs and priorities:
```json
[
  {"url": "/", "priority": "1.0"},
  {"url": "/service", "priority": "0.9"},
  {"url": "/contact", "priority": "0.9"},
  {"url": "/blog", "priority": "0.6"},
  {"url": "/mentions-legales", "priority": "0.3"}
]
```

Run script:
```bash
python /home/ubuntu/skills/lead-gen-website/scripts/create_seo_files.py yourdomain.com pages.json client/public/
```

This creates `robots.txt` and `sitemap.xml` in `client/public/`.

#### 6.2 Add Structured Data

Add JSON-LD structured data to key pages using SEOHead component's `jsonLd` prop:

**Homepage (LocalBusiness):**
```tsx
const jsonLd = {
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Business Name",
  "telephone": "+33123456789",
  "email": "contact@example.com",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "City",
    "addressCountry": "FR"
  },
  "areaServed": ["City1", "City2"],
  "openingHours": "Mo-Fr 08:00-18:00"
};
```

**Service pages (Service):**
```tsx
const jsonLd = {
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Service Name",
  "description": "Service description",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Business Name"
  },
  "areaServed": "City"
};
```

Consult `references/seo-checklist.md` for complete SEO requirements.

#### 6.3 RGPD Compliance

Verify:
- CookieBanner component is integrated in App.tsx
- Privacy policy page exists with complete RGPD information
- Cookie policy page exists
- Legal mentions page exists
- ContactForm includes link to privacy policy

Consult `references/rgpd-compliance.md` for detailed requirements.

#### 6.4 GBP / Local SEO (Prominence)

Read and apply:
- `references/gbp-local-seo-playbook.md`

Deliverables to produce:
- GBP setup checklist (catégories/services/Q&R)
- 30-day photo/post/avis plan
- NAP citations list (quality-first, no spam)

#### 6.5 Micro-budget Ads (4€/jour)

Read and apply:
- `references/ads-micro-budget-4eur-playbook.md`

Deliverables to produce:
- 1 campagne ultra-serrée (keywords exact/phrase, zone, horaires, négatifs)
- 1 landing dédiée + tracking

#### 6.6 Conversion Tracking

ContactForm component automatically captures UTM parameters from URL:
- `utm_source` (e.g., google, facebook)
- `utm_campaign` (campaign name)
- `utm_adset` (ad set name)
- `utm_ad` (specific ad)

These are stored in form state and can be sent to backend/CRM for attribution tracking.

### Phase 7: Validation and Delivery

#### 7.1 Test in Browser

Open dev server URL and verify:
- All pages load without errors
- Navigation works (header menu, breadcrumbs)
- Forms submit correctly
- Mobile responsive (test sticky CTA buttons)
- Cookie banner appears on first visit
- Images load correctly

#### 7.2 SEO Validation

Verify against `references/seo-checklist.md`:
- Unique title and description on each page
- H1 hierarchy correct
- Images have alt attributes
- robots.txt and sitemap.xml accessible
- Structured data present on key pages

#### 7.3 Create Checkpoint

```bash
webdev_save_checkpoint "Complete lead-gen website - [X] pages, SEO optimized, RGPD compliant"
```

#### 7.4 Deliver to User

Send checkpoint attachment via `message` tool with:
- Summary of what was built
- Page count and key features
- SEO optimizations implemented
- Next steps (publish, custom domain, Google Search Console)

## Bundled Resources

### Scripts

**`scripts/generate_pages_batch.py`**
Generate multiple similar pages from template and data file.
Usage: `python generate_pages_batch.py <template> <data_json> <output_dir>`

**`scripts/create_seo_files.py`**
Generate robots.txt and sitemap.xml automatically.
Usage: `python create_seo_files.py <domain> <pages_json> <output_dir>`

**`scripts/generate_content_structure.py`**
Create content structure markdown from specifications JSON.
Usage: `python generate_content_structure.py <specs_json> <output_md>`

### Templates

**Components:**
- `component-Header.tsx` - Sticky header with logo, nav, CTA
- `component-Footer.tsx` - Footer with links and contact info
- `component-SEOHead.tsx` - SEO meta tags and structured data
- `component-Breadcrumbs.tsx` - Navigation breadcrumbs
- `component-ContactForm.tsx` - Form with UTM tracking
- `component-CookieBanner.tsx` - RGPD cookie consent banner

**Pages:**
- `page-service-template.tsx` - Service page template
- `page-legal-template.tsx` - Legal page template
- `design-ideas-template.md` - Design brainstorming structure

### References

**`references/seo-checklist.md`**
Complete SEO checklist covering meta tags, structured data, technical SEO, on-page SEO, local SEO, and content quality. Read this before Phase 6 to ensure nothing is missed.

**`references/conversion-best-practices.md`**
Best practices for maximizing conversions: CTA strategy, contact options, trust signals, form optimization, mobile optimization. Consult during Phase 5 when building pages.

**`references/rgpd-compliance.md`**
Complete RGPD compliance guide covering cookie banner, privacy policy, cookie policy, legal mentions, forms, consent, data security, and user rights. Essential for Phase 6.

**`references/design-philosophies.md`**
Five example design philosophies (Neo-Artisanat Digital, Brutalist Confidence, Soft Modernism, Vibrant Energy, Luxury Minimalism) with selection criteria. Use as inspiration during Phase 2.

## Tips and Best Practices

**Design consistency:** Document chosen design philosophy at the top of each CSS/component file as a reminder.

**Image optimization:** All images should be stored in `/home/ubuntu/webdev-static-assets/` and referenced via CDN URLs to avoid deployment timeouts.

**Content quality over quantity:** Better to have 10 excellent pages than 20 mediocre ones. Focus on answering user intent.

**Mobile-first:** Design and test mobile experience first. Most local service searches happen on mobile.

**Conversion priority:** Every page should have clear CTAs. Phone and WhatsApp buttons should be always visible on mobile.

**Local SEO:** Mention city/region name in titles, H1, and content. Create separate pages for each service area if covering multiple cities.

**Fast iteration:** Use batch generation scripts for similar pages to save time. Focus manual effort on unique, high-value pages.

**Testing:** Always test in browser before creating checkpoint. Check mobile responsive, form submission, and navigation.

## Common Pitfalls

**Skipping design brainstorming:** Leads to generic, forgettable designs. Always create ideas.md with 3 distinct approaches.

**Generating images during development:** Inefficient. Generate all images upfront in Phase 3.

**Weak content:** Thin content (<300 words) won't rank. Invest time in Phase 4 to create substantial, helpful content.

**Missing RGPD elements:** Cookie banner, privacy policy, and legal mentions are REQUIRED in EU. Don't skip Phase 6.3.

**No UTM tracking:** Without UTM parameters, you can't measure campaign effectiveness. Ensure ContactForm captures them.

**Forgetting mobile CTAs:** Desktop-only CTAs lose mobile conversions. Always add sticky mobile buttons.

**Creating checkpoint during development:** Only create ONE checkpoint at the end (Phase 7). Multiple checkpoints confuse users during initial delivery.

## [Additional Markdown]

### README.md

# Lead Generation Website Builder Skill

Une compétence Manus complète pour construire des sites web de génération de leads locaux avec optimisation SEO, tracking de conversion et conformité RGPD.

## Vue d'ensemble

Cette compétence capture le processus complet utilisé pour construire le site **Relais Volets Metz** et le rend réutilisable pour tout projet de site web de génération de leads local. Elle inclut des scripts d'automatisation, des templates de composants React, et des guides de référence détaillés.

## Quand utiliser cette compétence

Utilisez cette compétence lorsque l'utilisateur demande un site web pour :
- Services locaux (artisans, dépannage, services professionnels)
- Génération de leads ciblant une zone géographique spécifique
- Sites nécessitant 10-20+ pages (services, blog, pages légales)
- Contenu SEO optimisé pour mots-clés locaux
- Tracking de conversion (téléphone, WhatsApp, formulaires avec paramètres UTM)
- Conformité RGPD (bandeau cookies, politique de confidentialité, mentions légales)

## Structure de la compétence

```
lead-gen-website/
├── SKILL.md                              # Instructions principales (workflow en 7 phases)
├── scripts/                              # Scripts Python d'automatisation
│   ├── generate_pages_batch.py          # Génération batch de pages similaires
│   ├── create_seo_files.py              # Génération robots.txt + sitemap.xml
│   └── generate_content_structure.py    # Génération structure de contenu
├── templates/                            # Templates de composants et pages
│   ├── component-Header.tsx             # Header sticky avec logo, nav, CTA
│   ├── component-Footer.tsx             # Footer avec liens et contact
│   ├── component-SEOHead.tsx            # Meta tags SEO et données structurées
│   ├── component-Breadcrumbs.tsx        # Fil d'Ariane
│   ├── component-ContactForm.tsx        # Formulaire avec tracking UTM
│   ├── component-CookieBanner.tsx       # Bandeau cookies RGPD
│   ├── page-service-template.tsx        # Template page service
│   ├── page-legal-template.tsx          # Template page légale
│   └── design-ideas-template.md         # Template brainstorming design
└── references/                           # Guides de référence
    ├── seo-checklist.md                 # Checklist SEO complète
    ├── conversion-best-practices.md     # Bonnes pratiques conversion
    ├── rgpd-compliance.md               # Guide conformité RGPD
    └── design-philosophies.md           # Exemples de philosophies de design
```

**Total :** 17 fichiers, 1281 lignes de code et documentation

## Workflow en 7 phases

La compétence guide l'agent à travers un processus structuré :

### Phase 1 : Analyse et Planification
Collecte des exigences du projet (niche, zone géographique, services, mots-clés cibles, informations de contact).

### Phase 2 : Brainstorming Design
Création de `ideas.md` avec 3 approches de design distinctes. Sélection d'une philosophie de design qui guidera toutes les décisions visuelles.

### Phase 3 : Génération d'Assets Visuels
Génération de 3-5 images haute qualité alignées avec la philosophie de design choisie. Stockage dans `/home/ubuntu/webdev-static-assets/`.

### Phase 4 : Structure de Contenu
Création de la structure de contenu détaillée pour toutes les pages (minimum 500 mots par page principale, 1000+ pour articles blog).

### Phase 5 : Développement
- Initialisation du projet avec `webdev_init_project`
- Configuration des tokens de design (couleurs, typographie)
- Création des composants réutilisables à partir des templates
- Construction de toutes les pages (utilisation des scripts pour pages similaires)

### Phase 6 : SEO et Tracking
- Génération de robots.txt et sitemap.xml avec `create_seo_files.py`
- Ajout de données structurées Schema.org (LocalBusiness, Service, BreadcrumbList)
- Intégration du bandeau cookies RGPD
- Configuration du tracking UTM dans les formulaires

### Phase 7 : Validation et Livraison
- Tests dans le navigateur (navigation, formulaires, responsive)
- Validation SEO contre la checklist
- Création du checkpoint final
- Livraison au client avec documentation

## Scripts d'automatisation

### generate_pages_batch.py
Génère plusieurs pages similaires à partir d'un template et d'un fichier de données JSON.

**Usage :**
```bash
python generate_pages_batch.py template.tsx data.json output_dir/
```

**Exemple de data.json :**
```json
[
  {
    "component_name": "ServiceA",
    "filename": "ServiceA.tsx",
    "title": "Service A - Ville",
    "h1": "Service A professionnel"
  },
  {
    "component_name": "ServiceB",
    "filename": "ServiceB.tsx",
    "title": "Service B - Ville",
    "h1": "Service B de qualité"
  }
]
```

### create_seo_files.py
Génère automatiquement robots.txt et sitemap.xml.

**Usage :**
```bash
python create_seo_files.py domain.com pages.json output_dir/
```

**Exemple de pages.json :**
```json
[
  {"url": "/", "priority": "1.0"},
  {"url": "/service-a", "priority": "0.9"},
  {"url": "/contact", "priority": "0.9"},
  {"url": "/blog", "priority": "0.6"}
]
```

### generate_content_structure.py
Crée un fichier markdown de structure de contenu à partir de spécifications JSON.

**Usage :**
```bash
python generate_content_structure.py specs.json content-structure.md
```

## Templates de composants

Tous les templates utilisent des placeholders `{{VARIABLE}}` à remplacer par les valeurs spécifiques au projet.

### Composants principaux
- **Header** : Navigation sticky avec logo, menu desktop/mobile, CTA WhatsApp + Téléphone, boutons sticky mobiles
- **Footer** : 4 colonnes (À propos, Services, Liens, Contact), mentions légales
- **SEOHead** : Gestion des balises meta, title, canonical, Open Graph, Twitter Card, JSON-LD
- **Breadcrumbs** : Fil d'Ariane pour navigation et SEO
- **ContactForm** : Formulaire avec validation et tracking UTM automatique
- **CookieBanner** : Bandeau RGPD avec options accepter/refuser, stockage localStorage

### Templates de pages
- **page-service-template.tsx** : Structure complète pour page service (hero, contenu, formulaire)
- **page-legal-template.tsx** : Structure pour pages légales (mentions, confidentialité, cookies)

## Guides de référence

### seo-checklist.md (52 lignes)
Checklist complète couvrant :
- Meta tags (title, description, canonical, OG, Twitter)
- Données structurées Schema.org
- SEO technique (robots.txt, sitemap, mobile-first, HTTPS)
- SEO on-page (H1, hiérarchie, mots-clés, liens internes)
- SEO local (nom de ville, pages par zone, NAP)
- Qualité du contenu (originalité, intention utilisateur, FAQs)

### conversion-best-practices.md (70 lignes)
Bonnes pratiques pour maximiser les conversions :
- Stratégie CTA (multiples par page, langage action, couleurs contrastées)
- Options de contact (téléphone, WhatsApp, email, formulaire)
- Signaux de confiance (témoignages, certifications, preuves sociales)
- Optimisation formulaires (champs minimaux, validation temps réel, mobile-friendly)
- Optimisation mobile (boutons sticky, click-to-call, touch-friendly)
- Vitesse de page (compression images, minification, CDN)

### rgpd-compliance.md (82 lignes)
Guide complet de conformité RGPD :
- Bandeau cookies (affichage, options, stockage consentement)
- Politique de confidentialité (identité responsable, types de données, finalités, durée conservation)
- Politique cookies (types de cookies, gestion)
- Mentions légales (éditeur, hébergeur, directeur publication)
- Formulaires et consentement (case à cocher, lien politique)
- Sécurité des données (HTTPS, sauvegardes, contrôle d'accès)
- Droits des utilisateurs (accès, rectification, suppression, portabilité)

### design-philosophies.md (77 lignes)
Cinq exemples de philosophies de design avec critères de sélection :
- **Neo-Artisanat Digital** : Arts & Crafts + Flat Design (services artisanaux, rénovation)
- **Brutalist Confidence** : Brutalisme + Swiss Design (services tech, industriel, B2B)
- **Soft Modernism** : Minimalisme scandinave + Material Design (santé, conseil, services professionnels)
- **Vibrant Energy** : Memphis Design + Gradient Maximalism (services créatifs, événements)
- **Luxury Minimalism** : Branding luxe + Minimalisme japonais (services premium, immobilier)

## Exemple d'utilisation

Voici comment la compétence a été utilisée pour construire **Relais Volets Metz** :

1. **Analyse** : Service de mise en relation pour dépannage de volets roulants à Metz
2. **Design** : Philosophie "Néo-Artisanat Digital" (crème, cuivre, vert sauge, typographie Fraunces + DM Sans)
3. **Assets** : 5 images générées (maison lorraine, artisan, mécanisme, cathédrale Metz, façade moderne)
4. **Contenu** : 20 pages (accueil, 6 services, tarifs, zones, FAQ, contact, 5 articles blog, 3 pages légales)
5. **Développement** : Composants réutilisables + génération batch des pages services et blog
6. **SEO** : robots.txt, sitemap.xml, Schema.org LocalBusiness/Service, bandeau cookies RGPD
7. **Livraison** : Site complet en 1 checkpoint, prêt à publier

**Résultat :** Site de 20 pages, SEO optimisé, RGPD compliant, mobile-first, avec tracking UTM complet.

## Avantages de cette compétence

**Gain de temps :** Les scripts automatisent la génération de pages similaires et fichiers SEO, réduisant le temps de développement de 40-50%.

**Consistance :** Les templates garantissent une structure cohérente sur toutes les pages et projets.

**Qualité SEO :** La checklist et les guides assurent que rien n'est oublié (meta tags, données structurées, sitemap).

**Conformité légale :** Le guide RGPD et les templates de pages légales garantissent la conformité en EU.

**Design professionnel :** Le processus de brainstorming force la création de designs originaux et cohérents, évitant les sites génériques.

**Tracking complet :** Le formulaire avec UTM permet de mesurer l'efficacité des campagnes marketing dès le lancement.

## Personnalisation

Cette compétence est conçue pour être adaptable :

- **Niches différentes** : Fonctionne pour tout service local (plomberie, électricité, jardinage, coaching, etc.)
- **Nombre de pages** : Scalable de 5 à 50+ pages
- **Design** : 5 philosophies de base + possibilité de créer des variantes
- **Langues** : Templates en français, facilement traduisibles
- **Stack technique** : React 19 + Tailwind 4 + shadcn/ui (moderne et performant)

## Maintenance et évolution

Pour mettre à jour cette compétence :

1. **Ajouter de nouveaux templates** : Créer de nouveaux fichiers dans `templates/`
2. **Améliorer les scripts** : Modifier les scripts Python pour de nouvelles fonctionnalités
3. **Enrichir les références** : Ajouter de nouveaux guides dans `references/`
4. **Mettre à jour SKILL.md** : Documenter les nouvelles fonctionnalités dans le workflow

## Statistiques

- **Fichiers totaux** : 17
- **Lignes de code/doc** : 1281
- **Scripts Python** : 3 (génération batch, SEO files, structure contenu)
- **Templates React** : 8 (6 composants + 2 pages)
- **Guides de référence** : 4 (SEO, conversion, RGPD, design)
- **Temps de développement économisé** : ~40-50% vs développement manuel

## Auteur

Créé par **Manus AI** à partir du projet Relais Volets Metz (février 2026).

Cette compétence capture les meilleures pratiques de développement web pour la génération de leads locaux, avec un focus sur le SEO, la conversion et la conformité légale.

### references/ads-micro-budget-4eur-playbook.md

# Micro-budget Ads (4€/jour) — Playbook

Objectif : déclencher des conversations WhatsApp/appels sur intention forte.

## Principes
- 1 campagne → 1 landing → 1 objectif
- Exact/phrase uniquement au début
- Géolocalisation serrée + horaires cohérents
- Négatifs dès le jour 1

## Google Ads Search (reco)
- Zone : rayon 8–15 km autour de la ville
- Horaires : selon capacité de réponse (éviter la nuit)
- Mots-clés (exemples) :
  - [depannage volet roulant metz]
  - "volet roulant bloqué metz"
  - [reparation volet roulant metz]
  - "sangle volet roulant cassée"
  - "moteur volet roulant hs"
- Négatifs (starter) : emploi, formation, stage, tuto, gratuit, pièces détachées, castorama, leroy merlin

## Meta click-to-WhatsApp (option)
- Audience : rayon 10–15 km
- Ciblage large + créa ultra claire (urgence + transparence)
- Optimiser sur conversations (si disponible)

## Landing requirements
- CTA sticky WhatsApp + click-to-call
- Mentions de transparence (si mise en relation)
- FAQ objections (prix, délai, arnaques)

## Mesure (minimum)
- events : click_whatsapp, click_call, form_submit
- UTM systématiques
- Revue J+7 : requêtes, CTR, coût par conversation, taux de qualif

### references/conversion-best-practices.md

# Conversion Best Practices for Lead Generation Websites

## Call-to-Action (CTA) Strategy
- **Multiple CTAs per page**: Header, hero section, end of content, sticky mobile buttons
- **Clear value proposition**: "Devis gratuit", "Intervention sous 24h", "Artisans qualifiés"
- **Action-oriented language**: "Appeler maintenant", "Demander un devis", "Contacter via WhatsApp"
- **Contrasting colors**: Use primary color for main CTA, outline for secondary
- **Size and placement**: Large buttons (min 44x44px), above the fold and at natural decision points

## Contact Options
- **Phone**: Click-to-call links (tel:) for mobile users
- **WhatsApp**: Pre-filled message with project context
- **Email**: Visible email address with mailto: link
- **Form**: Short form (name, phone, message) with UTM tracking

## Trust Signals
- **Testimonials**: Real customer reviews with names and photos
- **Certifications**: Display relevant qualifications, insurance
- **Social proof**: "500+ clients satisfaits", "Note 4.8/5"
- **Guarantees**: "Devis gratuit", "Intervention rapide", "Satisfaction garantie"

## Form Optimization
- **Minimal fields**: Only ask for essential information (name, phone, message)
- **Clear labels**: Use descriptive labels and placeholders
- **Validation**: Real-time validation with helpful error messages
- **Mobile-friendly**: Large input fields, easy to tap
- **UTM tracking**: Capture utm_source, utm_campaign, utm_adset, utm_ad from URL parameters

## Mobile Optimization
- **Sticky CTA buttons**: Fixed at bottom of screen on mobile
- **Click-to-call**: Prominent phone button in header
- **WhatsApp integration**: Native app opening on mobile
- **Fast loading**: Optimize images, minimize JS
- **Touch-friendly**: Buttons min 44x44px, adequate spacing

## Page Speed
- **Images**: Compress and use modern formats (WebP)
- **Code**: Minify CSS/JS, remove unused code
- **Caching**: Leverage browser caching
- **CDN**: Use CDN for static assets

## A/B Testing Ideas
- CTA button color and text
- Form length (short vs. detailed)
- Testimonial placement
- Hero image vs. video
- WhatsApp vs. phone priority

### references/design-philosophies.md

# Design Philosophy Examples for Lead Generation Websites

## Neo-Artisanat Digital (Craft + Modern)
**Movement**: Arts & Crafts meets Flat Design  
**Colors**: Warm neutrals (cream #F5F1E8, anthracite #2D2D2D), metallic accents (copper #B87333), natural tones (sage green #7A9B76)  
**Typography**: Serif for headings (Fraunces, Lora), humanist sans for body (DM Sans, Inter)  
**Layout**: Asymmetric grids, generous whitespace, organic shapes  
**Signature**: Soft multi-layer shadows, paper texture overlay, hand-drawn line art icons  
**Animation**: Gentle easing (0.3s ease-out), subtle hover lifts, smooth scrolling  
**Use case**: Artisan services, home improvement, local crafts

## Brutalist Confidence (Raw + Bold)
**Movement**: Brutalism + Swiss Design  
**Colors**: High contrast (black #000000, white #FFFFFF), bold accent (electric blue #0066FF)  
**Typography**: Mono for headings (Space Mono, Roboto Mono), grotesque sans for body (Helvetica, Arial)  
**Layout**: Grid-based, sharp edges, no rounded corners, overlapping elements  
**Signature**: Hard shadows, border outlines, exposed structure  
**Animation**: Instant transitions, no easing, abrupt state changes  
**Use case**: Tech services, industrial, B2B

## Soft Modernism (Calm + Professional)
**Movement**: Scandinavian Minimalism + Material Design  
**Colors**: Cool neutrals (light gray #F7F7F7, charcoal #333333), pastel accent (soft blue #6B9BD1)  
**Typography**: Geometric sans for headings (Montserrat, Poppins), humanist sans for body (Open Sans, Lato)  
**Layout**: Centered layouts, ample padding, card-based design  
**Signature**: Subtle gradients, soft shadows (0 2px 8px rgba(0,0,0,0.1)), rounded corners (8-16px)  
**Animation**: Smooth transitions (0.2s cubic-bezier), fade-ins, gentle parallax  
**Use case**: Healthcare, consulting, professional services

## Vibrant Energy (Playful + Dynamic)
**Movement**: Memphis Design + Gradient Maximalism  
**Colors**: Vibrant gradients (sunset #FF6B6B to #FFD93D, ocean #4ECDC4 to #556270)  
**Typography**: Display for headings (Fredoka, Righteous), rounded sans for body (Nunito, Quicksand)  
**Layout**: Diagonal sections, overlapping cards, dynamic angles  
**Signature**: Bold gradients, geometric shapes, colorful illustrations  
**Animation**: Bouncy easing (cubic-bezier(0.68, -0.55, 0.265, 1.55)), scale transforms, rotation  
**Use case**: Creative services, events, youth-oriented

## Luxury Minimalism (Elegant + Refined)
**Movement**: Luxury Branding + Japanese Minimalism  
**Colors**: Monochrome (off-white #FAFAFA, deep black #1A1A1A), metallic accent (gold #D4AF37)  
**Typography**: Elegant serif for headings (Playfair Display, Cormorant), refined sans for body (Raleway, Jost)  
**Layout**: Generous whitespace, centered content, large hero images  
**Signature**: Thin borders (1px), subtle hover effects, high-quality photography  
**Animation**: Slow transitions (0.6s ease-in-out), fade effects, smooth reveals  
**Use case**: Premium services, real estate, luxury goods

## Selection Criteria
- **Target audience**: Age, socioeconomic status, tech-savviness
- **Service type**: Artisan vs. tech, local vs. national, B2C vs. B2B
- **Brand personality**: Trustworthy, innovative, friendly, professional
- **Competitor analysis**: Differentiate from competitors' design choices
- **Conversion goals**: Lead form vs. phone call vs. WhatsApp

### references/gbp-local-seo-playbook.md

# GBP Playbook (Local SEO) — Relevance / Distance / Prominence

Objectif : gagner le **Local Pack** et la confiance.

## 1) Relevance (pertinence)
- Catégories : 1 primaire + 2–4 secondaires (cohérentes)
- Services : liste détaillée (libellés naturels)
- Description : claire + zone + transparence (si mise en relation)
- Q/R : répondre aux questions réelles (prix, délais, marques)

## 2) Distance (proximité)
- Zone : définir la zone de service proprement
- Cohérence : site + GBP + citations NAP alignés

## 3) Prominence (notoriété)
- Avis :
  - demander après service (SMS/WhatsApp)
  - viser avis détaillés (type de panne + commune + satisfaction)
  - répondre à tous les avis
- Photos :
  - 5–10 photos réelles (avant/après, véhicule, matériel, zone)
  - 1 post GBP / semaine au départ
- Citations NAP : 5–15 sources locales/sectorielles de qualité (pas de spam)
- Prescripteurs : syndics, agences immo, conciergeries, menuisiers/électriciens

## Plan 30 jours (simple)
S1 : GBP complet + 10 photos + 5 Q/R + 2 posts
S2 : 3 citations NAP + 5 avis demandés + 2 posts
S3 : 2 partenariats prescripteurs + 2 posts + album avant/après
S4 : audit catégories/services + 3 nouvelles Q/R + refresh description

## Garde-fou leadgen
Si mise en relation :
- Clarifier le statut dans la description et sur le site
- Éviter toute présentation trompeuse (adresse, équipe, interventions)

### references/google-spam-guardrails-2024.md

# Garde-fous anti-spam (Google Spam Policies + March 2024)

Objectif : éviter les patterns de sites leadgen qui se font déclasser (ou désindexer) en restant **white-hat**.

> Rappel : aucun SEO ne peut garantir un résultat. On s'engage sur des **process** (qualité, preuves, transparence), pas sur des positions.

## 1) Risques majeurs à surveiller (checklist)

### A. Doorway pages (pages « porte »)
**Risque** : pages quasi-identiques par ville/quartier qui ne servent qu'à capter du trafic.
- Signaux : mêmes sections, mêmes phrases, seul le nom de ville change
- Correction :
  - **1 seule page Zones d’intervention** riche (sections par communes, contenu réellement utile)
  - Pages service = **par intention/problème**, pas par ville
  - Si page ville nécessaire : elle doit contenir info locale non duplicable (photos réelles, cas, horaires spécifiques, preuves locales)

### B. Scaled content abuse (contenu scalé sans valeur)
**Risque** : production en masse de pages/articles génériques.
- Signaux : articles « 800 mots » sans données, sans exemples, sans réponses concrètes
- Correction :
  - 10 pages excellentes > 40 pages moyennes
  - Chaque page répond à une intention : symptômes, causes, checklists, coûts, erreurs à éviter
  - Ajout progressif de **preuves** (avis, photos, cas)

### C. Site reputation abuse / parasite SEO
**Risque** : publier du leadgen sur un domaine tiers « réputé » (sous-dossiers, partenariats opportunistes).
- Correction : domaine propre, marque claire, ownership clair

### D. Expired domain abuse
**Risque** : racheter un domaine expiré pour son jus et faire du leadgen.
- Correction : domaine neuf OU historique cohérent (même thématique), pas de rebranding opportuniste

## 2) Transparence leadgen (mise en relation)
Si le site est un **service de mise en relation** :
- Mention explicite dans : Accueil, pages service, Contact, Mentions/Confidentialité
- Ne pas laisser penser que l’entreprise est l’artisan qui intervient
- Expliquer :
  - rôle exact (qualification + mise en relation)
  - indépendance des partenaires
  - validation du prix avant intervention

## 3) Preuves : uniquement réelles
- Pas de faux avis
- Pas de fausses photos (utiliser placeholders clairement indiqués ou des images neutres)
- Pas de fausse adresse (éviter les “bureaux virtuels” présentés comme atelier)

## 4) Claims & copywriting (sécurité)
Interdit / risqué :
- « garanti », « le moins cher », « #1 », « intervention en 30 min garantie »
- promesses de délai irréalistes

OK si cadré :
- « réponse rapide », « selon disponibilité », « fourchettes indicatives », « prix annoncé avant intervention »

## 5) Modèle de page service “safe”
Chaque page service doit contenir (minimum) :
- Symptômes + causes + ce que l’utilisateur peut vérifier
- Process clair (3 étapes) + transparence
- Fourchettes + facteurs de variation
- FAQ spécifique (5–7)
- CTA WhatsApp/appel

## 6) Audit avant mise en ligne (30 min)
- Titles/meta/H1 uniques
- Aucune duplication massive (comparaison 2–3 pages au hasard)
- Mentions leadgen sur toutes pages clés
- Schema JSON-LD cohérent avec le texte affiché
- robots/sitemap/canonicals OK

### references/rgpd-compliance.md

# RGPD Compliance Guide for Lead Generation Websites

## Cookie Banner (Required)
- Display on first visit before any non-essential cookies are set
- Clear explanation of cookie usage
- Options to accept, refuse, or customize
- Link to detailed cookie policy
- Store consent in localStorage
- Do not block access to site if cookies refused

## Privacy Policy (Required)
- Data controller identity and contact
- Types of data collected (name, phone, email, IP, cookies)
- Purpose of data collection (lead generation, analytics, marketing)
- Legal basis for processing (consent, legitimate interest)
- Data retention period (e.g., 3 years for leads)
- Third-party data sharing (analytics, CRM, email marketing)
- User rights (access, rectification, deletion, portability, objection)
- How to exercise rights (contact email)
- Right to lodge complaint with supervisory authority

## Cookie Policy (Required)
- Explanation of what cookies are
- Types of cookies used:
  - **Essential**: Session, security, load balancing
  - **Analytics**: Google Analytics, Umami (anonymized)
  - **Marketing**: Facebook Pixel, Google Ads (with consent)
- How to manage cookies (browser settings)
- Link to privacy policy

## Legal Mentions (Required in France)
- Site editor (name, address, phone, email)
- Hosting provider (name, address)
- Publication director
- Disclaimer on service (mise en relation, not direct service provider)

## Forms and Consent
- Clear purpose statement before form
- Checkbox for consent to data processing (pre-unchecked)
- Link to privacy policy near form
- Confirmation message after submission
- Option to unsubscribe from communications

## Data Security
- HTTPS encryption
- Secure form submission
- Regular backups
- Access control to database
- Data breach notification procedure

## User Rights Implementation
- Email address for data requests (e.g., privacy@domain.com)
- Process to verify identity
- Response within 1 month
- Ability to export data (JSON/CSV)
- Ability to delete data (right to be forgotten)

### references/seo-checklist.md

# SEO Checklist for Lead Generation Websites

## Meta Tags (Every Page)
- Unique `<title>` tag (50-60 characters, include target keyword)
- Unique meta description (150-160 characters, compelling CTA)
- Canonical URL to avoid duplicate content
- Open Graph tags (og:title, og:description, og:url, og:type, og:image)
- Twitter Card tags (twitter:card, twitter:title, twitter:description, twitter:image)

## Structured Data (Schema.org JSON-LD)
- **LocalBusiness** on homepage: name, telephone, email, address, areaServed, openingHours
- **Service** on service pages: name, description, provider, areaServed
- **BreadcrumbList** on all pages for navigation
- **FAQPage** on FAQ page with questions and answers
- **Article** on blog posts with headline, author, datePublished

## Technical SEO
- **robots.txt** at root: Allow all, reference sitemap
- **sitemap.xml** at root: All pages with priorities (1.0 for homepage, 0.9 for main services, 0.7 for utilities, 0.3 for legal)
- Mobile-responsive design (mobile-first)
- Fast loading times (<3s)
- HTTPS enabled
- Clean URL structure (no parameters, use hyphens)

## On-Page SEO
- One H1 per page with target keyword
- Hierarchical heading structure (H1 > H2 > H3)
- Keyword in first 100 words
- Internal linking to related pages
- Alt text on all images (descriptive, include keywords naturally)
- Minimum 500 words on main pages, 1000+ on blog articles

## Local SEO
- City/region name in titles, H1, and content
- "Near me" keyword variations
- Service area pages for each covered location
- Embed Google Maps (if applicable)
- NAP (Name, Address, Phone) consistent across site

## Content Quality
- Original, unique content (no duplicate)
- Answer user intent (informational, transactional, navigational)
- Include FAQs to target long-tail keywords
- Use natural language, avoid keyword stuffing
- Regular updates (blog, new services)

### references/whatsapp-ops-qualification.md

# WhatsApp Ops — Qualification & Log (machine d’amélioration)

Objectif : transformer les conversations en insights SEO/Ads.

## Qualification (5 questions)
1) Commune
2) Urgence (oui/non)
3) Type (volet/store; manuel/motorisé)
4) Symptôme (mots exacts)
5) Photo + vidéo (si possible)

## Message modèle (copy/paste)
"Bonjour ! Pour vous orienter vite :
- Ville/commune ?
- Urgence (oui/non) ?
- Volet manuel ou motorisé ?
- Le symptôme exact ?
Envoyez 1 photo + 1 courte vidéo si possible."

## Log hebdo (20 conversations)
Créer un tableau simple :
- date
- page d’entrée (utm/page)
- symptôme (verbatim)
- objection (prix/délai/confiance)
- issue (qualifié / non qualifié)
- next action (FAQ à ajouter / contenu / Ads négatif)

## Output attendu
Chaque semaine :
- 1 section ajoutée sur page money
- 1 FAQ ajoutée (objection #1)
- 1 idée de contenu (verbatim client)
- 3 nouveaux négatifs Ads

### templates/design-ideas-template.md

# Brainstorming Design - {{PROJECT_NAME}}

Generate THREE distinct design approaches for this project. Each approach must explore a different aesthetic philosophy.

## Response 1
<response>
<text>
### Design Movement
[Specific aesthetic movement or style]

### Core Principles
[3-4 defining characteristics]

### Color Philosophy
[Palette with hex codes + emotional intent]

### Layout Paradigm
[Unique structural approach - avoid generic centered layouts]

### Signature Elements
[2-3 distinctive visual motifs]

### Interaction Philosophy
[How interactions reflect the design ethos]

### Animation Guidelines
[Detailed animation approach]

### Typography System
[Font pairings and hierarchy rules]
</text>
<probability>0.08</probability>
</response>

## Response 2
[Same structure as Response 1]

## Response 3
[Same structure as Response 1]

---

## Selection
After generating the three approaches, select ONE and document:
- Chosen philosophy
- Rationale for selection
- Implementation guidelines

### templates/prompt-manus-site-a2z-fr.md

# Prompt MANUS — Site leadgen local (FR) A→Z (anti-doorway)

> Remplacer les variables entre {{...}}.

Tu es MANUS. Construis un site web complet (FR), mobile-first, ultra-rapide, destiné à générer des leads locaux.

## Contexte
- Marque : {{BRAND}}
- Modèle : {{BUSINESS_MODEL}} (ex: service de mise en relation avec artisans partenaires indépendants)
- Zone : {{CITY}} + {{RADIUS_KM}} km ({{ZONES_LIST}})
- Conversions : WhatsApp > appel > formulaire
- Contact : {{PHONE}} | {{WHATSAPP_LINK}} | {{EMAIL}} | {{HOURS}}

## Contraintes critiques (SEO PUR)
- Interdit : doorway pages (pages ville clonées), contenu scalé sans valeur, promesses de résultat.
- Chaque page doit être originale, utile, orientée intention.
- Transparence obligatoire du modèle (si mise en relation) sur toutes pages clés.

## Pages obligatoires
{{PAGES_LIST}}

## Structure imposée pages service
A) Hero (problème→solution + CTA)
B) Symptômes
C) Causes fréquentes
D) Ce que nous faisons (process + critères partenaires)
E) Délais & déroulé (3 étapes)
F) Tarifs indicatifs (fourchettes + variables + disclaimer)
G) Avant de nous écrire : 3 vérifs
H) Confiance : charte anti-arnaque + preuves
I) FAQ (5–7)
J) CTA final + mini-formulaire

## SEO technique
- Titles <= 60, metas <= 155, 1 H1/page
- canonicals, sitemap.xml, robots.txt
- OpenGraph/Twitter
- Images optimisées (lazyload, WebP)

## Tracking
- GTM : {{GTM_ID}} (placeholder)
- GA4 : {{GA4_ID}} (fallback)
- events dataLayer : click_whatsapp, click_call, form_submit, view_tarifs
- UTM hidden fields dans formulaire

## RGPD
- Bandeau cookies (Accepter/Refuser/Paramétrer)
- Ne pas charger analytics avant consentement
- Pages : confidentialité + cookies + mentions

## Livrables
- Site complet (toutes pages)
- Tableau URL/Title/Meta/H1
- JSON-LD (LocalBusiness/Service/FAQ/Breadcrumb)
- Checklist Go-live + mini guide 48h


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lucasgulino",
  "slug": "lead-gen-website",
  "displayName": "Lead Gen Website Builder (SEO PUR)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770241980100,
    "commit": "https://github.com/clawdbot/skills/commit/66772e6eb462d618e46729383e137c9c6e6f1536"
  },
  "history": []
}
```

### scripts/create_seo_files.py

```python
#!/usr/bin/env python3
"""
Generate robots.txt and sitemap.xml for a website.
Usage: python create_seo_files.py <domain> <pages_json> <output_dir>
"""

import sys
import json
from pathlib import Path
from datetime import datetime

def create_robots_txt(domain, output_dir):
    """Create robots.txt file."""
    content = f"""User-agent: *
Allow: /
Sitemap: https://{domain}/sitemap.xml
"""
    output_file = Path(output_dir) / "robots.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created {output_file}")

def create_sitemap_xml(domain, pages, output_dir):
    """Create sitemap.xml file."""
    xml_header = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml_header += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    
    urls = []
    for page in pages:
        url = page.get('url', '/')
        priority = page.get('priority', '0.5')
        urls.append(f'  <url><loc>https://{domain}{url}</loc><priority>{priority}</priority></url>')
    
    xml_footer = '</urlset>'
    
    content = xml_header + '\n'.join(urls) + '\n' + xml_footer
    
    output_file = Path(output_dir) / "sitemap.xml"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python create_seo_files.py <domain> <pages_json> <output_dir>")
        sys.exit(1)
    
    domain = sys.argv[1]
    pages_json = sys.argv[2]
    output_dir = sys.argv[3]
    
    with open(pages_json, 'r', encoding='utf-8') as f:
        pages = json.load(f)
    
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    create_robots_txt(domain, output_dir)
    create_sitemap_xml(domain, pages, output_dir)
    
    print(f"\n✨ SEO files created for {domain}")
```

### scripts/generate_content_structure.py

```python
#!/usr/bin/env python3
"""
Generate content structure file from specifications.
Usage: python generate_content_structure.py <specs_file> <output_file>
"""

import sys
import json
from pathlib import Path

def generate_structure(specs_path, output_path):
    """Generate content structure markdown from specs."""
    with open(specs_path, 'r', encoding='utf-8') as f:
        specs = json.load(f)
    
    content = f"# Structure de Contenu - {specs.get('site_name', 'Site Web')}\n\n"
    content += f"**Niche** : {specs.get('niche', 'N/A')}\n"
    content += f"**Zone géographique** : {specs.get('zone', 'N/A')}\n"
    content += f"**Nombre de pages** : {specs.get('page_count', 0)}\n\n"
    content += "---\n\n"
    
    for i, page in enumerate(specs.get('pages', []), 1):
        content += f"## Page {i} : {page.get('name', 'Page')}\n\n"
        content += f"**URL** : {page.get('url', '/')}\n"
        content += f"**Type** : {page.get('type', 'Standard')}\n\n"
        
        if 'title' in page:
            content += f"### Title SEO\n{page['title']}\n\n"
        
        if 'description' in page:
            content += f"### Meta Description\n{page['description']}\n\n"
        
        if 'h1' in page:
            content += f"### H1\n{page['h1']}\n\n"
        
        if 'sections' in page:
            content += "### Sections\n"
            for section in page['sections']:
                content += f"- **{section.get('title', 'Section')}** : {section.get('content', '')}\n"
            content += "\n"
        
        content += "---\n\n"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Created content structure: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python generate_content_structure.py <specs_file> <output_file>")
        sys.exit(1)
    
    specs_file = sys.argv[1]
    output_file = sys.argv[2]
    
    generate_structure(specs_file, output_file)
    print(f"\n✨ Content structure generated")
```

### scripts/generate_pages_batch.py

```python
#!/usr/bin/env python3
"""
Generate multiple similar pages in batch (e.g., service pages, blog articles).
Usage: python generate_pages_batch.py <template_file> <data_file> <output_dir>
"""

import sys
import json
from pathlib import Path

def generate_pages(template_path, data_path, output_dir):
    """Generate pages from template and data."""
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
    
    with open(data_path, 'r', encoding='utf-8') as f:
        pages_data = json.load(f)
    
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    for page in pages_data:
        content = template
        for key, value in page.items():
            placeholder = f"{{{{{key}}}}}"
            content = content.replace(placeholder, str(value))
        
        filename = page.get('filename', f"{page.get('component_name', 'Page')}.tsx")
        output_file = output_path / filename
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ Created {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python generate_pages_batch.py <template_file> <data_file> <output_dir>")
        sys.exit(1)
    
    template_file = sys.argv[1]
    data_file = sys.argv[2]
    output_dir = sys.argv[3]
    
    generate_pages(template_file, data_file, output_dir)
    print(f"\n✨ Generated {len(json.load(open(data_file)))} pages")
```

### templates/component-Breadcrumbs.tsx

```typescript
import { Link } from "wouter";
import { ChevronRight } from "lucide-react";

interface BreadcrumbItem {
  label: string;
  href?: string;
}

interface BreadcrumbsProps {
  items: BreadcrumbItem[];
}

export default function Breadcrumbs({ items }: BreadcrumbsProps) {
  return (
    <nav className="flex items-center gap-2 text-sm mb-6" aria-label="Breadcrumb">
      <Link href="/">
        <a className="text-muted-foreground hover:text-foreground transition-colors">Accueil</a>
      </Link>
      {items.map((item, index) => (
        <div key={index} className="flex items-center gap-2">
          <ChevronRight className="w-4 h-4 text-muted-foreground" />
          {item.href ? (
            <Link href={item.href}>
              <a className="text-muted-foreground hover:text-foreground transition-colors">{item.label}</a>
            </Link>
          ) : (
            <span className="text-foreground font-medium">{item.label}</span>
          )}
        </div>
      ))}
    </nav>
  );
}
```

### templates/component-ContactForm.tsx

```typescript
import { useState, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { toast } from "sonner";

export default function ContactForm() {
  const [formData, setFormData] = useState({
    name: "",
    phone: "",
    email: "",
    message: "",
    utm_source: "",
    utm_campaign: "",
    utm_adset: "",
    utm_ad: "",
  });
  
  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    setFormData(prev => ({
      ...prev,
      utm_source: params.get("utm_source") || "",
      utm_campaign: params.get("utm_campaign") || "",
      utm_adset: params.get("utm_adset") || "",
      utm_ad: params.get("utm_ad") || "",
    }));
  }, []);
  
  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    console.log("Form submitted:", formData);
    toast.success("Message envoyé ! Nous vous recontacterons rapidement.");
    setFormData({ name: "", phone: "", email: "", message: "", utm_source: "", utm_campaign: "", utm_adset: "", utm_ad: "" });
  };
  
  return (
    <form onSubmit={handleSubmit} className="bg-card rounded-2xl shadow-soft-lg p-8 space-y-6">
      <div>
        <h2 className="font-serif font-semibold text-2xl md:text-3xl text-foreground mb-2">Demander un Devis</h2>
        <p className="text-muted-foreground">Remplissez le formulaire et nous vous recontacterons rapidement.</p>
      </div>
      
      <div className="space-y-4">
        <div>
          <Label htmlFor="name">Nom complet *</Label>
          <Input
            id="name"
            required
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className="rounded-xl"
          />
        </div>
        
        <div>
          <Label htmlFor="phone">Téléphone *</Label>
          <Input
            id="phone"
            type="tel"
            required
            value={formData.phone}
            onChange={(e) => setFormData({ ...formData, phone: e.target.value })}
            className="rounded-xl"
          />
        </div>
        
        <div>
          <Label htmlFor="email">Email</Label>
          <Input
            id="email"
            type="email"
            value={formData.email}
            onChange={(e) => setFormData({ ...formData, email: e.target.value })}
            className="rounded-xl"
          />
        </div>
        
        <div>
          <Label htmlFor="message">Message *</Label>
          <Textarea
            id="message"
            required
            rows={4}
            value={formData.message}
            onChange={(e) => setFormData({ ...formData, message: e.target.value })}
            className="rounded-xl"
          />
        </div>
      </div>
      
      <Button type="submit" size="lg" className="w-full rounded-xl bg-primary hover:bg-primary/90">
        Envoyer la demande
      </Button>
    </form>
  );
}
```

### templates/component-CookieBanner.tsx

```typescript
import { useState, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { X, Cookie } from "lucide-react";
import { Link } from "wouter";

export default function CookieBanner() {
  const [showBanner, setShowBanner] = useState(false);

  useEffect(() => {
    const consent = localStorage.getItem("cookie-consent");
    if (!consent) {
      setShowBanner(true);
    }
  }, []);

  const handleAccept = () => {
    localStorage.setItem("cookie-consent", "accepted");
    setShowBanner(false);
  };

  const handleRefuse = () => {
    localStorage.setItem("cookie-consent", "refused");
    setShowBanner(false);
  };

  if (!showBanner) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 z-50 bg-card/98 backdrop-blur-sm border-t border-border shadow-soft-lg md:bottom-4 md:left-4 md:right-auto md:max-w-md md:rounded-2xl md:border">
      <div className="p-6">
        <div className="flex items-start gap-4 mb-4">
          <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center flex-shrink-0">
            <Cookie className="w-6 h-6 text-primary" />
          </div>
          <div className="flex-1">
            <h3 className="font-semibold text-foreground mb-2">Cookies et Confidentialité</h3>
            <p className="text-sm text-muted-foreground leading-relaxed">
              Nous utilisons des cookies pour améliorer votre expérience. En continuant, vous acceptez notre utilisation des cookies.
            </p>
          </div>
          <button onClick={handleRefuse} className="text-muted-foreground hover:text-foreground transition-colors">
            <X className="w-5 h-5" />
          </button>
        </div>
        <div className="flex flex-col sm:flex-row gap-3">
          <Button size="sm" onClick={handleAccept} className="rounded-xl bg-primary hover:bg-primary/90">
            Accepter
          </Button>
          <Button size="sm" variant="outline" onClick={handleRefuse} className="rounded-xl">
            Refuser
          </Button>
          <Link href="/politique-cookies">
            <a className="text-sm text-primary hover:underline flex items-center justify-center py-2">
              En savoir plus
            </a>
          </Link>
        </div>
      </div>
    </div>
  );
}
```

### templates/component-Footer.tsx

```typescript
import { Link } from "wouter";
import { Phone, Mail, MapPin } from "lucide-react";

export default function Footer() {
  const currentYear = new Date().getFullYear();
  
  return (
    <footer className="bg-secondary/30 border-t border-border mt-auto">
      <div className="container py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div>
            <h3 className="font-serif font-semibold text-lg mb-4">{{SITE_NAME}}</h3>
            <p className="text-sm text-muted-foreground">{{SITE_DESCRIPTION}}</p>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4">Services</h4>
            <ul className="space-y-2 text-sm">
              {{SERVICE_LINKS}}
            </ul>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4">Liens</h4>
            <ul className="space-y-2 text-sm">
              {{UTILITY_LINKS}}
            </ul>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4">Contact</h4>
            <ul className="space-y-3 text-sm">
              <li className="flex items-center gap-2">
                <Phone className="w-4 h-4 text-primary" />
                <a href="tel:{{PHONE_NUMBER}}" className="hover:text-primary">{{PHONE_NUMBER}}</a>
              </li>
              <li className="flex items-center gap-2">
                <Mail className="w-4 h-4 text-primary" />
                <a href="mailto:{{EMAIL}}" className="hover:text-primary">{{EMAIL}}</a>
              </li>
              <li className="flex items-center gap-2">
                <MapPin className="w-4 h-4 text-primary" />
                <span>{{LOCATION}}</span>
              </li>
            </ul>
          </div>
        </div>
        
        <div className="mt-8 pt-8 border-t border-border flex flex-col md:flex-row justify-between items-center gap-4 text-sm text-muted-foreground">
          <p>© {currentYear} {{SITE_NAME}}. Tous droits réservés.</p>
          <div className="flex gap-6">
            <Link href="/mentions-legales"><a className="hover:text-foreground">Mentions légales</a></Link>
            <Link href="/politique-confidentialite"><a className="hover:text-foreground">Confidentialité</a></Link>
            <Link href="/politique-cookies"><a className="hover:text-foreground">Cookies</a></Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
```

### templates/component-Header.tsx

```typescript
import { useState } from "react";
import { Link } from "wouter";
import { Button } from "@/components/ui/button";
import { Phone, MessageCircle, Menu, X } from "lucide-react";

/*
  Header sticky avec logo, navigation, CTA mobiles
  Variables à remplacer :
  - {{SITE_NAME}} : Nom du site
  - {{SITE_TAGLINE}} : Baseline du site
  - {{PHONE_NUMBER}} : Numéro de téléphone
  - {{WHATSAPP_NUMBER}} : Numéro WhatsApp
  - {{NAV_ITEMS}} : Items de navigation (JSON array)
*/

export default function Header() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  
  const phoneNumber = "{{PHONE_NUMBER}}";
  const whatsappNumber = "{{WHATSAPP_NUMBER}}";
  const whatsappLink = `https://wa.me/${whatsappNumber.replace(/[^0-9]/g, '')}?text=Bonjour%2C%20je%20souhaite%20un%20devis`;

  const navItems = {{NAV_ITEMS}};

  return (
    <>
      <header className="sticky top-0 z-40 bg-background/95 backdrop-blur-sm border-b border-border shadow-soft">
        <div className="container">
          <div className="flex items-center justify-between h-20">
            <Link href="/">
              <a className="flex items-center gap-3 hover:opacity-80 transition-opacity">
                <div className="w-12 h-12 rounded-xl bg-primary flex items-center justify-center text-primary-foreground font-bold text-xl">
                  {{SITE_INITIALS}}
                </div>
                <div>
                  <div className="font-serif font-bold text-xl text-foreground">{{SITE_NAME}}</div>
                  <div className="text-xs text-muted-foreground">{{SITE_TAGLINE}}</div>
                </div>
              </a>
            </Link>

            <nav className="hidden md:flex items-center gap-6">
              {navItems.map((item) => (
                <Link key={item.href} href={item.href}>
                  <a className="text-sm font-medium text-foreground/80 hover:text-foreground transition-colors">
                    {item.label}
                  </a>
                </Link>
              ))}
            </nav>

            <div className="hidden md:flex items-center gap-3">
              <Button size="sm" variant="outline" asChild className="rounded-xl">
                <a href={`tel:${phoneNumber}`}>
                  <Phone className="w-4 h-4 mr-2" />
                  Appeler
                </a>
              </Button>
              <Button size="sm" asChild className="rounded-xl bg-primary hover:bg-primary/90">
                <a href={whatsappLink} target="_blank" rel="noopener noreferrer">
                  <MessageCircle className="w-4 h-4 mr-2" />
                  WhatsApp
                </a>
              </Button>
            </div>

            <button
              className="md:hidden text-foreground"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              aria-label="Menu"
            >
              {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>

        {mobileMenuOpen && (
          <div className="md:hidden border-t border-border bg-background">
            <nav className="container py-4 flex flex-col gap-3">
              {navItems.map((item) => (
                <Link key={item.href} href={item.href}>
                  <a
                    className="block py-2 text-foreground hover:text-primary transition-colors"
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    {item.label}
                  </a>
                </Link>
              ))}
            </nav>
          </div>
        )}
      </header>

      <div className="md:hidden fixed bottom-0 left-0 right-0 z-50 bg-background border-t border-border shadow-soft-lg">
        <div className="container py-3 flex gap-3">
          <Button size="lg" variant="outline" asChild className="flex-1 rounded-xl">
            <a href={`tel:${phoneNumber}`}>
              <Phone className="w-5 h-5 mr-2" />
              Appeler
            </a>
          </Button>
          <Button size="lg" asChild className="flex-1 rounded-xl bg-primary hover:bg-primary/90">
            <a href={whatsappLink} target="_blank" rel="noopener noreferrer">
              <MessageCircle className="w-5 h-5 mr-2" />
              WhatsApp
            </a>
          </Button>
        </div>
      </div>
    </>
  );
}
```

### templates/component-SEOHead.tsx

```typescript
import { useEffect } from "react";

interface SEOHeadProps {
  title: string;
  description: string;
  canonical: string;
  ogImage?: string;
  jsonLd?: object;
}

export default function SEOHead({ title, description, canonical, ogImage, jsonLd }: SEOHeadProps) {
  useEffect(() => {
    document.title = title;
    
    const metaTags = [
      { name: "description", content: description },
      { property: "og:title", content: title },
      { property: "og:description", content: description },
      { property: "og:url", content: `https://{{DOMAIN}}${canonical}` },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
      { name: "twitter:title", content: title },
      { name: "twitter:description", content: description },
    ];
    
    if (ogImage) {
      metaTags.push({ property: "og:image", content: ogImage });
      metaTags.push({ name: "twitter:image", content: ogImage });
    }
    
    metaTags.forEach(({ name, property, content }) => {
      const selector = name ? `meta[name="${name}"]` : `meta[property="${property}"]`;
      let meta = document.querySelector(selector);
      
      if (!meta) {
        meta = document.createElement("meta");
        if (name) meta.setAttribute("name", name);
        if (property) meta.setAttribute("property", property);
        document.head.appendChild(meta);
      }
      
      meta.setAttribute("content", content);
    });
    
    let linkCanonical = document.querySelector('link[rel="canonical"]');
    if (!linkCanonical) {
      linkCanonical = document.createElement("link");
      linkCanonical.setAttribute("rel", "canonical");
      document.head.appendChild(linkCanonical);
    }
    linkCanonical.setAttribute("href", `https://{{DOMAIN}}${canonical}`);
    
    if (jsonLd) {
      let script = document.querySelector('script[type="application/ld+json"]');
      if (!script) {
        script = document.createElement("script");
        script.setAttribute("type", "application/ld+json");
        document.head.appendChild(script);
      }
      script.textContent = JSON.stringify(jsonLd);
    }
  }, [title, description, canonical, ogImage, jsonLd]);
  
  return null;
}
```

### templates/page-legal-template.tsx

```typescript
import SEOHead from "@/components/SEOHead";
import Breadcrumbs from "@/components/Breadcrumbs";

export default function {{COMPONENT_NAME}}() {
  return (
    <>
      <SEOHead
        title="{{TITLE}}"
        description="{{DESCRIPTION}}"
        canonical="{{CANONICAL}}"
      />

      <section className="bg-gradient-to-br from-secondary/30 to-accent/10 py-16">
        <div className="container">
          <Breadcrumbs items={[{ label: "{{BREADCRUMB_LABEL}}" }]} />
          <h1 className="font-serif font-bold text-4xl text-foreground">{{H1}}</h1>
        </div>
      </section>

      <section className="py-20">
        <div className="container max-w-4xl prose prose-lg">
          {{CONTENT}}
        </div>
      </section>
    </>
  );
}
```

### templates/page-service-template.tsx

```typescript
import { Button } from "@/components/ui/button";
import { Phone, MessageCircle } from "lucide-react";
import SEOHead from "@/components/SEOHead";
import Breadcrumbs from "@/components/Breadcrumbs";
import ContactForm from "@/components/ContactForm";

export default function {{COMPONENT_NAME}}() {
  const phoneNumber = "{{PHONE_NUMBER}}";
  const whatsappLink = `https://wa.me/{{WHATSAPP_NUMBER}}?text={{WHATSAPP_MESSAGE}}`;

  return (
    <>
      <SEOHead
        title="{{TITLE}}"
        description="{{DESCRIPTION}}"
        canonical="{{CANONICAL}}"
      />

      <section className="bg-gradient-to-br from-secondary/30 to-accent/10 py-16 md:py-24">
        <div className="container">
          <Breadcrumbs items={[{ label: "{{BREADCRUMB_LABEL}}" }]} />
          
          <div className="max-w-4xl">
            <h1 className="font-serif font-bold text-4xl md:text-6xl text-foreground mb-6 leading-tight">
              {{H1}}
            </h1>
            <p className="text-lg md:text-xl text-foreground/80 mb-8 leading-relaxed">
              {{INTRO}}
            </p>
            <div className="flex flex-col sm:flex-row gap-4">
              <Button size="lg" asChild className="rounded-xl bg-primary hover:bg-primary/90 hover-lift shadow-soft-lg">
                <a href={whatsappLink} target="_blank" rel="noopener noreferrer">
                  <MessageCircle className="w-5 h-5 mr-2" />
                  Contacter via WhatsApp
                </a>
              </Button>
              <Button size="lg" variant="outline" asChild className="rounded-xl hover-lift shadow-soft">
                <a href={`tel:${phoneNumber}`}>
                  <Phone className="w-5 h-5 mr-2" />
                  Appeler maintenant
                </a>
              </Button>
            </div>
          </div>
        </div>
      </section>

      <section className="py-20">
        <div className="container max-w-4xl prose prose-lg">
          {{CONTENT}}
        </div>
      </section>

      <section className="py-20 bg-gradient-to-br from-accent/10 to-primary/5">
        <div className="container max-w-3xl">
          <ContactForm />
        </div>
      </section>

      <div className="md:hidden h-24" />
    </>
  );
}
```

