# Modèles d’automatisation n8n — D’Click

Collection de workflows n8n open source maintenue par **D’Click** pour automatiser des tâches commerciales et administratives : capture et scoring de leads, relances, suivi de pipeline, réponses clients, création de devis et demandes d’avis.

Les modèles sont fournis comme points de départ. Avant toute activation, remplacez les identifiants et adresses d’exemple, connectez vos propres credentials, puis testez chaque workflow avec des données fictives.

## Workflows inclus

| Fichier | Usage | Déclencheur | Services principaux |
| --- | --- | --- | --- |
| `n8n-gratuit-01-capture-leads.json` | Répartir les nouveaux leads entre commerciaux et enregistrer l’attribution | Google Sheets | Google Sheets, Gmail |
| `n8n-gratuit-02-scoring-leads.json` | Calculer un score de prospect et alerter lorsqu’il atteint 80 points | Horaire | Google Sheets, Gmail |
| `n8n-gratuit-03-relance-email.json` | Envoyer une séquence de relance après une démonstration | Google Sheets | Google Sheets, Gmail |
| `n8n-gratuit-04-copie-feuille.json` | Copier et normaliser des contacts entre deux feuilles | Toutes les 10 minutes | Google Sheets |
| `n8n-gratuit-05-alertes-rapport.json` | Signaler les affaires sans activité et envoyer un rapport hebdomadaire | Horaire et hebdomadaire | Google Sheets, Gmail |
| `n8n-gratuit-07-reponses-clients-ia.json` | Associer une réponse client à un devis et en extraire l’intention | Gmail | Gmail, Google Sheets, Anthropic |
| `n8n-gratuit-08-creation-devis-ia.json` | Générer une référence, rédiger un e-mail d’accompagnement et enregistrer un devis | Formulaire n8n | Gmail, Google Sheets, Anthropic |
| `n8n-gratuit-09-demande-avis.json` | Demander un avis après le paiement d’un devis | Quotidien | Google Sheets, Gmail |
| `ticket-triage-json-agent-workflow.json` | Classer une demande d’assistance et produire un JSON structuré | Webhook `POST /ticket-triage` | Anthropic |
| `AI-powered email processing autoresponder and response approval (Yes_No).json` | Résumer un e-mail, préparer une réponse avec RAG et demander une validation | IMAP | IMAP, SMTP, Gmail, OpenAI/OpenRouter, Qdrant |

La numérotation `G01` à `G09` est conservée telle qu’elle existe dans les workflows ; il n’y a actuellement pas de modèle `G06` publié.

## Prérequis

- Une instance n8n récente, auto-hébergée ou sur n8n Cloud.
- Les comptes et credentials correspondant au workflow choisi : Google Sheets, Gmail, Anthropic, OpenAI/OpenRouter, IMAP/SMTP ou Qdrant.
- Des feuilles Google Sheets préparées avec les onglets et colonnes décrits dans [le guide de configuration](docs/configuration.md).

Aucun credential réel n’est fourni dans ce dépôt. Les champs d’identifiant des credentials sont volontairement vides ou génériques dans les modèles nettoyés.

## Importer un workflow

1. Téléchargez le fichier `.json` souhaité.
2. Dans n8n, créez un nouveau workflow.
3. Ouvrez le menu **⋯**, puis **Import from File…**.
4. Sélectionnez le fichier téléchargé.
5. Remplacez tous les placeholders, notamment les valeurs commençant par `VOTRE_ID_…` et les adresses en `@exemple.fr`.
6. Ouvrez chaque nœud demandant un credential et sélectionnez votre propre compte.
7. Vérifiez les noms d’onglets, les colonnes et les destinataires.
8. Lancez un test manuel avec des données fictives.
9. Activez le workflow seulement après avoir contrôlé les e-mails, écritures dans les feuilles et appels aux modèles d’IA.

## Sécurité et données personnelles

- Ne commitez jamais de clé API, mot de passe, jeton OAuth, identifiant de credential personnel ou fichier `.env`.
- Gardez les workflows qui envoient des e-mails inactifs pendant les tests.
- Vérifiez le consentement et la base légale avant toute relance commerciale.
- Limitez les données envoyées aux modèles d’IA à ce qui est nécessaire au traitement.
- Conservez une validation humaine pour les réponses, devis et décisions ayant un impact client.
- Protégez les webhooks publics avant un usage en production, par exemple avec une authentification adaptée à votre instance n8n.

## Validation du dépôt

Le script suivant vérifie que les workflows sont des JSON valides, qu’ils contiennent des nœuds et des connexions, qu’aucun identifiant de credential réel n’est présent et qu’aucun fichier dupliqué n’est publié :

```bash
python3 scripts/validate_workflows.py
```

La même validation est exécutée par GitHub Actions à chaque push et pull request.

## Contribuer

Les corrections et nouveaux modèles sont bienvenus. Consultez [CONTRIBUTING.md](CONTRIBUTING.md) avant d’ouvrir une pull request. Pour signaler un problème de sécurité sans publier de secret, consultez [SECURITY.md](SECURITY.md).

## À propos de D’Click

D’Click conçoit des automatisations pour aider les entreprises à réduire les tâches répétitives et à mieux suivre leurs demandes clients : [dclick.lovable.app](https://dclick.lovable.app).

## Licence

Ce projet est distribué sous licence MIT. Consultez le fichier [LICENSE](LICENSE).
