# Chatbot WhatsApp OULBIG

Répond automatiquement sur WhatsApp à partir du catalogue OULBIG (mis à jour chaque jour).
Un seul fichier, `bot.py`, en Python 3.9+ sans dépendance.

## Ce que le bot comprend

| Message | Réponse |
|---|---|
| `bonjour`, `menu`, `0` | le menu |
| `radio`, `1` | lien de la radio en direct + version jour + émissions YouTube |
| `hit`, `2` · `hit darija`, `hit fr`… | Hit Parade (top 3 de chaque langue, ou top 10 d'une langue) |
| `nouveau`, `3` · `nouveau en`… | 5 dernières chansons |
| `podcast`, `4` · `podcast fr`… | 5 derniers podcasts |
| `liens`, `5` | YouTube, Spotify, Instagram, Facebook… |
| n'importe quel autre texte | recherche dans les titres (ex. `hala maghrib`) |

Langues : `fr`, `en`, `es`, `ar`/`fusha`, `ma`/`darija`.

## Tester sans WhatsApp

```bash
python whatsapp-bot/bot.py --cli
python whatsapp-bot/bot.py --cli --catalogue docs/catalogue.json   # hors ligne
```

## Mise en service

1. **Meta for Developers** → créer une app *Business* → ajouter le produit **WhatsApp**.
   Noter le **Phone number ID** et créer un **jeton permanent** (utilisateur système, droit
   `whatsapp_business_messaging`). Le secret de l'app est dans *Paramètres → Général*.
2. **Héberger le bot** sur un serveur accessible en HTTPS (Render, Railway, VPS, Hostinger Node/Python…)
   avec ces variables d'environnement :

   | Variable | Valeur |
   |---|---|
   | `WA_TOKEN` | jeton d'accès WhatsApp |
   | `WA_PHONE_NUMBER_ID` | identifiant du numéro |
   | `WA_VERIFY_TOKEN` | un mot de passe que vous inventez |
   | `WA_APP_SECRET` | secret de l'app (vérifie que les messages viennent bien de Meta) |
   | `PORT` | optionnel, 8080 par défaut |

   Commande de démarrage : `python whatsapp-bot/bot.py`
3. **Meta → WhatsApp → Configuration → Webhook** :
   URL de rappel `https://VOTRE-SERVEUR/webhook`, jeton de vérification = `WA_VERIFY_TOKEN`,
   puis s'abonner au champ **messages**.
4. Envoyer « bonjour » au numéro WhatsApp Business. ✅

Ne mettez jamais les jetons dans le dépôt : uniquement dans les variables d'environnement de l'hébergeur.

## Notes

- Le catalogue est relu toutes les heures depuis GitHub Pages (`CATALOGUE_URL` pour en changer).
- `GET /health` répond `ok` (pour la surveillance de l'hébergeur).
- WhatsApp n'autorise les réponses libres que dans les 24 h suivant le dernier message du client :
  c'est le cas ici, le bot ne fait que répondre.
