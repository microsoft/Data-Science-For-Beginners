# Validation du cours en anglais

Le cours comprend des exemples de référence exécutables, des exercices destinés aux étudiants volontairement incomplets
et des activités nécessitant un navigateur, un tableur, R ou un compte Azure.
Ils nécessitent des vérifications différentes. Une importation Python réussie ou une compilation JavaScript
réussie ne prouve pas que toutes les leçons fonctionnent.

Commencez par [INSTALLATION.md](INSTALLATION.md) . Utilisez un environnement Python isolé
et le profil de dépendances inclus dans le dépôt. Le profil local est distinct du profil
[du SDK Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Le parcours cloud reste consacré à l'apprentissage automatique classique sur données tabulaires dans Azure ML Studio
et avec le SDK v2 ; il ne s'agit pas d'une migration vers une autre plateforme d'IA.

## Périmètre limité à l'anglais

`scripts/english-manifest.json` identifie les ressources de leçon et de livraison en anglais
. `scripts/python-assets.json` classe les notebooks selon leur rôle et leurs conditions
d'exécution. Incluez le catalogue de quiz anglais rédigé sous
`quiz-app/src/assets/translations/en`; excluez tous les catalogues non anglais,
la racine,/les arbres de traduction imbriqués et les répertoires `translated_images`.
Générés `artifacts` sont exclus afin que les résultats de validation locaux ne soient
pas comptabilisés comme du contenu pédagogique.

Ne remplissez pas les TODO des étudiants dans le seul but d'obtenir une exécution réussie. Ne corrigez pas le
formulaire HTML délibérément erroné du devoir préparatoire comme s'il s'agissait de la
solution de référence. Ne modifiez pas les sections de traduction générées dans les fichiers racine.
Lorsque vous ajoutez une ressource en anglais, mettez à jour son inventaire et ses tests d'acceptation.

## Exemples Python locaux

Depuis la racine du dépôt :

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Les tests d'exemple lancent les scripts depuis la racine du dépôt, leur propre répertoire
et un répertoire sans lien ; ils vérifient des résultats significatifs et six véritables fichiers
PNG. Ils couvrent également la redirection de la sortie sous Windows ainsi que les modes
interactif/et non interactif du flux de travail sur les oiseaux. Les fichiers générés restent dans un répertoire temporaire.

Le profil verrouillé a été résolu sur Windows/avec Python 3.13 ; les dépendances réservées à Windows
sont indiquées comme telles. L'intégration continue l'installe dans de nouveaux environnements Linux et Windows
pour la référence pédagogique exacte CPython 3.13.5 et les versions de maintenance actuelles de/Python 3.12 et
3.13. L'ancienne référence n'est pas une recommandation de mise à jour de sécurité ; consultez
[INSTALLATION.md](INSTALLATION.md). Consignez la version réelle de l'interpréteur et le
résultat de chaque tâche plutôt que de déduire la compatibilité d'une autre exécution locale.
`requirements.in` documente les plages de dépendances directes ; les responsables de maintenance doivent résoudre
et tester les changements délibérément, plutôt que de supprimer les contraintes de tout l'environnement pour corriger
un seul paquet. Ce profil pédagogique verrouille pandas à la version 2.3. Une tâche distincte sous Linux/CPython 3.13.5
met à niveau uniquement pandas vers la version actuelle de la branche 3.x et exécute les mêmes vérifications
sans modifier le fichier de verrouillage pédagogique. Indiquez séparément la version de pandas et le
résultat réels de cette tâche.

## Notebooks avec noyau neuf

Commencez par valider la structure et indiquer le rôle de chaque ressource :

```console
python scripts/validate_notebooks.py
```

Exécutez les notebooks Python locaux de référence qui ont été vérifiés :

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Utilisez `--only <path-fragment>` pour une nouvelle exécution ciblée. Le lanceur utilise le noyau de cet interpréteur,
et non un noyau Jupyter quelconque installé par l'utilisateur. Il copie les ressources de support dans un répertoire temporaire, exécute
chaque notebook depuis l'emplacement qui lui est déclaré, limite la durée d'exécution des cellules et écrit les notebooks exécutés ainsi que les rapports
à l'extérieur `notebook-results.json`
du dépôt. Il n'écrit jamais les résultats d'exécution dans les sources des leçons.

Les erreurs inattendues font échouer l'exécution. L'exception pédagogique délibérée de la leçon de préparation des données
est identifiée par cellule et type d'exception ; cela n'autorise pas
toutes les erreurs. Les cellules shell d'installation sont rejetées dans le parcours/d'exécution local. Installez les dépendances avant d'exécuter l'analyse.
local.

Indiquez **réussi**, **échoué**, **bloqué**, **exercice intentionnel**, ou
**validation structurelle réussie** avec exactitude. Une validation structurelle réussie ne constitue pas une preuve d'exécution.
Les entrées de notebooks cloud et R restent bloquées dans le lanceur Python tant que leurs contrôles
distincts n'ont pas été effectués. `--require-all` renvoie un échec si une entrée de référence est
encore bloquée ; la commande locale habituelle ne vérifie volontairement que son périmètre local
déclaré.

## Graphiques, R, bases de données et devoirs

Après avoir exécuté un notebook de visualisation, examinez ses graphiques ainsi que son statut de sortie :
les unités, les libellés, l'agrégation, les légendes, les avertissements relatifs aux groupes peu représentés et les conclusions doivent
correspondre aux données. Une image non vide ne suffit pas à établir qu'un graphique est correct.

Suivez le [guide R en anglais](3-Data-Visualization/R/README.md) dans un véritable environnement R
. Les résultats Python et les images historiques ne valident pas le code R. Exécutez
les exemples ne nécessitant pas d'installation avec `Rscript --vanilla`, puis examinez les graphiques générés.

Validez les exemples SQL à l'aide de nouvelles données de test locales et de la base
de données d'aéroport fournie, y compris les nombres de lignes attendus après jointure. Les exercices sur tableur nécessitent une véritable
application de tableur ou un moteur de calcul compatible ; l'intégrité ZIP ne permet pas
de confirmer l'exactitude des formules ou des graphiques. N'activez pas les macros du classeur uniquement
pour examiner une leçon sur les formules. Suivez le barème de chaque devoir pour les analyses ouvertes
au lieu d'exiger des conclusions identiques de la part des apprenants.

### Recalcul et rendu des feuilles de calcul

Le contrôle reproductible des feuilles de calcul exige que LibreOffice Calc et les outils
Poppler (`pdftotext` soient installés `pdftoppm`). Il utilise des copies jetables du classeur financier de la leçon 6 et du classeur de communication de la leçon 16 :
il s'appuie sur des copies jetables du classeur financier de la leçon 6 et du classeur de communication de la leçon 16 :

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Le lanceur supprime les résultats de formule mis en cache, demande à Calc de recalculer et vérifie
les calculs du bénéfice brut et de la moyenne. Il modifie les valeurs d'entrée dans des copies séparées
pour vérifier que les formules et les séries des graphiques sont mises à jour. Il convertit également les
graphiques de communication en PDF et PNG et vérifie les libellés attendus.
Les rapports et les classeurs jetables sont enregistrés sous
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; les hachages des classeurs sources
doivent rester inchangés.

L'absence d'un moteur renvoie le code de sortie 2 et indique un état **bloqué,**, pas réussi. Une réussite de Calc en mode sans interface
confirme la compatibilité des calculs et du rendu, mais pas le comportement de l'interface utilisateur de Microsoft
Excel. Consignez séparément une démonstration dans Excel pour la saisie de formules,
la modification des données graphiques et l'observation des valeurs et libellés obtenus.

### Cosmos DB pour NoSQL

Le profil Cosmos facultatif est distinct de l'environnement Python local :

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Ces tests unitaires vérifient les données de test, les restrictions de points de terminaison, la responsabilité du nettoyage et
la gestion des erreurs sans se connecter à un service. Ils ne prouvent pas qu'un
émulateur ou un compte Azure fonctionne.

Pour un émulateur local existant, définissez `COSMOS_KEY` en privé et approuvez son
certificat via `COSMOS_CA_BUNDLE` si nécessaire. Ne désactivez pas la vérification
TLS. Le point de terminaison par défaut est `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Les tests Azure en direct nécessitent également un compte dédié explicitement autorisé, une
`dsbeg-validate-*` base de données `dsbeg-validation-*` et `Persons` des
`Tweets` conteneurs avec la clé de partition `/id`. Provisionnez-les via les API de gestion,
utilisez des autorisations de plan de données limitées au strict nécessaire et définissez `COSMOS_ENDPOINT`
en privé le point de terminaison HTTPS de ce compte. Remplacez les espaces réservés ci-dessous
par l'abonnement et la base de données de test vérifiés :

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Le lanceur vérifie six personnes, quatre personnes de moins de 40 ans, dix tweets et six
correspondances Microsoft sensibles à la casse. Il exige HTTP 409 pour un élément en double
et HTTP 400 pour une requête mal formée, et vérifie que les fichiers de données de test n'ont
pas changé. Les rapports excluent les identifiants et le texte brut des erreurs du fournisseur.

L'outil cloud ne provisionne ni ne supprime le compte et la/base de données cloud préparés :
le propriétaire autorisé du groupe de ressources doit supprimer ces ressources de test et vérifier
le nettoyage, même en cas d'échec. Le parcours avec émulateur local ne supprime que sa propre
base de données temporaire. L'absence de dépendances ou d'options explicites est indiquée comme **bloquée,**, et non
réussie. Les preuves issues du SDK NoSQL en direct ne constituent pas des preuves de l'interface de l'émulateur.

## Quiz en anglais, site Web et PDF

Installez les dépendances de la racine et des quiz à partir de leurs fichiers de verrouillage respectifs :

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Utilisez les commandes de validation en anglais indiquées à la racine `package.json` pour les contrôles du
catalogue, des liens locaux et du navigateur. Exécutez les vérifications de lint, de compilation/et de comportement du graphe de la leçon 13
dans ses répertoires de solution de départ/. L'absence d'arêtes dans une version de départ
avant la réalisation de l'exercice est intentionnelle ; en revanche, une solution de référence qui attribue
une arête au mauvais caractère ne l'est pas.

Pour les modifications Markdown, exécutez :

```console
npm run test:markdown
npm run validate:markdown
```

Le contrôle qualité utilise l'inventaire anglais et inclut également la
`AGENTS.md`racine. Il vérifie la structure des titres, les blocs de code étiquetés et correctement fermés,
les colonnes des tableaux, les espacements nécessaires à la lisibilité des blocs, les liens vides et les cibles
locales,/les ancres. Les blocs de traduction générés sont exclus sans décaler
les numéros de ligne source indiqués. Un examen humain reste nécessaire pour évaluer le
sens d'une explication, la description accessible d'un graphique ou une affirmation scientifique ; un
linter ne peut pas établir l'exactitude des faits.

La suite de tests Python introductive exécute également les trois exemples vérifiés
indépendamment dans `study_guide.md` et contrôle leurs calculs ainsi que leur comportement avec une entrée vide.
Elle n'exécute pas les commandes shell arbitraires copiées depuis Markdown.

Les tests d'acceptation du navigateur couvrent les premier et dernier quiz en anglais, les identifiants invalides,
la notation,/la complétion, le rechargement direct et la base de déploiement documentée. Les vérifications du site incluent la
navigation et des images locales représentatives. Préservez le comportement non anglais sans modifier son
contenu généré.

Les tests d'acceptation des PDF doivent vérifier les 20 chapitres, des échantillons représentatifs de texte et
d'images, ainsi que les destinations des liens, et pas seulement une `%PDF-` signature. Les liens d'un PDF distribué
ne doivent pas révéler le chemin local du dépôt d'un développeur. Les PDF générés et les compilations de test isolées
ne constituent pas des modifications des sources ; ne les validez pas dans le dépôt. Le fichier suivi existant
`quiz-app/dist` est une exception intentionnelle : régénérez-le depuis les sources finales
avec `npm --prefix quiz-app run build`, ne copiez jamais un lot provenant d'une autre branche.

## Contrôle Azure Machine Learning en direct

Exécutez les [tests hors ligne de la leçon 19](5-Data-Science-In-Cloud/19-Azure/README.md)
avant de demander une tâche cloud. Ils construisent de véritables entités SDK sans accès réseau
et valident le schéma source, le découpage déterministe et la charge utile de notation.
Ils ne **prouvent** ni les autorisations Azure, ni l'entraînement, ni l'enregistrement du modèle, ni l'inférence.

Pour les tests d'acceptation en direct, choisissez explicitement l'abonnement, l'espace de travail, le/groupe de
ressources et la région, puis vérifiez les autorisations, le quota, la disponibilité des références et le budget.
Utilisez une exécution de test unique et balisée ; zéro nœud d'entraînement au minimum, un au maximum ; des
essais AutoML et une durée d'exécution limités ; une inférence HTTPS authentifiée de courte durée, si nécessaire.
Ne réutilisez jamais le point de terminaison de quelqu'un d'autre et n'assouplissez pas les politiques de l'organisation pour faire réussir un
test.

Consignez les hachages des sources et des éléments dérivés, les versions des données, du/modèle,/de l'environnement, les identifiants des tâches/parent et enfant,
les métriques d'évaluation finies, la forme de la réponse de notation et le comportement attendu en cas d'entrée mal formée.
Les prédictions ne sont ni des étiquettes garanties ni des conseils cliniques. Testez
séparément le flux actuel de Studio et l'orchestration SDK.

L'adaptateur de notation de la leçon s'exécute dans un environnement distant versionné et vérifié,
et non dans l'environnement SDK local. Vérifiez les prédictions valides ainsi qu'une requête mal formée
contre l'adaptateur réellement déployé. Le rejet attendu est HTTP 400/422,
ou HTTP 424, avec un en-tête d'erreur de modèle indiquant 400/ou 422. Un échec
d'authentification, une exception d'analyse du SDK ou un HTTP 404 après le démantèlement ne prouve pas que
le contrat d'entrée fonctionne. Capturez la réponse avant le nettoyage et consignez le
hachage exact du code source de notation, afin qu'une correction locale ultérieure ne soit pas confondue avec une réussite en direct.

Annulez les tâches inachevées, supprimez uniquement les ressources de test autorisées,
et vérifiez le nettoyage. Le stockage, les images et les journaux peuvent continuer à générer des frais après l'arrêt du calcul.
Ne supprimez un groupe de ressources entier que s'il était explicitement réservé à cette
exécution et que sa suppression a été approuvée. Un objectif de dépenses ne constitue pas un plafond de facturation Azure
imposé.

## Automatisation des demandes de fusion

Le flux de travail du programme en anglais s'exécute lorsque des leçons en anglais, des données de support,
des exemples, du code de livraison et ses propres contrôles sont modifiés. Les chemins réservés aux traductions sont
exclus, et le catalogue de quiz anglais rédigé est explicitement inclus.

Le flux de travail vérifie le Markdown et les liens locaux, les quiz, le comportement du navigateur, les interactions
avec les graphes, la livraison PDF, les exemples Python et les notebooks avec noyau neuf. Des tâches distinctes
testent R et les contrats hors ligne du SDK Azure. La tâche SDK installe et
vérifie les profils ML et Cosmos distincts et exécute les tests des données de test Cosmos et
d'isolation sans authentification. Une tâche Linux verrouillée avec/Python 3.13
installe le véritable moteur de feuilles de calcul et conserve les preuves de recalcul et de
rendu, y compris les rapports des exécutions échouées.

Les tests du contrat de flux de travail et actionlint, dont l'empreinte est vérifiée, contrôlent l'automatisation
elle-même. Les actions utilisent des révisions immuables, l'extraction du dépôt ne conserve pas les identifiants,
et les autorisations des demandes de fusion sont en lecture seule. Les exécutions ordinaires des demandes de fusion ne reçoivent pas d'identifiants Azure
et ne créent pas de ressources cloud payantes. Les tests Azure en direct et les démonstrations authentifiées
dans le portail restent des étapes d'acceptation distinctes et soumises à autorisation.

## Preuves de réalisation

Consignez les versions de l'interpréteur,/de Node,/de R,/du navigateur,/du SDK, les commandes exactes, les résultats, les assertions pertinentes et les obstacles restants
dans la demande de fusion ou le rapport de validation.
Ne validez pas dans le dépôt les identifiants, les URL privées de paquets, les configurations propres à un abonnement,
le bruit des notebooks exécutés ni les jeux de données générés,/les modèles.

Les 20 leçons doivent toutes avoir un résultat de pratique examiné et un état de validation explicite.
Les vérifications indisponibles concernant R, les tableurs, Studio ou le cloud en direct restent des obstacles
à toute affirmation selon laquelle l'ensemble du cours fonctionne pleinement, même si l'intégration continue locale réussit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->