# Journal des modifications

Ce journal consigne les changements destinés aux apprenants dans le programme d’anglais et
les vérifications utilisées pour le maintenir. Si vous reprenez le cours, commencez par
l’entrée la plus récente.

Pour suivre un parcours à travers les leçons, consultez le [guide d’étude](study_guide.md).
Pour connaître les commandes reproductibles et les limites de chaque vérification, consultez
[VALIDATION.md](VALIDATION.md). Une entrée non publiée ne signifie pas que les
changements ont déjà été fusionnés ou déployés.

## À venir

Les questions sur le cours et la configuration sont désormais traitées dans le
[canal Discord dédié](https://aka.ms/foundry/discord).
Les signalements de bogues reproductibles et les demandes de fonctionnalités restent dans GitHub Issues, et les signalements de sécurité
restent privés, comme indiqué dans `SECURITY.md`.

Ces corrections de suivi concernant Studio et ces notes de validation n’étaient pas incluses dans
la mise à jour fusionnée ci-dessous.

### Suivi de Studio

- **Mise en page du PDF**: Ajout de marges latérales et maintien des titres avec leur
  contenu associé afin d’améliorer la lisibilité du cours exporté.
- **Instructions de connexion à Studio**: Ajout d’instructions de connexion dans un navigateur complet et de vérifications
  confirmant que Studio utilise le compte approuvé, plutôt que de supposer qu’il partage l’identité de l’interface de ligne de commande
  .
- **Éléments de validation du service**: Un suivi corrigé en direct a confirmé la validité des requêtes
  valides et malformées à la fois par le SDK et par HTTPS authentifié, avec une
  vérification du nettoyage ciblé. Les éléments de preuve de l’interface Studio restent distincts de ces
  vérifications du service en direct et des régressions de gestion des erreurs hors ligne.
- **Téléversement de données dans Studio**: Correction des instructions réservées aux fichiers CSV pour l’assistant
  Table (mltable) . Téléversez uniquement le dossier d’entraînement préparé contenant
  le CSV et ses `MLTable` instructions de lecture ; conservez les données de validation locales.
- **Schéma de la cible de classification**: L’assistant de préparation
  convertit désormais explicitement `DEATH_EVENT` en entier dans les instructions MLTable. Studio
  a rejeté les étiquettes décimales déduites automatiquement, même si leurs valeurs étaient 0 et 1.
  La correction préserve les octets du CSV et la partition de validation ; les ressources existantes
  nécessitent une nouvelle version plutôt que le remplacement des fichiers sous-jacents. Studio a confirmé
  la cible Integer corrigée. La procédure pas à pas sélectionne également à nouveau les ressources mises à jour
  et revérifie les plis de validation après modification de la sélection des données.
- **Limites des travaux dans Studio**: Documentation du délai d’expiration minimal de l’essai, fixé à 15 minutes, dans l’interface
  et de son contrôle distinct de l’empilement. Les essais de cinq minutes du SDK et la
  désactivation explicite des deux méthodes d’ensemble correspondent à un profil différent ;
  ni les délais d’expiration de la recherche ni un cluster sans minimum ne garantissent un plafond de dépenses.
- **Inspection des résultats dans Studio**: Remplacement des éléments de preuve limités à la navigation par une
  expérience terminée et soumise depuis le navigateur, l’interprétation de la matrice de confusion,
  l’inspection de l’exécution MLflow et l’enregistrement du modèle. Les instructions de déploiement
  avancées distinguent désormais la prise en charge du scoring personnalisé par Entra/de la disponibilité
  d’une version exacte de l’environnement sélectionné ; une version non répertoriée nécessite le
  repli explicite vers le SDK, et non un environnement d’exécution plus récent non examiné.
- **Éléments de preuve du service dans Studio**: Vérification du modèle entraîné dans Studio au moyen du SDK
  et de HTTPS authentifié avec des requêtes valides et malformées. Le panneau
  Test du navigateur affichait plutôt une erreur réseau ; la procédure pas à pas consigne cette
  voie d’interface utilisateur non résolue sans prétendre que les vérifications du service prouvent l’inférence dans le navigateur
  ni suggérer une authentification plus faible.

## 2026-12-11

La mise à jour en anglais a été fusionnée dans
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Elle conserve la structure existante de 20 leçons et le parcours Azure Machine Learning classique
tout en actualisant les exemples, les explications et la validation.

Les traductions et les sections de traduction générées ne font pas partie de cette mise à jour.
Les exercices existants destinés aux apprenants restent des exercices : les TODO intentionnels ne sont pas complétés
uniquement pour faire passer les vérifications automatisées.

### Ajouté

- **Un guide d’étude pour débutants**: Un parcours de dix semaines, des points de contrôle pour les leçons, des exemples Python progressifs,
  des explications des exercices et des cours Microsoft complémentaires facultatifs
  pour débutants.
- **Couverture de validation explicite**: Les inventaires distinguent les
  références exécutables, les configurations d’exercices, les squelettes vides et les parcours R distincts/dans le cloud.
  L’exécution des notebooks utilise de nouveaux noyaux et écrit les résultats en dehors du
  dépôt extrait.
- **Vérifications de régression**: Les tests couvrent les scripts d’introduction, les jeux de données SQL locaux,
  les statistiques, la préparation avec pandas, les calculs R, les graphiques, les questionnaires, les parcours du navigateur,
  le comportement des graphes, la génération de PDF et les contrats du SDK Azure hors ligne.
- **Contrôles de qualité du Markdown et des workflows**: Les vérifications limitées à l’anglais couvrent la structure des documents
  et les références locales. Les vérifications des PR contrôlent également les contrats des workflows,
  la syntaxe des workflows et le nettoyage du navigateur en cas d’échec.
- **Vérifications avec un véritable moteur de tableur**: Des copies temporaires de classeurs sont
  recalculées et leurs graphiques sont générés dans un profil CI Linux ; les cas avec des données d’entrée
  modifiées détectent les résultats de formules obsolètes et les séries de graphiques périmées.
- **Validation NoSQL facultative**: Un profil et un exécuteur distincts pour le SDK Cosmos vérifient
  les imports, les requêtes et les cas de rejet de la leçon. Les PR exécutent uniquement les vérifications d’isolation des
  jeux de données/hors ligne ; les tests en direct nécessitent une cible dédiée autorisée
  et une responsabilité explicite du nettoyage.
- **Profils reproductibles**: Les vérifications Linux et Windows couvrent Python 3.12, 3.13
  et la version de référence pédagogique exacte 3.13.5, avec une vérification distincte de la compatibilité avec pandas 3
  . L’ancienne version exacte de référence ne signifie pas qu’il faut
  éviter les correctifs de sécurité actuels.

### Modifié

- **Leçons classiques sur Azure ML**: Remplacement du workflow obsolète du SDK v1 par
  des clients SDK v2, des entrées de données versionnées, des travaux AutoML à durée limitée et des contrats de points de terminaison authentifiés. Les
  autorisations cloud, les quotas, les limites d’exécution et le
  nettoyage restent explicités.
- **Conseils pédagogiques**: Mise à jour des instructions de configuration, de dépannage et destinées aux enseignants,
  notamment sur l’absence de Dev Container inclus dans le dépôt,
  le fonctionnement actuel du développement des questionnaires et les besoins réseau de Docsify.
- **Contexte des outils et des services**: Distinction entre les ressources historiques et
  les services retirés et les parcours d’apprentissage pris en charge. Le contenu associé sur l’IA générative
  est une suite facultative, et non un remplacement de l’apprentissage automatique classique.
- **Conseils aux responsables de maintenance**: Mise à jour de `AGENTS.md` pour décrire les
  environnements réels, les limites liées à l’anglais uniquement, les inventaires des sources et les responsabilités de validation.
  des responsabilités de validation.

### Corrigé

- **Analyse et préparation**: Correction des explications statistiques, des exemples SQL,
  de l’agrégation pandas, du comportement d’imputation/des valeurs manquantes, du traitement des calendriers et des
  chemins qui dépendaient du répertoire de départ du terminal. L’imputation par la moyenne
  explique désormais correctement les moyennes par colonne et les colonnes entièrement vides.
- **Interprétation des données**: Distinction entre le nombre d’espèces et la densité de population,
  entre la catégorie « quasi menacée » et les catégories menacées, entre association et
  causalité, et entre le sentiment exprimé dans un texte et les preuves concernant l’état mental d’une personne.
- **Visualisations et questionnaires**: Correction des liens de référence entre graphes,
  de l’interprétation des graphiques et des corrigés anglais ambigus ou incorrects, tout en
  préservant les identifiants des questionnaires et l’état initial intentionnel.
- **Livraison**: Remplacement de la configuration de routage obsolète de Static Web Apps,
  reconstruction de la sortie des questionnaires suivie dans le dépôt et renforcement des vérifications des/liens des PDF.
- **Inventaire des sources**: Exclusion des répertoires `artifacts` générés afin que les sorties de validation locales
  ne soient pas prises à tort pour des sources du programme.
- **Contrats de service**: Ajout d’un adaptateur de scoring tenant compte de la signature du modèle,
  de réponses structurées aux requêtes non valides, de métadonnées vérifiées sur les artefacts du modèle
  et de délais d’attente limités pour les opérations Azure. Les éléments de preuve en direct restent distincts des
  régressions de gestion des erreurs hors ligne.

### Référence de sécurité et consolidation

- **Prérequis de sécurité**: Ce travail inclut la mise à jour de sécurité antérieure
  dans [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  y compris le `css-what` remplacement. Cette mise à jour est un prérequis, et non un nouveau
  correctif de sécurité introduit par ce journal des modifications.
- **Sécurité des dépendances Markdown**: Restriction de la dépendance mathématique du validateur à
  KaTeX 0.18.2 corrigé et ajout de vérifications de régression concernant les paramètres de confiance hérités,
  sans modifier le profil de compatibilité frontal existant.
- **Une seule PR de mise à jour**: Sélection d’améliorations complémentaires provenant de
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  intégrées dans #877. Le doublon a été fermé, sa branche et son
  historique ayant été préservés.
- **Corrections des contributeurs conservées**: L’intention utile de
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  par @kmsudhir et de
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  par @aman7052 est prise en compte dans la mise à jour consolidée, notamment l’explication de la moyenne par colonne. Ces PR ont été fermées comme remplacées après
  examen et confirmation, leurs branches ayant été préservées.
  leurs branches ayant été préservées.

### Limites de la validation

- **Les vérifications locales et les services en direct sont différents**: Une compilation réussie ou un test du SDK
  hors ligne ne permet pas d’établir les autorisations Azure, l’enregistrement du modèle,
  l’inférence déployée ni l’interface Studio actuelle.
- **Le comportement des tableurs et du navigateur doit être vérifié par exécution**: La structure du classeur
  ne prouve pas qu’il a été recalculé, et une page blanche qui s’affiche correctement dans le navigateur ne prouve pas
  que les parcours et les interactions du cours fonctionnent.
- **Les éléments de preuve correspondent à une révision précise**: Consignez les commandes exactes, les versions des logiciels,
  les résultats et les vérifications non résolues pour le commit testé. Utilisez les éléments de preuve actuels de la
  PR plutôt que de considérer une ancienne exécution réussie comme une preuve
  pour des modifications ultérieures.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->