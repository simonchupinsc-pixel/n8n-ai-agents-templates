# Guide de configuration

Ce guide regroupe les placeholders, onglets et colonnes attendus par les workflows. Les noms de colonnes sont sensibles aux accents et à la casse : recopiez-les exactement.

## Remplacements obligatoires

Recherchez dans chaque workflow importé :

- les identifiants commençant par `VOTRE_ID_…` ;
- les adresses en `@exemple.fr` ;
- les credentials vides ou génériques ;
- les noms d’onglets qui ne correspondent pas encore à vos feuilles.

Testez toujours avec des données fictives et des destinataires internes avant d’activer un envoi automatique.

## G01 — Capture et répartition des leads

- Placeholder : `VOTRE_ID_FEUILLE_FORMULAIRE`
- Onglet lu : `Réponses au formulaire 1`
- Onglet écrit : `Attributions`
- Colonnes écrites : `Horodateur`, `Nom`, `Entreprise`, `Email`, `Commercial`
- À modifier dans le code : la liste des commerciaux et leurs adresses e-mail.

## G02 — Scoring des leads

- Placeholder : `VOTRE_ID_FEUILLE_PROSPECTS`
- Onglet : `Prospects`
- Colonnes attendues : `Poste`, `Taille (salariés)`, `Pages_vues`, `Emails_ouverts`, `Email`
- Clé de mise à jour : `Email`
- Alerte : score supérieur ou égal à 80.
- À modifier : l’adresse du commercial destinataire de l’alerte.

## G03 — Séquence de relance par e-mail

- Placeholder : `VOTRE_ID_FEUILLE_RELANCES`
- Onglet : `Démos`
- Le workflow utilise notamment le prénom et l’adresse e-mail de la personne relancée.
- Vérifiez les délais, le contenu des messages et la condition d’arrêt avant activation.
- N’envoyez de relances qu’aux personnes pour lesquelles vous disposez d’une base légale adaptée.

## G04 — Copie et normalisation des contacts

- Placeholders : `VOTRE_ID_FEUILLE_SOURCE`, `VOTRE_ID_FEUILLE_COPIE`
- Onglet lu et écrit : `Contacts`
- Clé de mise à jour : `Email`
- Normalisations prévues : e-mails en minuscules, noms avec majuscule initiale et téléphones sans espaces.

## G05 — Alertes pipeline et rapport hebdomadaire

- Placeholder : `VOTRE_ID_FEUILLE_PIPELINE`
- Onglet : `Pipeline`
- Colonnes attendues : `Affaire`, `Montant`, `Étape`, `Dernière_activité`, `Commercial`
- Format de date attendu : `AAAA-MM-JJ`
- À modifier : l’adresse destinataire des alertes et du rapport.

## G07 — Lecture des réponses clients avec IA

- Placeholder : `VOTRE_ID_FEUILLE_DEVIS`
- Onglet : `Devis`
- Le workflow associe l’expéditeur au dernier devis en attente correspondant.
- Colonnes écrites : `Référence`, `Réponse_client`, `Intention`, `Résumé`, `Action_suggérée`, `Date_réponse`
- Clé de mise à jour : `Référence`
- À modifier : l’adresse de la personne à prévenir et le credential Anthropic.

## G08 — Création de devis rapide avec IA

- Placeholder : `VOTRE_ID_FEUILLE_DEVIS`
- Onglet : `Devis`
- Colonnes écrites : `Référence`, `Client`, `Email`, `Projet`, `Montant`, `Statut`, `Date_envoi`
- Le formulaire n8n doit être adapté à votre identité visuelle et à vos champs réels.
- Vérifiez le montant, les conditions et le destinataire avant tout envoi à un client.

## G09 — Demande d’avis Google après paiement

- Placeholder : `VOTRE_ID_FEUILLE_DEVIS`
- Onglet : `Devis`
- Le workflow sélectionne les devis payés depuis au moins deux jours sans demande d’avis déjà envoyée.
- Colonnes écrites : `Référence`, `Avis_demandé`
- Clé de mise à jour : `Référence`
- Remplacez le lien d’avis d’exemple par le lien officiel de votre établissement.

## Triage de tickets par webhook

- Route : `POST /ticket-triage`
- Modèle configuré dans le fichier : `claude-sonnet-4-20250514`
- Sortie attendue : catégorie, priorité, résumé et réponse suggérée dans un JSON structuré.
- Avant production : ajoutez une authentification au webhook, limitez la taille des requêtes et journalisez les erreurs sans conserver de données sensibles inutiles.

## Réponse e-mail assistée avec validation

Ce workflow avancé combine IMAP, résumé, recherche vectorielle Qdrant, génération de réponse et validation humaine avant envoi.

Credentials à configurer :

- IMAP pour recevoir les e-mails ;
- SMTP pour envoyer la réponse validée ;
- Gmail pour l’étape « Send and wait for response » ;
- OpenAI ou OpenRouter pour les modèles ;
- Qdrant pour la base vectorielle.

Avant activation :

1. Créez et alimentez votre propre collection Qdrant avec des documents validés.
2. Remplacez l’adresse d’exemple par votre adresse de validation.
3. Vérifiez les modèles sélectionnés et leurs coûts.
4. Testez le parcours complet avec une boîte de test.
5. Conservez la validation humaine tant que la qualité des réponses n’est pas démontrée sur vos cas réels.
