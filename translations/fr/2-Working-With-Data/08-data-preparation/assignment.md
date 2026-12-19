# Évaluation des données d’un formulaire

Un client teste un [petit formulaire](../../../../2-Working-With-Data/08-data-preparation/index.html) pour recueillir des données de base sur sa clientèle. Il vous a présenté ses conclusions afin que vous validiez les données recueillies. Vous pouvez ouvrir la `index.html` page dans le navigateur pour examiner le formulaire.

On vous a fourni un [jeu de données d’enregistrements CSV](../../../../data/form.csv) contenant des entrées du formulaire ainsi que quelques visualisations de base. Le client a signalé que certaines visualisations semblent incorrectes, mais ne sait pas comment les corriger. Vous pouvez l’explorer dans le [notebook du devoir](assignment.ipynb).

## Instructions

Utilisez les techniques de cette leçon pour formuler des recommandations concernant le formulaire afin qu’il recueille des informations exactes et cohérentes. 

## Barème

Exemplaire | Satisfaisant | À améliorer
--- | --- | -- |
Repère les incohérences dans les états,/les mois et les problèmes de validation du formulaire, propose des correctifs accessibles, conserve les valeurs brutes et explique les entrées manquantes/ou ambiguës | Trouve au moins deux problèmes et suggère des correctifs plausibles, mais manque de preuves ou de prise en compte des ambiguïtés | Considère chaque graphie distincte comme une nouvelle catégorie ou supprime silencieusement les/valeurs supposées |

## Approche de référence

Le HTML est un **exemple volontairement erroné**, et ne constitue pas un formulaire à déployer en production. Exécutez le notebook du devoir depuis ce répertoire avec l’environnement Python racine ; il charge 10 lignes et 3 colonnes à partir de `data/form.csv`.

Examinez les valeurs uniques de `state` et de `birth_month` avant le nettoyage. Associez les abréviations vérifiées et les noms complets des États à une valeur canonique, normalisez les espaces/et la casse, et validez les mois à l’aide d’une liste connue. Conservez les colonnes brutes, signalez les valeurs non résolues et comparez les décomptes avant/et après le nettoyage ; les totaux des catégories et les entrées manquantes doivent toujours représenter les dix lignes. N’inventez pas l’État ni le mois de naissance d’une personne.

Recommandez des libellés de champs explicites, des formats clairs, des menus de sélection adaptés, l’accès au clavier et des messages d’erreur utiles. La validation dans le navigateur améliore les commentaires, mais doit être répétée côté serveur dans une véritable application. Ne recueillez que les informations nécessaires à un objectif déclaré. Remettez votre correspondance, les graphiques révisés et trois recommandations justifiées concernant le formulaire ; ne remettez pas de données réelles de clients.

## Référence du défi du notebook principal

Pour la dernière TODO distincte dans `notebook.ipynb`, la ligne 13 doit conserver `customer_id=13` et `purchase_amount=150.00`, normaliser le nom en `Diana Prince`, associer `U.S.A.` à `USA`, et marquer l’âge de 250 ans comme manquant en attendant une clarification. Ajoutez cette ligne avec `pd.concat` et signalez les deux correspondances de noms normalisés pour vérification ; ne supprimez pas le nouvel achat et ne supposez pas que les deux enregistrements désignent une seule personne. Une réponse complète explique chaque transformation et conserve les 13 identifiants.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->