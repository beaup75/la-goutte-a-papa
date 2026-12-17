# Publication contrôlée de Mes recettes préférées

1. Modifier le dépôt de prévisualisation, puis vérifier son déploiement GitHub Pages et ses fonctionnalités.
2. Une fois la version approuvée, ouvrir le dépôt de production > Actions > **Promouvoir application validee** > Run workflow.
3. Le workflow télécharge le HTML réellement servi par le site de prévisualisation ainsi que toutes les ressources locales référencées par `src` et `href` (y compris dans les sous-dossiers).
4. Il valide les marqueurs essentiels, les ressources et la syntaxe JavaScript avant de commettre les fichiers en production. Aucun code applicatif n'est reconstruit.
5. Vérifier le commit de production, le site GitHub Pages, le favicon, la connexion, la recherche et les collections.

Sécurité : promotion manuelle seulement; environnement `production` utilisable avec règles de protection GitHub; aucun changement aux données Supabase. Les sessions et préférences locales restent propres à chaque origine. Les ressources non référencées par le HTML ne sont pas copiées; les anciens fichiers inutilisés ne sont pas supprimés. Une version figée par SHA/artéfact et une comparaison automatisée des fichiers après déploiement restent des améliorations à prévoir pour garantir une reproductibilité complète.
