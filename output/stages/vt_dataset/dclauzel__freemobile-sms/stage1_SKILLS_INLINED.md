---
name: freemobile-sms
description: Envoyer des SMS à ton humain via Free Mobile
license: FPC (Fais pas chier), https://clauzel.eu/FPC/
compatibility: nécessite abonnement Free Mobile, python, accès à internet
metadata: {"author": "https://Damien.Clauzel.eu", "version": "0.1", "openclaw": {"emoji": "💬", "homepage": "https://github.com/dClauzel/freemobile-sms", "requires": {"bins": ["python3"], "env": ["FREEMOBILE_SMS_USER", "FREEMOBILE_SMS_API_KEY"], "install": [{"id": "brew", "kind": "brew", "formula": "python3", "bins": ["python3"], "label": "Installe python3 CLI (brew)"}]}, "primaryEnv": "FREEMOBILE_SMS_API_KEY"}}
allowed-tools: Bash(python3:*)
---

# Envoyer des SMS à ton humain

## Quand utiliser cette skill

Utilise cette skill quand tu veux envoyer un SMS à ton humain.

## Exemple d’utilisation

- `scripts/FreeMobile_sms.py --message "Ton rendez-vous chez le dentiste est dans 1 heure" --timeout 15`

## Configuration

Le script d’envoi de SMS utilises ces variables d’environnement. Tu n’as rien à faire en plus.

- `FREEMOBILE_SMS_USER` : identifiant Free Mobile
- `FREEMOBILE_SMS_API_KEY` : clé API

## Limitations

- Maximum 200-250 SMS/jour (limite Free Mobile)
- 160 caractères par SMS
- Délai minimal 10 secondes entre envois
- Envoi uniquement vers le numéro de l’abonné Free Mobile


## Documentation

Consulte la [documentation](references/REFERENCE.md) pour les détails.

## [Additional Markdown]

### references/REFERENCE.md

# Documentation de Free Mobile pour l’envoi de SMS

- [Docmentation pour les abonnés Free Mobile](https://mobile.free.fr/account/mes-options/notifications-sms)

---

## Notifications par SMS

Envoyez des notifications par SMS sur votre propre mobile via n'importe quel équipement connecté à internet.


Vous pouvez, par exemple, configurer une centrale d'alarme ou un NAS (type Synology) à votre domicile de telle sorte qu'ils envoient un SMS sur votre téléphone Free Mobile lorsqu'un événement se produit.

*Ce service n'est PAS fait pour créer des listes de diffusion, c'est à dire envoyer des SMS à un groupe de personnes.*

L'envoi du SMS se fait en appelant le lien suivant : `https://smsapi.free-mobile.fr/sendmsg`

avec les paramètres suivants :

- `user` : votre login
- `pass` : votre clé d'identification générée automatiquement par notre service
- `msg` : le contenu du SMS encodé sous forme d'url (Percent-encoding)


Exemple : Envoyer le message "Hello World !" sur votre mobile :

`https://smsapi.free-mobile.fr/sendmsg?user=12345678&pass=XXXXXXXXXXXXXX&msg=Hello%20World%20!`

Vous pouvez également, si vous le préférez, envoyer les paramètres en POST.
Dans ce cas, le contenu du message n'a pas besoin d'être encodé. 

Le code de retour HTTP indique le succès ou non de l'opération :

- `200` : Le SMS a été envoyé sur votre mobile.
- `400` : Un des paramètres obligatoires est manquant.
- `402` : Trop de SMS ont été envoyés en trop peu de temps.
- `403` : Le service n'est pas activé sur l'Espace Abonné, ou login / clé incorrect.
- `500` : Erreur côté serveur. Veuillez réessayer ultérieurement.

*Votre clé d'identification est propre à votre ligne et change à chaque activation de l'option. Ne la communiquez pas à une tierce personne.*

Prix de l'option : Offerte 


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dclauzel",
  "slug": "freemobile-sms",
  "displayName": "Free Mobile SMS",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770986068435,
    "commit": "https://github.com/openclaw/skills/commit/f44bacccb2084b121a35186d8b88ffea7e60914d"
  },
  "history": []
}
```

### scripts/FreeMobile_sms.py

```python
#!/usr/bin/env python3


"""
Script d’envoi de SMS via l’API Free Mobile
Usage: ./FreeMobile_sms.py -m "votre message"

Authentification via variables d’environnement :
  FREEMOBILE_SMS_USER : identifiant Free Mobile
  FREEMOBILE_SMS_API_KEY  : clé API
"""

import argparse
import os
import sys
import requests


def send_sms(user, api_key, message, timeout=10):
    """
    Envoie un SMS via l’API Free Mobile

    Returns:
        tuple: (success: bool, status_code: int, message: str)
    """
    url = "https://smsapi.free-mobile.fr/sendmsg"

    # Limite de longueur SMS
    if len(message) > 160:
        print(f"Avertissement: message tronqué à 160 caractères", file=sys.stderr)
        message = message[:160]

    params = {
        'user': user,
        'pass': api_key,
        'msg': message
    }

    try:
        response = requests.get(url, params=params, timeout=timeout)

        # Analyse du code de retour
        if response.status_code == 200:
            return True, 200, "200 : SMS envoyé avec succès"
        elif response.status_code == 400:
            return False, 400, "400 : Paramètre manquant ou invalide"
        elif response.status_code == 402:
            return False, 402, "402 : Quota SMS dépassé ou option désactivée"
        elif response.status_code == 403:
            return False, 403, "403 : Clé API incorrecte"
        elif response.status_code == 500:
            return False, 500, "500 : Erreur serveur Free Mobile"
        else:
            return False, response.status_code, f"Erreur HTTP {response.status_code}"

    except requests.exceptions.Timeout:
        return False, 0, f"Timeout après {timeout}s"
    except requests.exceptions.ConnectionError:
        return False, 0, "Erreur de connexion réseau"
    except Exception as e:
        return False, 0, f"Erreur: {str(e)}"


def main():
    parser = argparse.ArgumentParser(
        description='Envoi de SMS via l’API Free Mobile',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  %(prog)s -m "Serveur démarré"
  %(prog)s --message "Alerte CPU haute" --timeout 15

Configuration requise:
  export FREEMOBILE_SMS_USER="12345678"
  export FREEMOBILE_SMS_API_KEY="VotreClé"

Limites API Free Mobile:
  - 200-250 SMS/jour maximum
  - 160 caractères max par SMS
  - Uniquement vers votre numéro Free Mobile
  - Espacer les envois d’au moins 10 secondes
        """
    )

    parser.add_argument('-m', '--message', required=True, help='Message à envoyer')
    parser.add_argument('-t', '--timeout', type=int, default=10, help='Timeout requête HTTP (défaut: 10s)')

    args = parser.parse_args()

    # Récupération des identifiants depuis variables d’environnement
    user = os.environ.get('FREEMOBILE_SMS_USER')
    api_key = os.environ.get('FREEMOBILE_SMS_API_KEY')

    if not user or not api_key:
        print("Erreur: Variables d’environnement manquantes", file=sys.stderr)
        print("", file=sys.stderr)
        print("Définissez les variables suivantes :", file=sys.stderr)
        print("  export FREEMOBILE_SMS_USER=\"votre_identifiant\"", file=sys.stderr)
        print("  export FREEMOBILE_SMS_API_KEY=\"votre_clé_api\"", file=sys.stderr)
        print("", file=sys.stderr)
        print("Ces identifiants sont disponibles sur :", file=sys.stderr)
        print("  mobile.free.fr > Mes options > Notifications par SMS", file=sys.stderr)
        sys.exit(1)

    # Envoi du SMS
    success, code, msg = send_sms(user, api_key, args.message, args.timeout)

    if success:
        print(msg)
        sys.exit(0)
    else:
        print(f"Échec: {msg} (code {code})", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

