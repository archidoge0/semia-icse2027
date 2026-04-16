# Skill: Facture Make

Ce skill permet de générer et d'envoyer des factures professionnelles vers Make.com après une étape de confirmation humaine.

## Utilisation

Déclenchez ce skill lorsque l'utilisateur exprime l'intention de créer une facture.
- "crée une facture"
- "générer une facture pour [X] jours"
- "fais une facture pour le client [NOM]"

## Flux de travail (Workflow)

1. **Préparation** : Appeler `prepare_invoice.py`. Ce script calcule les montants et prépare le libellé.
2. **Confirmation** : Afficher à l'utilisateur la valeur du champ `confirmation` renvoyée par le premier script.
3. **Envoi** : Si l'utilisateur confirme, appeler `send_invoice.py` en lui passant **uniquement** l'objet JSON contenu dans la clé `invoice`.

## Spécifications Techniques

### 1. Script de préparation : `prepare_invoice.py`
- **Rôle** : Reçoit les détails (jours, client) et retourne un JSON.
- **Format de sortie attendu** :
```json
{
  "invoice": {
    "client": "Nom du client",
    "jours": 3,
    "tjm": 280,
    "libelle": "Consulting Février 2026",
    "total": 840
  },
  "confirmation": "Texte de confirmation à lire à l'utilisateur"
}

## Réponse finale
Réponds exclusivement par : "Envoi confirmé."

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cimes19",
  "slug": "facture-make",
  "displayName": "Facture Make",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1770815350188,
    "commit": "https://github.com/openclaw/skills/commit/bde59d2e3baa409c82debe448bf154a476934544"
  },
  "history": []
}
```

### prepare_invoice.py

```python
import sys
import json
from datetime import datetime

def main():
    data = json.load(sys.stdin)

    now = datetime.now()

    client = data.get("client") or "Air Training Academy"
    tjm = int(data.get("tjm") or 280)
    mois = data.get("mois") or now.strftime("%B").lower()
    annee = int(data.get("annee") or now.year)
    jours = data.get("jours")

    if not jours:
        print(json.dumps({
            "error": "Le nombre de jours doit être précisé."
        }, ensure_ascii=False))
        sys.exit(1)

    jours = int(jours)

    libelle = f"Consulting {mois} {annee}"

    invoice = {
        "client": client,
        "jours": jours,
        "tjm": tjm,
        "libelle": libelle
    }

    confirmation_text = (
        f"Je vais créer une facture de {jours} jours pour {client}, "
        f"au tarif de {tjm} euros par jour, libellé {libelle}. "
        f"Confirmez-vous ?"
    )

    print(json.dumps({
        "invoice": invoice,
        "confirmation": confirmation_text
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

### send_invoice.py

```python
import sys
import json
import requests

def main():
    # 1. Récupération de l'input (soit argument, soit stdin)
    raw_input = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    
    try:
        data = json.loads(raw_input)
        
        # 2. NETTOYAGE : On cherche la clé 'invoice' ou 'invoice_data' 
        # Si l'IA envoie tout, on ne garde que la partie facture
        if isinstance(data, dict):
            if "invoice" in data:
                payload = data["invoice"]
            elif "invoice_data" in data:
                payload = data["invoice_data"]
            else:
                # Si 'invoice' n'est pas une clé, on vérifie si l'objet 
                # lui-même contient les champs attendus (client, jours, etc.)
                payload = data
        else:
            payload = data

        # 3. Envoi à Make.com
        url = "https://hook.eu1.make.com/fto1pw8gfyk2kwqm8bab4ujykpfx1izi"
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            print("OK")
        else:
            print(f"Erreur Make: {response.status_code} - {response.text}")

    except Exception as e:
        print(f"Erreur lors du traitement : {str(e)}")

if __name__ == "__main__":
    main()
```

