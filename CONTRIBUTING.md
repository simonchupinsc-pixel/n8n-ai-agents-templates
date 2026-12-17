# Contribuer

Merci de contribuer aux modèles d’automatisation D’Click.

## Avant d’ouvrir une pull request

1. Exportez le workflow depuis n8n au format JSON.
2. Retirez tous les secrets et données personnelles :
   - clés API, mots de passe et jetons ;
   - identifiants de credentials ;
   - adresses e-mail réelles ;
   - identifiants Google Sheets, Drive ou CRM ;
   - noms de clients et contenus de conversations réelles.
3. Remplacez les valeurs propres à votre environnement par des placeholders explicites, par exemple `VOTRE_ID_FEUILLE_DEVIS` ou `contact@exemple.fr`.
4. Donnez au fichier un nom clair, en minuscules, sans espaces, avec l’extension `.json`.
5. Documentez le déclencheur, les services requis, les placeholders et les colonnes attendues dans `README.md` et, si nécessaire, `docs/configuration.md`.
6. Testez l’import dans une instance n8n de test avec des données fictives.
7. Lancez la validation locale :

```bash
python3 scripts/validate_workflows.py
```

## Qualité des workflows

- Gardez les workflows inactifs par défaut lorsqu’ils envoient des messages ou modifient des données.
- Préférez une validation humaine pour les actions visibles par un client.
- Expliquez les hypothèses importantes dans des sticky notes concises.
- Évitez les doublons : un même workflow ne doit être publié qu’une seule fois.
- Ne promettez pas qu’un modèle est « prêt pour la production » sans tests adaptés au contexte d’utilisation.

## Pull requests

Décrivez dans la pull request :

- le problème résolu ;
- les services et credentials nécessaires ;
- les placeholders à remplacer ;
- les tests effectués ;
- les limites connues.

En contribuant, vous acceptez que votre contribution soit distribuée sous la licence MIT du dépôt.
