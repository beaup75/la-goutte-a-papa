# Publication contrôlée de Mes recettes préférées

## Procédure
1. Modifier et publier le site de prévisualisation, puis vérifier que son déploiement GitHub Pages est réussi.
2. Tester la connexion, la recherche, les filtres, les collections et l'icône cocktail dans le navigateur.
3. Dans le dépôt `beaup75/la-goutte-a-papa`, ouvrir **Actions > Promouvoir application validee > Run workflow**, branche `main`.
4. Le workflow télécharge le HTML réellement publié en prévisualisation et toutes les ressources locales liées par `src` ou `href`, y compris les sous-dossiers. Il refuse une page incomplète, l'absence de favicon, des ressources manquantes ou un JavaScript invalide.
5. Il copie les fichiers **sans reconstruire l'application**, vérifie leurs empreintes SHA-256 et enregistre `.publication-checksums.sha256` avec le commit de production.
6. Vérifier la réussite de l'exécution GitHub Actions et du déploiement du site officiel, puis tester les mêmes parcours. La production doit présenter la même interface que la prévisualisation.

## Protections et limites
- Publication déclenchée manuellement uniquement. Le job utilise l'environnement GitHub `production`; configurer ses règles d'approbation dans Settings > Environments si souhaité et disponible.
- Aucun changement aux données Supabase. Les sessions et préférences locales restent propres à chaque domaine.
- Les ressources non référencées par le HTML ne sont pas copiées; les anciens fichiers inutilisés ne sont pas supprimés automatiquement.
- Le workflow capture la version publique disponible **au moment du lancement**, pas un artefact épinglé à un SHA. Éviter de publier une nouvelle prévisualisation pendant la promotion.
- Les vérifications de fichiers et de syntaxe ne remplacent pas les essais fonctionnels dans le navigateur.
- Pour revenir en arrière, restaurer le commit GitHub précédent de production.
