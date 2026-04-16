# Freelance Toolkit

Boîte à outils pour freelances/indépendants en France : factures, time tracking, clients, dashboard.

## Scripts

Tous dans `scripts/`. Python 3 stdlib uniquement. Données dans `~/.freelance/`.

### config.py — Configuration prestataire
```bash
python3 config.py set --name "Hugo Dupont" --address "42 rue de la Paix, 75002 Paris" \
  --siret "98765432100010" --email "hugo@example.com" --phone "0600000000" \
  --iban "FR76 1234 5678 9012 3456 7890 123" --rate 80 --micro
python3 config.py show [--json]
```
Stockage : `~/.freelance/config.json`

### clients.py — Gestion clients
```bash
python3 clients.py add --name "Acme" --email "contact@acme.fr" --phone "0612345678" \
  --address "10 rue Example, 75001 Paris" --siret "12345678900010" --rate 80 --notes "Client fidèle"
python3 clients.py list [--json]
python3 clients.py show "Acme" [--json]
python3 clients.py edit "Acme" --rate 90 --notes "Nouveau taux"
python3 clients.py remove "Acme"
```
Stockage : `~/.freelance/clients.json`

### timetrack.py — Suivi du temps
```bash
python3 timetrack.py start "Site web Acme" [--client "Acme"]
python3 timetrack.py stop
python3 timetrack.py status [--json]
python3 timetrack.py log [--from 2026-01-01] [--to 2026-01-31] [--project "Site web"] [--json]
python3 timetrack.py report [--month 2026-01] [--json]
```
Stockage : `~/.freelance/timetrack.json`

### invoice.py — Génération de factures HTML
```bash
python3 invoice.py generate --client "Acme" --items "Dev site web:5:400" "Design logo:1:200" \
  [--number 2026-001] [--date 2026-02-15] [--due-days 30] [--no-open]
python3 invoice.py list [--json]
python3 invoice.py show 2026-001
python3 invoice.py paid 2026-001
```
- Génère un HTML professionnel dans `~/.freelance/invoices/`
- Auto-numérotation YYYY-NNN si `--number` omis
- Ouvre dans le navigateur par défaut (sauf `--no-open`)
- Pré-remplit les infos client depuis `clients.json` si trouvé
- Mentions légales françaises incluses (micro-entreprise par défaut)
- `paid` marque une facture comme payée (suivi dans dashboard)
- Montants au format français (2 900,00 €)
- Initiales du prestataire comme logo sur la facture

### dashboard.py — Tableau de bord revenus
```bash
python3 dashboard.py summary [--year 2026] [--json]
python3 dashboard.py monthly [--year 2026] [--json]
```
- Agrège factures + time tracking
- CA total, par mois, par client
- Heures travaillées, jours ouvrés (heures/7), taux horaire effectif
- Factures payées vs impayées
- Taux effectif calculé sur les mois avec CA uniquement

## Configuration

Fichier optionnel `~/.freelance/config.json` :
```json
{
  "provider": {
    "name": "Hugo Dupont",
    "address": "42 rue de la Paix, 75002 Paris",
    "siret": "98765432100010",
    "email": "hugo@example.com",
    "phone": "0600000000"
  },
  "default_rate": 80,
  "tva_rate": 0,
  "micro_entreprise": true,
  "payment_delay_days": 30,
  "payment_method": "Virement bancaire",
  "iban": "FR76 1234 5678 9012 3456 7890 123"
}
```

Si `micro_entreprise: true` → TVA = 0%, mention art. 293B du CGI.
Si `tva_rate > 0` → TVA calculée sur chaque facture.

## Données

Tout dans `~/.freelance/` :
```
~/.freelance/
├── config.json          — Configuration prestataire
├── clients.json         — Base clients
├── timetrack.json       — Entrées de temps
└── invoices/
    ├── 2026-001.html    — Factures HTML
    ├── 2026-001.json    — Métadonnées facture
    └── ...
```

## Notes
- Montants en euros (€), output en français
- `--json` disponible sur toutes les commandes pour usage machine
- Les factures HTML sont optimisées pour impression / export PDF via navigateur
- Voir `references/french-law.md` pour le détail des obligations légales

## [Additional Markdown]

### references/french-law.md

# Mentions légales obligatoires — Factures en France

## Mentions obligatoires (Article L441-9 du Code de commerce)

1. **Date d'émission** de la facture
2. **Numérotation** : séquentielle et sans rupture (format recommandé : YYYY-NNN)
3. **Identité du vendeur** : nom/raison sociale, adresse, SIRET, code APE/NAF
4. **Identité de l'acheteur** : nom/raison sociale, adresse, SIRET (si professionnel)
5. **Désignation** des produits/services : nature, quantité, prix unitaire HT
6. **Montant total HT** et **TTC**
7. **Taux de TVA** applicable (ou mention d'exonération)
8. **Date de la prestation** ou période concernée
9. **Date d'échéance** du paiement
10. **Conditions d'escompte** (ou mention « Pas d'escompte pour paiement anticipé »)
11. **Pénalités de retard** : taux applicable (minimum 3× le taux d'intérêt légal)
12. **Indemnité forfaitaire** pour frais de recouvrement : **40 €**

## Micro-entreprise / Auto-entrepreneur

Si le prestataire est en franchise en base de TVA :

> « TVA non applicable, article 293 B du Code général des impôts »

- Pas de TVA à facturer
- Pas de ligne TVA sur la facture
- Le total HT = total TTC

## Mentions complémentaires recommandées

- Numéro de bon de commande (si applicable)
- Conditions de paiement (virement, chèque, délai)
- RIB / IBAN pour le paiement
- Mention « Membre d'une association de gestion agréée, le règlement par chèque et carte bancaire est accepté » (si applicable)

## Pénalités de retard

Taux minimum : 3 × taux d'intérêt légal en vigueur (ou taux BCE + 10 points).
Indemnité forfaitaire de recouvrement : **40 €** (Article D441-5 du Code de commerce).

## Conservation

Les factures doivent être conservées **10 ans** (Article L123-22 du Code de commerce).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hugosbl",
  "slug": "freelance-toolkit-fr",
  "displayName": "Freelance Toolkit FR",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770058311315,
    "commit": "https://github.com/clawdbot/skills/commit/8557ab83f20de495f07c692f91fa20d9a8f45e2c"
  },
  "history": []
}
```

### assets/invoice.html

```html
<!-- Template de référence — le HTML est généré inline par scripts/invoice.py -->
<!-- Ce fichier sert de documentation pour la structure de la facture -->
<!-- Voir invoice.py > generate_html() pour le template actif -->
```

### scripts/clients.py

```python
#!/usr/bin/env python3
"""Gestion des clients freelance."""

import argparse
import json
import os
import sys
from pathlib import Path

DATA_DIR = Path.home() / ".freelance"
CLIENTS_FILE = DATA_DIR / "clients.json"


def load_clients():
    if CLIENTS_FILE.exists():
        with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_clients(clients):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(clients, f, ensure_ascii=False, indent=2)


def find_client(clients, name):
    name_lower = name.lower()
    for i, c in enumerate(clients):
        if c["name"].lower() == name_lower:
            return i, c
    return None, None


def cmd_add(args):
    clients = load_clients()
    _, existing = find_client(clients, args.name)
    if existing:
        print(f"Erreur : le client « {args.name} » existe déjà.", file=sys.stderr)
        sys.exit(1)

    client = {
        "name": args.name,
        "email": args.email or "",
        "phone": args.phone or "",
        "address": args.address or "",
        "siret": args.siret or "",
        "rate": args.rate or 0,
        "notes": args.notes or "",
    }
    clients.append(client)
    save_clients(clients)

    if args.json:
        print(json.dumps(client, ensure_ascii=False, indent=2))
    else:
        print(f"✓ Client « {args.name} » ajouté.")


def cmd_list(args):
    clients = load_clients()
    if args.json:
        print(json.dumps(clients, ensure_ascii=False, indent=2))
        return

    if not clients:
        print("Aucun client enregistré.")
        return

    print(f"{'Nom':<25} {'Email':<30} {'Taux (€/h)':<12} {'SIRET':<18}")
    print("─" * 85)
    for c in clients:
        rate = f"{c['rate']}€" if c.get("rate") else "—"
        print(f"{c['name']:<25} {c.get('email', ''):<30} {rate:<12} {c.get('siret', ''):<18}")


def cmd_show(args):
    clients = load_clients()
    _, client = find_client(clients, args.name)
    if not client:
        print(f"Erreur : client « {args.name} » introuvable.", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(client, ensure_ascii=False, indent=2))
        return

    print(f"Nom       : {client['name']}")
    print(f"Email     : {client.get('email', '—')}")
    print(f"Téléphone : {client.get('phone', '—')}")
    print(f"Adresse   : {client.get('address', '—')}")
    print(f"SIRET     : {client.get('siret', '—')}")
    print(f"Taux (€/h): {client.get('rate', '—')}")
    print(f"Notes     : {client.get('notes', '—')}")


def cmd_edit(args):
    clients = load_clients()
    idx, client = find_client(clients, args.name)
    if client is None:
        print(f"Erreur : client « {args.name} » introuvable.", file=sys.stderr)
        sys.exit(1)

    if args.email is not None:
        client["email"] = args.email
    if args.phone is not None:
        client["phone"] = args.phone
    if args.address is not None:
        client["address"] = args.address
    if args.siret is not None:
        client["siret"] = args.siret
    if args.rate is not None:
        client["rate"] = args.rate
    if args.notes is not None:
        client["notes"] = args.notes
    if args.new_name is not None:
        client["name"] = args.new_name

    clients[idx] = client
    save_clients(clients)

    if args.json:
        print(json.dumps(client, ensure_ascii=False, indent=2))
    else:
        print(f"✓ Client « {client['name'] } » mis à jour.")


def cmd_remove(args):
    clients = load_clients()
    idx, client = find_client(clients, args.name)
    if client is None:
        print(f"Erreur : client « {args.name} » introuvable.", file=sys.stderr)
        sys.exit(1)

    clients.pop(idx)
    save_clients(clients)

    if args.json:
        print(json.dumps({"removed": args.name}, ensure_ascii=False))
    else:
        print(f"✓ Client « {args.name} » supprimé.")


def main():
    parser = argparse.ArgumentParser(description="Gestion des clients freelance")
    parser.add_argument("--json", action="store_true", help="Sortie JSON")
    sub = parser.add_subparsers(dest="command")

    # add
    p_add = sub.add_parser("add", help="Ajouter un client")
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--email", default=None)
    p_add.add_argument("--phone", default=None)
    p_add.add_argument("--address", default=None)
    p_add.add_argument("--siret", default=None)
    p_add.add_argument("--rate", type=float, default=None)
    p_add.add_argument("--notes", default=None)

    # list
    sub.add_parser("list", help="Lister les clients")

    # show
    p_show = sub.add_parser("show", help="Détails d'un client")
    p_show.add_argument("name")

    # edit
    p_edit = sub.add_parser("edit", help="Modifier un client")
    p_edit.add_argument("name")
    p_edit.add_argument("--new-name", default=None)
    p_edit.add_argument("--email", default=None)
    p_edit.add_argument("--phone", default=None)
    p_edit.add_argument("--address", default=None)
    p_edit.add_argument("--siret", default=None)
    p_edit.add_argument("--rate", type=float, default=None)
    p_edit.add_argument("--notes", default=None)

    # remove
    p_remove = sub.add_parser("remove", help="Supprimer un client")
    p_remove.add_argument("name")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmds = {
        "add": cmd_add,
        "list": cmd_list,
        "show": cmd_show,
        "edit": cmd_edit,
        "remove": cmd_remove,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""Configuration du prestataire freelance."""

import argparse
import json
import sys
from pathlib import Path

DATA_DIR = Path.home() / ".freelance"
CONFIG_FILE = DATA_DIR / "config.json"


def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_config(config):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def cmd_set(args):
    config = load_config()
    if "provider" not in config:
        config["provider"] = {}

    p = config["provider"]
    if args.name is not None:
        p["name"] = args.name
    if args.address is not None:
        p["address"] = args.address
    if args.siret is not None:
        p["siret"] = args.siret
    if args.email is not None:
        p["email"] = args.email
    if args.phone is not None:
        p["phone"] = args.phone
    if args.iban is not None:
        config["iban"] = args.iban
    if args.rate is not None:
        config["default_rate"] = args.rate
    if args.micro:
        config["micro_entreprise"] = True
    if args.no_micro:
        config["micro_entreprise"] = False

    save_config(config)

    if args.json:
        print(json.dumps(config, ensure_ascii=False, indent=2))
    else:
        print("✓ Configuration mise à jour.")
        _print_config(config)


def cmd_show(args):
    config = load_config()
    if args.json:
        print(json.dumps(config, ensure_ascii=False, indent=2))
        return

    if not config:
        print("Aucune configuration. Utilisez 'set' pour configurer.")
        return

    _print_config(config)


def _print_config(config):
    p = config.get("provider", {})
    micro = config.get("micro_entreprise")
    micro_str = "Oui" if micro else ("Non" if micro is False else "—")
    print(f"\n  Nom       : {p.get('name', '—')}")
    print(f"  Adresse   : {p.get('address', '—')}")
    print(f"  SIRET     : {p.get('siret', '—')}")
    print(f"  Email     : {p.get('email', '—')}")
    print(f"  Téléphone : {p.get('phone', '—')}")
    print(f"  IBAN      : {config.get('iban', '—')}")
    print(f"  Taux      : {config.get('default_rate', '—')}€/h")
    print(f"  Micro-ent.: {micro_str}")


def main():
    parser = argparse.ArgumentParser(description="Configuration prestataire freelance")
    parser.add_argument("--json", action="store_true", help="Sortie JSON")
    sub = parser.add_subparsers(dest="command")

    # set
    p_set = sub.add_parser("set", help="Configurer les infos prestataire")
    p_set.add_argument("--name", default=None, help="Nom du prestataire")
    p_set.add_argument("--address", default=None, help="Adresse")
    p_set.add_argument("--siret", default=None, help="SIRET")
    p_set.add_argument("--email", default=None, help="Email")
    p_set.add_argument("--phone", default=None, help="Téléphone")
    p_set.add_argument("--iban", default=None, help="IBAN")
    p_set.add_argument("--rate", type=float, default=None, help="Taux horaire par défaut")
    p_set.add_argument("--micro", action="store_true", help="Micro-entreprise")
    p_set.add_argument("--no-micro", action="store_true", help="Pas micro-entreprise")

    # show
    sub.add_parser("show", help="Afficher la configuration")

    args = parser.parse_args()

    if not args.command:
        args.json = getattr(args, "json", False)
        cmd_show(args)
        return

    cmds = {
        "set": cmd_set,
        "show": cmd_show,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/dashboard.py

```python
#!/usr/bin/env python3
"""Dashboard revenus freelance."""

import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

def _get_duration(e):
    if 'duration_seconds' in e:
        return e['duration_seconds']
    from datetime import datetime
    s = datetime.fromisoformat(e['start'])
    en = datetime.fromisoformat(e['end'])
    return (en - s).total_seconds()



DATA_DIR = Path.home() / ".freelance"
INVOICES_DIR = DATA_DIR / "invoices"
TIMETRACK_FILE = DATA_DIR / "timetrack.json"
CONFIG_FILE = DATA_DIR / "config.json"


def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def load_invoices(year=None):
    invoices = []
    if not INVOICES_DIR.exists():
        return invoices

    for json_file in sorted(INVOICES_DIR.glob("*.json")):
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        if year and not data["date"].startswith(str(year)):
            continue
        invoices.append(data)
    return invoices


def load_timetrack(year=None):
    if not TIMETRACK_FILE.exists():
        return []

    with open(TIMETRACK_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    entries = data.get("entries", [])
    if year:
        entries = [e for e in entries if e["start"].startswith(str(year))]
    return entries


def cmd_summary(args):
    year = args.year or datetime.now().year
    invoices = load_invoices(year)
    entries = load_timetrack(year)

    # CA total
    total_ca = sum(inv["total_ttc"] for inv in invoices)

    # Paid vs unpaid
    paid_invoices = [inv for inv in invoices if inv.get("paid", False)]
    unpaid_invoices = [inv for inv in invoices if not inv.get("paid", False)]
    paid_total = sum(inv["total_ttc"] for inv in paid_invoices)
    unpaid_total = sum(inv["total_ttc"] for inv in unpaid_invoices)

    # CA par client
    ca_by_client = defaultdict(float)
    for inv in invoices:
        ca_by_client[inv["client"]["name"]] += inv["total_ttc"]

    # CA par mois
    ca_by_month = defaultdict(float)
    for inv in invoices:
        month = inv["date"][:7]
        ca_by_month[month] += inv["total_ttc"]

    # Heures
    total_seconds = sum(_get_duration(e) for e in entries)
    total_hours = total_seconds / 3600
    working_days = round(total_hours / 7, 1)

    # Taux effectif : ne compter que les heures des mois avec CA
    months_with_ca = set(ca_by_month.keys())
    relevant_seconds = sum(_get_duration(e) for e in entries if e["start"][:7] in months_with_ca)
    relevant_hours = relevant_seconds / 3600
    effective_rate = total_ca / relevant_hours if relevant_hours >= 0.1 else 0

    # Nombre de factures
    nb_invoices = len(invoices)

    if args.json:
        result = {
            "year": year,
            "total_ca": round(total_ca, 2),
            "nb_invoices": nb_invoices,
            "paid_count": len(paid_invoices),
            "paid_total": round(paid_total, 2),
            "unpaid_count": len(unpaid_invoices),
            "unpaid_total": round(unpaid_total, 2),
            "ca_by_client": {k: round(v, 2) for k, v in sorted(ca_by_client.items(), key=lambda x: -x[1])},
            "ca_by_month": {k: round(v, 2) for k, v in sorted(ca_by_month.items())},
            "total_hours": round(total_hours, 2),
            "working_days": working_days,
            "effective_rate": round(effective_rate, 2),
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"📊 Résumé — {year}")
    print("═" * 50)

    # CA
    print(f"\n💰 Chiffre d'affaires : {total_ca:,.2f}€")
    print(f"📄 Factures : {nb_invoices} ({len(paid_invoices)} payée(s), {len(unpaid_invoices)} en attente)")
    if unpaid_total > 0:
        print(f"   💸 Payé : {paid_total:,.2f}€  |  ⏳ Impayé : {unpaid_total:,.2f}€")

    # Par client
    if ca_by_client:
        print(f"\n👥 CA par client :")
        for client, ca in sorted(ca_by_client.items(), key=lambda x: -x[1]):
            pct = (ca / total_ca * 100) if total_ca > 0 else 0
            bar = "█" * int(pct / 5)
            print(f"  {client:<25} {ca:>10,.2f}€  {pct:>5.1f}%  {bar}")

    # Heures
    if total_hours > 0:
        print(f"\n⏱ Heures travaillées : {total_hours:.1f}h ({working_days} jours ouvrés)")
        print(f"💶 Taux horaire effectif : {effective_rate:.2f}€/h")

    # Résumé mensuel compact
    if ca_by_month:
        print(f"\n📅 CA mensuel :")
        for month, ca in sorted(ca_by_month.items()):
            bar = "█" * max(1, int(ca / max(ca_by_month.values()) * 20)) if ca > 0 else ""
            print(f"  {month}  {ca:>10,.2f}€  {bar}")


def cmd_monthly(args):
    year = args.year or datetime.now().year
    invoices = load_invoices(year)
    entries = load_timetrack(year)

    # Agrégation par mois
    months_data = {}
    for m in range(1, 13):
        month_key = f"{year}-{m:02d}"
        month_invoices = [inv for inv in invoices if inv["date"][:7] == month_key]
        month_entries = [e for e in entries if e["start"][:7] == month_key]

        ca = sum(inv["total_ttc"] for inv in month_invoices)
        hours = sum(_get_duration(e) for e in month_entries) / 3600
        nb = len(month_invoices)

        if ca > 0 or hours > 0:
            months_data[month_key] = {
                "ca": round(ca, 2),
                "hours": round(hours, 2),
                "invoices": nb,
                "effective_rate": round(ca / hours, 2) if hours >= 0.1 else 0,
            }

    if args.json:
        print(json.dumps({"year": year, "months": months_data}, ensure_ascii=False, indent=2))
        return

    print(f"📅 Détail mensuel — {year}")
    print("═" * 65)
    print(f"{'Mois':<10} {'CA':>12} {'Factures':>10} {'Heures':>10} {'Taux eff.':>12}")
    print("─" * 65)

    total_ca = 0
    total_hours = 0
    total_inv = 0

    for m in range(1, 13):
        month_key = f"{year}-{m:02d}"
        d = months_data.get(month_key)
        if d:
            total_ca += d["ca"]
            total_hours += d["hours"]
            total_inv += d["invoices"]
            rate_str = f"{d['effective_rate']:.0f}€/h" if d["effective_rate"] > 0 else "—"
            print(f"{month_key:<10} {d['ca']:>11,.2f}€ {d['invoices']:>10} {d['hours']:>9.1f}h {rate_str:>12}")
        else:
            print(f"{month_key:<10} {'—':>12} {'—':>10} {'—':>10} {'—':>12}")

    print("─" * 65)
    eff_rate = total_ca / total_hours if total_hours > 0 else 0
    print(f"{'TOTAL':<10} {total_ca:>11,.2f}€ {total_inv:>10} {total_hours:>9.1f}h {eff_rate:>11.0f}€/h")


def main():
    parser = argparse.ArgumentParser(description="Dashboard revenus freelance")
    parser.add_argument("--json", action="store_true", help="Sortie JSON")
    sub = parser.add_subparsers(dest="command")

    # summary
    p_sum = sub.add_parser("summary", help="Résumé annuel")
    p_sum.add_argument("--year", type=int, default=None, help="Année (défaut: courante)")

    # monthly
    p_month = sub.add_parser("monthly", help="Détail mensuel")
    p_month.add_argument("--year", type=int, default=None, help="Année (défaut: courante)")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmds = {
        "summary": cmd_summary,
        "monthly": cmd_monthly,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/invoice.py

```python
#!/usr/bin/env python3
"""Génération de factures HTML pour freelances."""

import argparse
import json
import os
import sys
import webbrowser
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path.home() / ".freelance"
INVOICES_DIR = DATA_DIR / "invoices"
CLIENTS_FILE = DATA_DIR / "clients.json"
CONFIG_FILE = DATA_DIR / "config.json"


def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def load_clients():
    if CLIENTS_FILE.exists():
        with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def find_client(name):
    clients = load_clients()
    name_lower = name.lower()
    for c in clients:
        if c["name"].lower() == name_lower:
            return c
    return None


def get_next_number():
    """Auto-incrémente le numéro de facture YYYY-NNN."""
    year = datetime.now().strftime("%Y")
    INVOICES_DIR.mkdir(parents=True, exist_ok=True)

    existing = []
    for f in INVOICES_DIR.glob(f"{year}-*.json"):
        try:
            num = int(f.stem.split("-")[1])
            existing.append(num)
        except (IndexError, ValueError):
            pass

    next_num = max(existing, default=0) + 1
    return f"{year}-{next_num:03d}"


def parse_item(item_str):
    """Parse 'description:quantité:prix_unitaire'."""
    parts = item_str.rsplit(":", 2)
    if len(parts) != 3:
        print(f"Erreur : format d'item invalide « {item_str} ». Attendu: 'description:quantité:prix'", file=sys.stderr)
        sys.exit(1)
    desc = parts[0]
    try:
        qty = float(parts[1])
        price = float(parts[2])
    except ValueError:
        print(f"Erreur : quantité ou prix non numérique dans « {item_str} »", file=sys.stderr)
        sys.exit(1)
    return {"description": desc, "quantity": qty, "unit_price": price, "total": round(qty * price, 2)}


def format_euro(amount):
    """Format en français : 2 900,00 €"""
    s = f"{abs(amount):,.2f}".replace(",", "\u00a0").replace(".", ",")
    sign = "-" if amount < 0 else ""
    return f"{sign}{s}\u00a0€"


def get_initials(name):
    """Extrait les initiales d'un nom."""
    parts = name.strip().split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return parts[0][0].upper() if parts else "F"


def generate_html(invoice_data):
    """Génère le HTML de la facture."""
    provider = invoice_data.get("provider", {})
    client = invoice_data.get("client", {})
    items = invoice_data.get("items", [])
    subtotal = invoice_data["subtotal"]
    tva_rate = invoice_data["tva_rate"]
    tva_amount = invoice_data["tva_amount"]
    total_ttc = invoice_data["total_ttc"]
    micro = invoice_data.get("micro_entreprise", True)

    items_html = ""
    for item in items:
        items_html += f"""
        <tr>
            <td style="padding: 10px 12px; border-bottom: 1px solid #eee;">{item['description']}</td>
            <td style="padding: 10px 12px; border-bottom: 1px solid #eee; text-align: center;">{item['quantity']:g}</td>
            <td style="padding: 10px 12px; border-bottom: 1px solid #eee; text-align: right;">{format_euro(item['unit_price'])}</td>
            <td style="padding: 10px 12px; border-bottom: 1px solid #eee; text-align: right; font-weight: 600;">{format_euro(item['total'])}</td>
        </tr>"""

    tva_line = ""
    if not micro and tva_rate > 0:
        tva_line = f"""
        <tr>
            <td colspan="3" style="padding: 8px 12px; text-align: right; color: #666;">TVA ({tva_rate*100:.0f}%)</td>
            <td style="padding: 8px 12px; text-align: right;">{format_euro(tva_amount)}</td>
        </tr>"""

    tva_mention = ""
    if micro:
        tva_mention = '<p style="margin: 4px 0; font-style: italic;">TVA non applicable, article 293 B du Code général des impôts</p>'

    payment_method = invoice_data.get("payment_method", "Virement bancaire")
    iban = invoice_data.get("iban", "")
    iban_line = f'<p style="margin: 4px 0;">IBAN : {iban}</p>' if iban else ""
    due_date = invoice_data.get("due_date", "")

    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Facture {invoice_data['number']}</title>
<style>
  @media print {{
    body {{ margin: 0; padding: 20px; }}
    .container {{ box-shadow: none !important; max-width: 100% !important; }}
    .no-print {{ display: none; }}
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    background: #f5f5f5;
    margin: 0;
    padding: 40px 20px;
    color: #333;
    line-height: 1.5;
  }}
  .container {{
    max-width: 800px;
    margin: 0 auto;
    background: #fff;
    padding: 50px;
    box-shadow: 0 2px 20px rgba(0,0,0,0.08);
    border-radius: 4px;
  }}
</style>
</head>
<body>
<div class="container">
  <!-- Header -->
  <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 40px; border-bottom: 2px solid transparent; border-image: linear-gradient(90deg, #2563eb, #7c3aed) 1; padding-bottom: 30px;">
    <div>
      <div style="width: 60px; height: 60px; background: #2563eb; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-size: 24px; font-weight: bold; margin-bottom: 12px;">
        {get_initials(provider.get('name', 'F'))}
      </div>
      <h2 style="margin: 0 0 4px 0; color: #1a1a1a;">{provider.get('name', 'Prestataire')}</h2>
      <p style="margin: 2px 0; color: #666; font-size: 14px;">{provider.get('address', '')}</p>
      <p style="margin: 2px 0; color: #666; font-size: 14px;">SIRET : {provider.get('siret', 'Non renseigné')}</p>
      {f'<p style="margin: 2px 0; color: #666; font-size: 14px;">{provider.get("email", "")}</p>' if provider.get("email") else ""}
      {f'<p style="margin: 2px 0; color: #666; font-size: 14px;">{provider.get("phone", "")}</p>' if provider.get("phone") else ""}
    </div>
    <div style="text-align: right;">
      <h1 style="margin: 0; color: #2563eb; font-size: 32px; font-weight: 700;">FACTURE</h1>
      <p style="margin: 8px 0 2px 0; font-size: 18px; font-weight: 600; color: #1a1a1a;">N° {invoice_data['number']}</p>
      <p style="margin: 2px 0; color: #666;">Date : {invoice_data['date']}</p>
      <p style="margin: 2px 0; color: #666;">Échéance : {due_date}</p>
    </div>
  </div>

  <!-- Client -->
  <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 20px; margin-bottom: 30px;">
    <p style="margin: 0 0 8px 0; text-transform: uppercase; font-size: 11px; font-weight: 700; color: #94a3b8; letter-spacing: 1px;">Facturé à</p>
    <p style="margin: 4px 0; font-weight: 600; font-size: 16px;">{client.get('name', 'Client')}</p>
    <p style="margin: 4px 0; color: #666;">{client.get('address', '')}</p>
    {f'<p style="margin: 4px 0; color: #666;">SIRET : {client.get("siret")}</p>' if client.get("siret") else ""}
  </div>

  <!-- Lignes de facture -->
  <table style="width: 100%; border-collapse: collapse; margin-bottom: 30px;">
    <thead>
      <tr style="background: #f8fafc;">
        <th style="padding: 12px; text-align: left; font-weight: 600; font-size: 13px; text-transform: uppercase; color: #64748b; letter-spacing: 0.5px; border-bottom: 2px solid #e2e8f0;">Description</th>
        <th style="padding: 12px; text-align: center; font-weight: 600; font-size: 13px; text-transform: uppercase; color: #64748b; letter-spacing: 0.5px; border-bottom: 2px solid #e2e8f0;">Qté</th>
        <th style="padding: 12px; text-align: right; font-weight: 600; font-size: 13px; text-transform: uppercase; color: #64748b; letter-spacing: 0.5px; border-bottom: 2px solid #e2e8f0;">Prix unit. HT</th>
        <th style="padding: 12px; text-align: right; font-weight: 600; font-size: 13px; text-transform: uppercase; color: #64748b; letter-spacing: 0.5px; border-bottom: 2px solid #e2e8f0;">Total HT</th>
      </tr>
    </thead>
    <tbody>
      {items_html}
    </tbody>
    <tfoot>
      <tr>
        <td colspan="3" style="padding: 12px 12px 6px; text-align: right; font-weight: 600;">Sous-total HT</td>
        <td style="padding: 12px 12px 6px; text-align: right; font-weight: 600;">{format_euro(subtotal)}</td>
      </tr>
      {tva_line}
      <tr style="background: #2563eb; color: white;">
        <td colspan="3" style="padding: 14px 12px; text-align: right; font-weight: 700; font-size: 16px; border-radius: 0 0 0 6px;">Total {'TTC' if not micro else ''}</td>
        <td style="padding: 14px 12px; text-align: right; font-weight: 700; font-size: 18px; border-radius: 0 0 6px 0;">{format_euro(total_ttc)}</td>
      </tr>
    </tfoot>
  </table>

  <!-- Paiement -->
  <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 6px; padding: 20px; margin-bottom: 30px;">
    <p style="margin: 0 0 8px 0; font-weight: 700; color: #166534;">💳 Conditions de paiement</p>
    <p style="margin: 4px 0;">Mode de paiement : {payment_method}</p>
    <p style="margin: 4px 0;">Date d'échéance : {due_date}</p>
    {iban_line}
  </div>

  <!-- Mentions légales -->
  <div style="border-top: 1px solid #e2e8f0; padding-top: 20px; font-size: 11px; color: #94a3b8; line-height: 1.6;">
    <p style="margin: 4px 0; font-weight: 600; color: #64748b;">Mentions légales</p>
    {tva_mention}
    <p style="margin: 4px 0;">Pas d'escompte pour paiement anticipé.</p>
    <p style="margin: 4px 0;">En cas de retard de paiement, une pénalité de 3 fois le taux d'intérêt légal sera appliquée, ainsi qu'une indemnité forfaitaire de 40 € pour frais de recouvrement (Art. D441-5 du Code de commerce).</p>
  </div>
</div>

<div class="no-print" style="text-align: center; margin-top: 20px; color: #94a3b8; font-size: 13px;">
  <p>Pour exporter en PDF : Fichier → Imprimer → Enregistrer au format PDF</p>
</div>
</body>
</html>"""
    return html


def cmd_generate(args):
    config = load_config()
    provider = config.get("provider", {})
    micro = config.get("micro_entreprise", True)
    tva_rate = 0 if micro else config.get("tva_rate", 0.20)

    # Client info
    client_data = find_client(args.client) or {}
    client_info = {
        "name": args.client,
        "address": client_data.get("address", ""),
        "siret": client_data.get("siret", ""),
    }

    # Items
    items = [parse_item(i) for i in args.items]
    subtotal = round(sum(i["total"] for i in items), 2)
    tva_amount = round(subtotal * tva_rate, 2)
    total_ttc = round(subtotal + tva_amount, 2)

    # Numéro
    number = args.number or get_next_number()

    # Date
    inv_date = args.date or datetime.now().strftime("%Y-%m-%d")
    due_days = args.due_days or config.get("payment_delay_days", 30)
    due_date = (datetime.strptime(inv_date, "%Y-%m-%d") + timedelta(days=due_days)).strftime("%Y-%m-%d")

    invoice_data = {
        "number": number,
        "date": inv_date,
        "due_date": due_date,
        "provider": provider,
        "client": client_info,
        "items": items,
        "subtotal": subtotal,
        "tva_rate": tva_rate,
        "tva_amount": tva_amount,
        "total_ttc": total_ttc,
        "micro_entreprise": micro,
        "payment_method": config.get("payment_method", "Virement bancaire"),
        "iban": config.get("iban", ""),
        "paid": False,
    }

    # Generate HTML
    html = generate_html(invoice_data)

    # Save
    INVOICES_DIR.mkdir(parents=True, exist_ok=True)
    html_path = INVOICES_DIR / f"{number}.html"
    json_path = INVOICES_DIR / f"{number}.json"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(invoice_data, f, ensure_ascii=False, indent=2)

    if args.json:
        print(json.dumps({
            "number": number,
            "date": inv_date,
            "client": args.client,
            "subtotal": subtotal,
            "tva": tva_amount,
            "total_ttc": total_ttc,
            "html_path": str(html_path),
            "json_path": str(json_path),
        }, ensure_ascii=False, indent=2))
    else:
        print(f"✓ Facture {number} générée")
        print(f"  Client : {args.client}")
        print(f"  Montant : {format_euro(total_ttc)}")
        print(f"  Fichier : {html_path}")

    # Open in browser
    if not args.no_open:
        webbrowser.open(f"file://{html_path}")


def cmd_list(args):
    INVOICES_DIR.mkdir(parents=True, exist_ok=True)
    invoices = []

    for json_file in sorted(INVOICES_DIR.glob("*.json")):
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        invoices.append({
            "number": data["number"],
            "date": data["date"],
            "client": data["client"]["name"],
            "total_ttc": data["total_ttc"],
            "paid": data.get("paid", False),
        })

    if args.json:
        print(json.dumps(invoices, ensure_ascii=False, indent=2))
        return

    if not invoices:
        print("Aucune facture.")
        return

    print(f"{'N°':<12} {'Date':<12} {'Client':<25} {'Total':<14} {'Statut':<10}")
    print("─" * 73)
    for inv in invoices:
        statut = "✅ Payée" if inv["paid"] else "⏳ En attente"
        print(f"{inv['number']:<12} {inv['date']:<12} {inv['client']:<25} {format_euro(inv['total_ttc']):<14} {statut}")


def cmd_show(args):
    json_path = INVOICES_DIR / f"{args.number}.json"
    html_path = INVOICES_DIR / f"{args.number}.html"

    if not json_path.exists():
        print(f"Erreur : facture {args.number} introuvable.", file=sys.stderr)
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"Facture : {data['number']}")
        print(f"Date    : {data['date']}")
        print(f"Client  : {data['client']['name']}")
        print(f"Total   : {data['total_ttc']:.2f}€")
        print(f"Fichier : {html_path}")


def cmd_paid(args):
    json_path = INVOICES_DIR / f"{args.number}.json"
    if not json_path.exists():
        print(f"Erreur : facture {args.number} introuvable.", file=sys.stderr)
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["paid"] = True
    data["paid_date"] = datetime.now().strftime("%Y-%m-%d")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    if args.json:
        print(json.dumps({"number": args.number, "paid": True, "paid_date": data["paid_date"]}, ensure_ascii=False, indent=2))
    else:
        print(f"✓ Facture {args.number} marquée comme payée.")


def main():
    parser = argparse.ArgumentParser(description="Génération de factures HTML")
    parser.add_argument("--json", action="store_true", help="Sortie JSON")
    sub = parser.add_subparsers(dest="command")

    # generate
    p_gen = sub.add_parser("generate", help="Générer une facture")
    p_gen.add_argument("--client", required=True, help="Nom du client")
    p_gen.add_argument("--items", nargs="+", required=True, help="Items (desc:qté:prix)")
    p_gen.add_argument("--number", default=None, help="Numéro (auto si omis)")
    p_gen.add_argument("--date", default=None, help="Date (YYYY-MM-DD, today si omis)")
    p_gen.add_argument("--due-days", type=int, default=None, help="Délai de paiement en jours")
    p_gen.add_argument("--no-open", action="store_true", help="Ne pas ouvrir dans le navigateur")

    # list
    sub.add_parser("list", help="Lister les factures")

    # show
    p_show = sub.add_parser("show", help="Détails d'une facture")
    p_show.add_argument("number", help="Numéro de facture")

    # paid
    p_paid = sub.add_parser("paid", help="Marquer une facture comme payée")
    p_paid.add_argument("number", help="Numéro de facture")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmds = {
        "generate": cmd_generate,
        "list": cmd_list,
        "show": cmd_show,
        "paid": cmd_paid,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/timetrack.py

```python
#!/usr/bin/env python3
"""Time tracking pour freelances."""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path.home() / ".freelance"
TIMETRACK_FILE = DATA_DIR / "timetrack.json"
CONFIG_FILE = DATA_DIR / "config.json"


def load_data():
    if TIMETRACK_FILE.exists():
        with open(TIMETRACK_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"current": None, "entries": []}


def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(TIMETRACK_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def load_clients():
    clients_file = DATA_DIR / "clients.json"
    if clients_file.exists():
        with open(clients_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def format_duration(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    return f"{h}h{m:02d}"


def cmd_start(args):
    data = load_data()
    if data["current"]:
        proj = data["current"]["project"]
        print(f"Erreur : un timer est déjà actif pour « {proj} ».", file=sys.stderr)
        print("Utilisez 'stop' pour l'arrêter d'abord.", file=sys.stderr)
        sys.exit(1)

    now = datetime.now().isoformat()
    current = {"project": args.project, "start": now}
    if args.client:
        current["client"] = args.client
    data["current"] = current
    save_data(data)

    client_info = f" (client: {args.client})" if args.client else ""
    if args.json:
        result = {"action": "start", "project": args.project, "start": now}
        if args.client:
            result["client"] = args.client
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"▶ Timer démarré pour « {args.project} »{client_info} à {datetime.now().strftime('%H:%M')}")


def cmd_stop(args):
    data = load_data()
    if not data["current"]:
        print("Erreur : aucun timer actif.", file=sys.stderr)
        sys.exit(1)

    start = datetime.fromisoformat(data["current"]["start"])
    end = datetime.now()
    duration = (end - start).total_seconds()

    entry = {
        "project": data["current"]["project"],
        "start": data["current"]["start"],
        "end": end.isoformat(),
        "duration_seconds": round(duration),
    }
    if data["current"].get("client"):
        entry["client"] = data["current"]["client"]
    data["entries"].append(entry)
    data["current"] = None
    save_data(data)

    if args.json:
        print(json.dumps(entry, ensure_ascii=False, indent=2))
    else:
        print(f"⏹ Timer arrêté pour « {entry['project']} »")
        print(f"  Durée : {format_duration(duration)}")


def cmd_status(args):
    data = load_data()
    if not data["current"]:
        if args.json:
            print(json.dumps({"active": False}, ensure_ascii=False))
        else:
            print("Aucun timer actif.")
        return

    start = datetime.fromisoformat(data["current"]["start"])
    elapsed = (datetime.now() - start).total_seconds()

    if args.json:
        print(json.dumps({
            "active": True,
            "project": data["current"]["project"],
            "start": data["current"]["start"],
            "elapsed_seconds": round(elapsed),
        }, ensure_ascii=False, indent=2))
    else:
        print(f"▶ Timer actif : « {data['current']['project']} »")
        print(f"  Démarré à : {start.strftime('%H:%M')}")
        print(f"  Durée : {format_duration(elapsed)}")


def cmd_log(args):
    data = load_data()
    entries = data["entries"]

    # Filtrage
    if args.project:
        proj_lower = args.project.lower()
        entries = [e for e in entries if proj_lower in e["project"].lower()]
    if getattr(args, "from_date", None):
        entries = [e for e in entries if e["start"][:10] >= args.from_date]
    if args.to:
        entries = [e for e in entries if e["start"][:10] <= args.to]

    if args.json:
        print(json.dumps(entries, ensure_ascii=False, indent=2))
        return

    if not entries:
        print("Aucune entrée trouvée.")
        return

    print(f"{'Date':<12} {'Projet':<30} {'Début':<6} {'Fin':<6} {'Durée':<8}")
    print("─" * 62)
    total = 0
    for e in entries:
        start = datetime.fromisoformat(e["start"])
        end = datetime.fromisoformat(e["end"])
        dur = e.get("duration_seconds", (end - start).total_seconds())
        total += dur
        print(f"{start.strftime('%Y-%m-%d'):<12} {e['project']:<30} {start.strftime('%H:%M'):<6} {end.strftime('%H:%M'):<6} {format_duration(dur):<8}")
    print("─" * 62)
    print(f"{'Total':<50} {format_duration(total)}")


def cmd_report(args):
    data = load_data()
    config = load_config()
    entries = data["entries"]

    # Filtre par mois
    if args.month:
        entries = [e for e in entries if e["start"][:7] == args.month]
    else:
        # Mois courant
        current_month = datetime.now().strftime("%Y-%m")
        entries = [e for e in entries if e["start"][:7] == current_month]
        args.month = current_month

    # Agrégation par projet + client associé
    projects = {}
    project_clients = {}
    for e in entries:
        proj = e["project"]
        if proj not in projects:
            projects[proj] = 0
        dur = e.get("duration_seconds")
        if dur is None:
            s = datetime.fromisoformat(e["start"])
            en = datetime.fromisoformat(e["end"])
            dur = (en - s).total_seconds()
        projects[proj] += dur
        if e.get("client") and proj not in project_clients:
            project_clients[proj] = e["client"]

    total_seconds = sum(projects.values())
    total_hours = total_seconds / 3600
    default_rate = config.get("default_rate", 0)

    # Client rates lookup
    clients = load_clients()
    client_rates = {c["name"].lower(): c.get("rate", 0) for c in clients}

    if args.json:
        proj_data = {}
        for p, s in projects.items():
            h = round(s / 3600, 2)
            d = {"seconds": s, "hours": h}
            client_name = project_clients.get(p)
            if client_name:
                d["client"] = client_name
                rate = client_rates.get(client_name.lower(), 0)
                if rate:
                    d["rate"] = rate
                    d["estimated_revenue"] = round(h * rate, 2)
            proj_data[p] = d
        result = {
            "month": args.month,
            "projects": proj_data,
            "total_seconds": total_seconds,
            "total_hours": round(total_hours, 2),
        }
        if default_rate:
            result["rate"] = default_rate
            result["estimated_revenue"] = round(total_hours * default_rate, 2)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"📊 Rapport — {args.month}")
    print("─" * 65)

    if not projects:
        print("Aucune entrée pour cette période.")
        return

    for proj, secs in sorted(projects.items(), key=lambda x: -x[1]):
        hours = secs / 3600
        client_name = project_clients.get(proj)
        rate = client_rates.get(client_name.lower(), 0) if client_name else 0
        rate_info = f"  → {rate}€/h ≈ {rate * hours:.0f}€" if rate else ""
        print(f"  {proj:<30} {format_duration(secs):>8}  ({hours:.1f}h){rate_info}")

    print("─" * 65)
    print(f"  {'Total':<30} {format_duration(total_seconds):>8}  ({total_hours:.1f}h)")

    if default_rate:
        revenue = total_hours * default_rate
        print(f"\n  💰 Taux horaire : {default_rate}€/h")
        print(f"  💰 Revenu estimé : {revenue:.2f}€")


def main():
    parser = argparse.ArgumentParser(description="Time tracking freelance")
    parser.add_argument("--json", action="store_true", help="Sortie JSON")
    sub = parser.add_subparsers(dest="command")

    # start
    p_start = sub.add_parser("start", help="Démarrer un timer")
    p_start.add_argument("project", help="Nom du projet")
    p_start.add_argument("--client", default=None, help="Client associé")

    # stop
    sub.add_parser("stop", help="Arrêter le timer")

    # status
    sub.add_parser("status", help="État du timer")

    # log
    p_log = sub.add_parser("log", help="Journal des entrées")
    p_log.add_argument("--from", dest="from_date", default=None, help="Date début (YYYY-MM-DD)")
    p_log.add_argument("--to", default=None, help="Date fin (YYYY-MM-DD)")
    p_log.add_argument("--project", default=None, help="Filtrer par projet")

    # report
    p_report = sub.add_parser("report", help="Rapport mensuel")
    p_report.add_argument("--month", default=None, help="Mois (YYYY-MM)")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmds = {
        "start": cmd_start,
        "stop": cmd_stop,
        "status": cmd_status,
        "log": cmd_log,
        "report": cmd_report,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

