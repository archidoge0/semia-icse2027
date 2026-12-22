# Deploy Kit — Skill de Déploiement Web

Simplifie le déploiement d'apps web sur **Vercel**, **Railway** et **Supabase** via leurs CLIs.

## Quand utiliser ce skill

L'utilisateur demande de déployer une app, créer une base de données, configurer un hébergement, ou gérer des variables d'environnement sur ces plateformes.

## Workflow principal

### 1. Détecter le projet

```bash
python3 skills/deploy-kit/scripts/deploy.py detect <chemin>
```

Retourne : framework, langage, fichiers clés trouvés.

### 2. Vérifier les CLIs disponibles

```bash
python3 skills/deploy-kit/scripts/deploy.py check
```

Si un CLI manque, guide l'installation (voir références).

### 3. Recommander une plateforme

```bash
python3 skills/deploy-kit/scripts/deploy.py recommend <chemin>
```

| Type de projet | Plateforme recommandée |
|---|---|
| Frontend statique / SSR (Next, Astro, Vite, Svelte, Nuxt) | **Vercel** |
| Backend / API (Express, Flask, FastAPI, Django) | **Railway** |
| App full-stack avec BDD | **Railway** + **Supabase** |
| BDD / Auth / Storage / Edge Functions | **Supabase** |

### 4. Déployer

```bash
python3 skills/deploy-kit/scripts/deploy.py deploy <chemin> --platform <vercel|railway|supabase>
```

⚠️ **TOUJOURS demander confirmation avant de déployer.** Le script demande aussi une confirmation interactive.

## Détection de projet — Règles

| Fichier trouvé | Framework détecté |
|---|---|
| `next.config.*` | Next.js |
| `astro.config.*` | Astro |
| `vite.config.*` | Vite |
| `svelte.config.*` | SvelteKit |
| `nuxt.config.*` | Nuxt |
| `remix.config.*` / `app/root.tsx` | Remix |
| `angular.json` | Angular |
| `requirements.txt` / `Pipfile` | Python |
| `manage.py` | Django |
| `package.json` → scripts.start | Node.js app |
| `Dockerfile` | Docker (Railway) |
| `supabase/config.toml` | Supabase project |

## Variables d'environnement

- **Vercel** : `vercel env add NOM_VAR` ou via dashboard
- **Railway** : `railway variables set NOM=VALEUR`
- **Supabase** : secrets via `supabase secrets set NOM=VALEUR`

Toujours vérifier `.env` / `.env.local` pour les vars existantes avant déploiement.

## Domaines custom

- **Vercel** : `vercel domains add mondomaine.com`
- **Railway** : `railway domain` (génère un sous-domaine), custom via dashboard

## Références détaillées

Charger à la demande selon la plateforme :

- `skills/deploy-kit/references/vercel.md` — Vercel CLI complet
- `skills/deploy-kit/references/railway.md` — Railway CLI complet
- `skills/deploy-kit/references/supabase.md` — Supabase CLI complet

## Commandes rapides

| Action | Commande |
|---|---|
| Deploy preview Vercel | `vercel` |
| Deploy prod Vercel | `vercel --prod` |
| Deploy Railway | `railway up` |
| Push DB Supabase | `supabase db push` |
| Deploy edge function | `supabase functions deploy <nom>` |
| Voir les logs | `vercel logs <url>` / `railway logs` |
| Lister les projets | `vercel ls` / `railway list` |

## Règles pour l'agent

1. **Ne jamais déployer sans confirmation explicite** de l'utilisateur
2. Toujours détecter le projet avant de recommander
3. Vérifier que le CLI est installé et authentifié
4. Charger la référence détaillée de la plateforme si besoin de commandes avancées
5. Proposer un déploiement preview avant production
6. Mentionner les coûts potentiels si projet hors free tier

## [Additional Markdown]

### references/railway.md

# Railway CLI — Référence

## Installation

```bash
npm i -g @railway/cli
# ou
brew install railway
# ou
curl -fsSL https://railway.app/install.sh | sh
```

## Authentification

```bash
railway login                   # Login interactif (navigateur)
railway login --browserless     # Login avec code (sans navigateur)
railway whoami                  # Vérifier le compte
railway logout                  # Déconnexion
```

## Initialisation

```bash
railway init                    # Créer un nouveau projet Railway
railway link                    # Lier le dossier à un projet existant
railway status                  # Voir le projet/environnement actuel
```

## Déploiement

```bash
railway up                      # Déployer le dossier courant
railway up --detach             # Déployer sans suivre les logs
railway up -d ./path            # Déployer un dossier spécifique
```

Railway détecte automatiquement :
- **Node.js** : via `package.json`
- **Python** : via `requirements.txt` / `Pipfile` / `pyproject.toml`
- **Go** : via `go.mod`
- **Rust** : via `Cargo.toml`
- **Docker** : via `Dockerfile`
- **Static** : fichiers HTML/CSS/JS

### Nixpacks

Railway utilise [Nixpacks](https://nixpacks.com) pour builder automatiquement. Pas besoin de Dockerfile dans la plupart des cas.

## Variables d'environnement

```bash
railway variables                           # Lister les variables
railway variables set KEY=VALUE             # Définir une variable
railway variables set KEY1=V1 KEY2=V2       # Plusieurs à la fois
railway variables delete KEY                # Supprimer
```

Les variables sont injectées automatiquement au runtime.

## Bases de données

```bash
railway add                     # Menu interactif pour ajouter un service
```

Services disponibles :
- **PostgreSQL** — `railway add -d postgres`
- **MySQL** — `railway add -d mysql`
- **Redis** — `railway add -d redis`
- **MongoDB** — `railway add -d mongo`

Les variables de connexion sont auto-injectées :
- `DATABASE_URL` (Postgres/MySQL)
- `REDIS_URL`
- `MONGO_URL`

## Domaines

```bash
railway domain                  # Générer un domaine *.railway.app
```

Pour un domaine custom :
1. Aller dans le dashboard Railway → Settings → Domains
2. Ajouter le domaine custom
3. Configurer le DNS (CNAME vers le domaine railway fourni)

## Logs et monitoring

```bash
railway logs                    # Voir les logs
railway logs --follow           # Logs en temps réel
railway logs --lines 100        # Dernières 100 lignes
```

## Gestion de projet

```bash
railway list                    # Lister les projets
railway status                  # Projet et environnement courant
railway environment             # Changer d'environnement
railway open                    # Ouvrir le dashboard dans le navigateur
```

## Procfile

Pour spécifier la commande de démarrage (optionnel) :

```
# Procfile
web: node server.js
```

Ou dans `railway.toml` :

```toml
[build]
builder = "nixpacks"

[deploy]
startCommand = "node server.js"
healthcheckPath = "/health"
restartPolicyType = "on_failure"
```

## Environnements

Railway supporte plusieurs environnements (staging, production) :

```bash
railway environment             # Switcher d'environnement (interactif)
railway environment production  # Switcher vers production
```

## Tips

- Railway facture à l'usage : CPU, RAM, bandwidth, storage
- Free tier : $5/mois de crédits gratuits
- `railway run <command>` exécute une commande avec les variables d'env Railway
- Les déploiements sont atomiques (zero downtime)
- Supporte le scaling horizontal via le dashboard
- Private networking entre services du même projet

### references/supabase.md

# Supabase CLI — Référence

## Installation

```bash
npm i -g supabase
# ou
brew install supabase/tap/supabase
```

## Authentification

```bash
supabase login                          # Login (génère un token via navigateur)
supabase login --token <access-token>   # Login avec token
```

## Projet local

```bash
supabase init                   # Initialiser un projet Supabase local
supabase start                  # Démarrer les services locaux (Docker requis)
supabase stop                   # Arrêter les services locaux
supabase status                 # Voir les URLs et clés locales
```

`supabase start` lance : PostgreSQL, Auth, Storage, Realtime, Edge Functions, Studio (dashboard local).

## Lier à un projet distant

```bash
supabase link --project-ref <ref>       # Lier au projet distant
supabase link --project-ref abcdefgh    # Le ref est dans l'URL du dashboard
```

Le project ref se trouve dans : `https://supabase.com/dashboard/project/<ref>`

## Base de données

### Migrations

```bash
supabase migration new nom_migration    # Créer une migration vide
supabase db push                        # Appliquer les migrations au projet distant
supabase db pull                        # Tirer le schéma distant en migration locale
supabase db reset                       # Reset la DB locale et rejouer les migrations
supabase db diff                        # Voir les différences schema local vs distant
supabase db lint                        # Linter le schéma SQL
```

Les migrations sont dans `supabase/migrations/` (fichiers SQL horodatés).

### SQL direct

```bash
supabase db execute "SELECT * FROM users LIMIT 5"
```

### Seed

```bash
# Le fichier supabase/seed.sql est exécuté automatiquement après les migrations
supabase db reset    # Rejoue migrations + seed
```

## Génération de types

```bash
supabase gen types typescript --linked > types/supabase.ts
supabase gen types typescript --local > types/supabase.ts
```

Génère des types TypeScript à partir du schéma de la base de données. Très utile avec `@supabase/supabase-js`.

## Edge Functions

```bash
supabase functions new ma-fonction              # Créer une nouvelle function
supabase functions serve                        # Servir localement
supabase functions deploy ma-fonction           # Déployer une function
supabase functions deploy --no-verify-jwt       # Déployer sans vérification JWT
supabase functions delete ma-fonction           # Supprimer
```

Les functions sont dans `supabase/functions/` (Deno/TypeScript).

Exemple de function :

```typescript
// supabase/functions/hello/index.ts
import { serve } from "https://deno.land/std@0.168.0/http/server.ts"

serve(async (req) => {
  const { name } = await req.json()
  return new Response(JSON.stringify({ message: `Hello ${name}!` }), {
    headers: { "Content-Type": "application/json" },
  })
})
```

## Secrets (variables d'env pour functions)

```bash
supabase secrets list                           # Lister les secrets
supabase secrets set NOM=VALEUR                 # Définir un secret
supabase secrets set NOM1=V1 NOM2=V2            # Plusieurs secrets
supabase secrets unset NOM                      # Supprimer
```

## Auth

Configuration dans `supabase/config.toml` :

```toml
[auth]
site_url = "http://localhost:3000"
additional_redirect_urls = ["http://localhost:3000/callback"]

[auth.external.google]
enabled = true
client_id = "env(GOOGLE_CLIENT_ID)"
secret = "env(GOOGLE_CLIENT_SECRET)"
```

## Storage

```bash
# Géré principalement via le dashboard ou l'API
# Les buckets et policies se configurent via migrations SQL
```

## Inspection et debug

```bash
supabase inspect db size            # Taille de la base
supabase inspect db table-sizes     # Taille par table
supabase inspect db index-sizes     # Taille des index
supabase inspect db bloat           # Tables avec bloat
supabase inspect db locks           # Locks actifs
```

## Tips

- `supabase start` nécessite Docker
- Le dashboard local est sur `http://localhost:54323`
- Les variables `SUPABASE_URL` et `SUPABASE_ANON_KEY` sont fournies par `supabase status`
- Free tier : 2 projets, 500 MB DB, 1 GB storage, 2 GB bandwidth
- `supabase db push` ne fait que les migrations, pas de données
- Utiliser `supabase db pull` avant de commencer pour synchroniser le schéma
- Les edge functions supportent npm via `esm.sh` : `import lodash from "https://esm.sh/lodash"`

### references/vercel.md

# Vercel CLI — Référence

## Installation

```bash
npm i -g vercel
```

## Authentification

```bash
vercel login                    # Login interactif (navigateur)
vercel login --token <token>    # Login avec token
vercel whoami                   # Vérifier le compte connecté
```

## Déploiement

```bash
vercel                          # Deploy preview (auto-detect framework)
vercel --prod                   # Deploy en production
vercel --yes                    # Skip les confirmations
vercel --force                  # Force un nouveau build
vercel deploy --prebuilt        # Deploy un build pré-existant
```

### Premier déploiement

Vercel détecte automatiquement le framework. Il suffit de lancer `vercel` dans le dossier du projet. Il demandera :
1. Le scope (team/personal)
2. Lier à un projet existant ou en créer un nouveau
3. Les settings de build (auto-détectés)

## Variables d'environnement

```bash
vercel env ls                           # Lister les variables
vercel env add NOM                      # Ajouter (interactif: valeur + environnements)
vercel env add NOM production           # Ajouter pour production uniquement
vercel env rm NOM                       # Supprimer
vercel env pull .env.local              # Télécharger les env vars en local
```

Environnements : `production`, `preview`, `development`

## Domaines

```bash
vercel domains ls                       # Lister les domaines
vercel domains add monsite.com          # Ajouter un domaine
vercel domains inspect monsite.com      # Infos DNS
vercel domains rm monsite.com           # Supprimer
```

Pour pointer un domaine custom :
1. `vercel domains add monsite.com`
2. Configurer le DNS (CNAME → `cname.vercel-dns.com` ou A → `76.76.21.21`)

## Gestion de projets

```bash
vercel ls                       # Lister les déploiements récents
vercel inspect <url>            # Détails d'un déploiement
vercel logs <url>               # Logs d'un déploiement
vercel logs <url> --follow      # Logs en temps réel
vercel rm <url>                 # Supprimer un déploiement
vercel rollback                 # Rollback au déploiement précédent
```

## Frameworks supportés

Auto-détection pour : Next.js, Astro, Vite, SvelteKit, Nuxt, Remix, Gatsby, Angular, Ember, Hugo, Jekyll, Eleventy, Hexo, Docusaurus, et plus.

## Fichier de config

`vercel.json` à la racine du projet :

```json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "framework": "vite",
  "rewrites": [
    { "source": "/api/(.*)", "destination": "/api/$1" },
    { "source": "/(.*)", "destination": "/index.html" }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [{ "key": "X-Frame-Options", "value": "DENY" }]
    }
  ]
}
```

## Serverless Functions

Fichiers dans `/api/` sont auto-déployés comme serverless functions :

```javascript
// api/hello.js
export default function handler(req, res) {
  res.status(200).json({ message: 'Hello!' });
}
```

## Tips

- `vercel dev` lance un serveur de dev local qui simule l'environnement Vercel
- `vercel build` fait un build local sans déployer
- Projet monorepo : `vercel --cwd packages/web`
- Le free tier inclut : 100 GB bandwidth, 100 GB-hours serverless


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hugosbl",
  "slug": "deploy-kit",
  "displayName": "Deploy Kit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770058317782,
    "commit": "https://github.com/clawdbot/skills/commit/92880342d9f2bec76a2d69544120e6dc6ac14e95"
  },
  "history": []
}
```

### scripts/deploy.py

```python
#!/usr/bin/env python3
"""Deploy Kit — Helper script for web app deployment.

Usage:
    python3 deploy.py detect <path>              # Detect project type
    python3 deploy.py check                      # Check installed CLIs
    python3 deploy.py recommend <path>            # Recommend a platform
    python3 deploy.py deploy <path> --platform X  # Deploy (with confirmation)
"""

import json
import os
import subprocess
import sys
from pathlib import Path

# --- Detection ---

FRAMEWORK_SIGNALS = [
    ("next.config.js", "Next.js", "frontend"),
    ("next.config.mjs", "Next.js", "frontend"),
    ("next.config.ts", "Next.js", "frontend"),
    ("astro.config.mjs", "Astro", "frontend"),
    ("astro.config.ts", "Astro", "frontend"),
    ("vite.config.js", "Vite", "frontend"),
    ("vite.config.ts", "Vite", "frontend"),
    ("svelte.config.js", "SvelteKit", "frontend"),
    ("nuxt.config.js", "Nuxt", "frontend"),
    ("nuxt.config.ts", "Nuxt", "frontend"),
    ("remix.config.js", "Remix", "frontend"),
    ("angular.json", "Angular", "frontend"),
    ("gatsby-config.js", "Gatsby", "frontend"),
    ("manage.py", "Django", "backend"),
    ("Dockerfile", "Docker", "container"),
    ("docker-compose.yml", "Docker Compose", "container"),
    ("docker-compose.yaml", "Docker Compose", "container"),
    ("supabase/config.toml", "Supabase", "database"),
]


def detect_project(project_path: str) -> dict:
    """Detect the project type by scanning files."""
    p = Path(project_path).resolve()
    if not p.exists():
        return {"error": f"Path not found: {p}"}

    result = {
        "path": str(p),
        "frameworks": [],
        "languages": [],
        "category": "unknown",
        "files_found": [],
    }

    # Check framework signals
    for filename, framework, category in FRAMEWORK_SIGNALS:
        if (p / filename).exists():
            result["frameworks"].append(framework)
            result["files_found"].append(filename)
            if result["category"] == "unknown":
                result["category"] = category

    # Check package.json
    pkg_path = p / "package.json"
    if pkg_path.exists():
        result["files_found"].append("package.json")
        if "javascript" not in result["languages"]:
            result["languages"].append("javascript")
        try:
            with open(pkg_path) as f:
                pkg = json.load(f)
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            # Detect from deps if no framework found yet
            dep_signals = [
                ("next", "Next.js", "frontend"),
                ("astro", "Astro", "frontend"),
                ("svelte", "SvelteKit", "frontend"),
                ("nuxt", "Nuxt", "frontend"),
                ("@remix-run/node", "Remix", "frontend"),
                ("express", "Express", "backend"),
                ("fastify", "Fastify", "backend"),
                ("koa", "Koa", "backend"),
                ("hono", "Hono", "backend"),
                ("@supabase/supabase-js", "Supabase Client", "database"),
            ]
            for dep, fw, cat in dep_signals:
                if dep in deps and fw not in result["frameworks"]:
                    result["frameworks"].append(fw)
                    if result["category"] == "unknown":
                        result["category"] = cat
            if "typescript" in deps or "ts-node" in deps:
                result["languages"].append("typescript")
            # Check for start script (indicates a server)
            scripts = pkg.get("scripts", {})
            if "start" in scripts and result["category"] == "unknown":
                result["category"] = "backend"
        except (json.JSONDecodeError, KeyError):
            pass

    # Check Python
    if (p / "requirements.txt").exists():
        result["files_found"].append("requirements.txt")
        result["languages"].append("python")
        if result["category"] == "unknown":
            result["category"] = "backend"
        # Scan for frameworks
        try:
            reqs = (p / "requirements.txt").read_text().lower()
            if "flask" in reqs:
                result["frameworks"].append("Flask")
            if "fastapi" in reqs:
                result["frameworks"].append("FastAPI")
            if "django" in reqs:
                result["frameworks"].append("Django")
        except OSError:
            pass

    if (p / "Pipfile").exists():
        result["files_found"].append("Pipfile")
        if "python" not in result["languages"]:
            result["languages"].append("python")

    if (p / "pyproject.toml").exists():
        result["files_found"].append("pyproject.toml")
        if "python" not in result["languages"]:
            result["languages"].append("python")

    # Check Go
    if (p / "go.mod").exists():
        result["files_found"].append("go.mod")
        result["languages"].append("go")
        if result["category"] == "unknown":
            result["category"] = "backend"

    # Check Rust
    if (p / "Cargo.toml").exists():
        result["files_found"].append("Cargo.toml")
        result["languages"].append("rust")
        if result["category"] == "unknown":
            result["category"] = "backend"

    # Deduplicate frameworks
    result["frameworks"] = list(dict.fromkeys(result["frameworks"]))

    return result


# --- CLI Check ---

CLIS = {
    "vercel": {"check": ["vercel", "--version"], "install": "npm i -g vercel"},
    "railway": {"check": ["railway", "--version"], "install": "npm i -g @railway/cli"},
    "supabase": {"check": ["supabase", "--version"], "install": "npm i -g supabase"},
}


def check_cli(name: str) -> dict:
    """Check if a CLI is installed and return version info."""
    info = CLIS.get(name)
    if not info:
        return {"name": name, "installed": False, "error": "Unknown CLI"}
    try:
        result = subprocess.run(
            info["check"], capture_output=True, text=True, timeout=10
        )
        version = result.stdout.strip() or result.stderr.strip()
        return {"name": name, "installed": True, "version": version}
    except FileNotFoundError:
        return {
            "name": name,
            "installed": False,
            "install_cmd": info["install"],
        }
    except subprocess.TimeoutExpired:
        return {"name": name, "installed": False, "error": "Timeout"}


def check_all_clis() -> list:
    """Check all supported CLIs."""
    return [check_cli(name) for name in CLIS]


# --- Recommend ---

PLATFORM_MAP = {
    "frontend": "vercel",
    "backend": "railway",
    "container": "railway",
    "database": "supabase",
}

FRAMEWORK_PLATFORM = {
    "Next.js": "vercel",
    "Astro": "vercel",
    "Vite": "vercel",
    "SvelteKit": "vercel",
    "Nuxt": "vercel",
    "Remix": "vercel",
    "Angular": "vercel",
    "Gatsby": "vercel",
    "Express": "railway",
    "Fastify": "railway",
    "Koa": "railway",
    "Hono": "railway",
    "Flask": "railway",
    "FastAPI": "railway",
    "Django": "railway",
    "Docker": "railway",
    "Supabase": "supabase",
}


def recommend_platform(project_path: str) -> dict:
    """Recommend the best deployment platform for a project."""
    detection = detect_project(project_path)
    if "error" in detection:
        return detection

    recommendations = []

    # Framework-specific recommendations
    for fw in detection["frameworks"]:
        if fw in FRAMEWORK_PLATFORM:
            platform = FRAMEWORK_PLATFORM[fw]
            reason = f"{fw} works best on {platform}"
            if not any(r["platform"] == platform for r in recommendations):
                recommendations.append({"platform": platform, "reason": reason})

    # Category fallback
    if not recommendations:
        platform = PLATFORM_MAP.get(detection["category"], "vercel")
        recommendations.append(
            {"platform": platform, "reason": f"Based on project category: {detection['category']}"}
        )

    # Check if Supabase client is used → suggest Supabase for DB
    if "Supabase Client" in detection["frameworks"]:
        if not any(r["platform"] == "supabase" for r in recommendations):
            recommendations.append(
                {"platform": "supabase", "reason": "Supabase client detected — use Supabase for backend services"}
            )

    return {
        "detection": detection,
        "recommendations": recommendations,
        "primary": recommendations[0]["platform"] if recommendations else "vercel",
    }


# --- Deploy ---


def deploy(project_path: str, platform: str) -> None:
    """Deploy a project to the specified platform (interactive, with confirmation)."""
    p = Path(project_path).resolve()
    if not p.exists():
        print(f"❌ Path not found: {p}")
        sys.exit(1)

    # Check CLI
    cli_status = check_cli(platform)
    if not cli_status["installed"]:
        print(f"❌ {platform} CLI not installed.")
        print(f"   Install with: {cli_status.get('install_cmd', '???')}")
        sys.exit(1)

    print(f"📦 Project: {p}")
    print(f"🚀 Platform: {platform}")
    print(f"🔧 CLI version: {cli_status.get('version', 'unknown')}")
    print()

    # Confirmation
    confirm = input("⚠️  Proceed with deployment? [y/N] ").strip().lower()
    if confirm not in ("y", "yes"):
        print("❌ Deployment cancelled.")
        sys.exit(0)

    # Deploy commands
    commands = {
        "vercel": ["vercel"],
        "railway": ["railway", "up"],
        "supabase": ["supabase", "db", "push"],
    }

    cmd = commands.get(platform)
    if not cmd:
        print(f"❌ Unknown platform: {platform}")
        sys.exit(1)

    print(f"\n▶ Running: {' '.join(cmd)}")
    try:
        subprocess.run(cmd, cwd=str(p), check=True)
        print(f"\n✅ Deployment to {platform} complete!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Deployment failed (exit code {e.returncode})")
        sys.exit(1)


# --- CLI ---


def print_detection(det: dict) -> None:
    """Pretty-print detection results."""
    if "error" in det:
        print(f"❌ {det['error']}")
        return
    print(f"📁 Path: {det['path']}")
    print(f"🔍 Frameworks: {', '.join(det['frameworks']) or 'none detected'}")
    print(f"💬 Languages: {', '.join(det['languages']) or 'none detected'}")
    print(f"📂 Category: {det['category']}")
    print(f"📄 Key files: {', '.join(det['files_found']) or 'none'}")


def print_cli_status(results: list) -> None:
    """Pretty-print CLI check results."""
    for r in results:
        if r["installed"]:
            print(f"  ✅ {r['name']}: {r['version']}")
        else:
            cmd = r.get("install_cmd", "???")
            print(f"  ❌ {r['name']}: not installed → {cmd}")


def print_recommendation(rec: dict) -> None:
    """Pretty-print recommendation."""
    if "error" in rec:
        print(f"❌ {rec['error']}")
        return
    print_detection(rec["detection"])
    print()
    print(f"🎯 Recommended: {rec['primary']}")
    for r in rec["recommendations"]:
        print(f"   → {r['platform']}: {r['reason']}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1]

    if command == "detect":
        path = sys.argv[2] if len(sys.argv) > 2 else "."
        print_detection(detect_project(path))

    elif command == "check":
        print("🔧 CLI Status:")
        print_cli_status(check_all_clis())

    elif command == "recommend":
        path = sys.argv[2] if len(sys.argv) > 2 else "."
        print_recommendation(recommend_platform(path))

    elif command == "deploy":
        path = sys.argv[2] if len(sys.argv) > 2 else "."
        platform = None
        for i, arg in enumerate(sys.argv):
            if arg == "--platform" and i + 1 < len(sys.argv):
                platform = sys.argv[i + 1]
        if not platform:
            # Auto-recommend
            rec = recommend_platform(path)
            platform = rec.get("primary", "vercel")
            print(f"ℹ️  No platform specified, using recommendation: {platform}")
        deploy(path, platform)

    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

