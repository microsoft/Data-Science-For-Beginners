# Explorer pour trouver des réponses

Ceci est la suite du [travail](../14-Introduction/assignment.md)de la leçon précédente, où nous avons brièvement examiné le jeu de données. Nous allons maintenant l’étudier plus en profondeur.

Encore une fois, la question à laquelle le client veut une réponse est la suivante : **Les passagers des taxis jaunes de New York donnent-ils davantage de pourboires aux chauffeurs en hiver ou en été?**

Votre équipe se trouve à l’étape [Analyse](README.md) du cycle de vie de la science des données, où vous êtes chargés d’effectuer une analyse exploratoire des données du jeu de données. Un notebook et un jeu de données contenant 200 courses de taxi de janvier et juillet 2019 vous ont été fournis.

## Consignes

Dans ce répertoire se trouvent un [notebook](assignment.ipynb) et des données provenant de la [Commission des taxis et des limousines](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consultez le [dictionnaire du jeu de données](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) et le [guide de l’utilisateur](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) pour en savoir plus sur les données.


Utilisez certaines des techniques de cette leçon pour effectuer votre propre analyse exploratoire des données dans le notebook (ajoutez des cellules si vous le souhaitez) et répondez aux questions suivantes :

- Quelles autres variables présentes dans les données pourraient influer sur le montant du pourboire ?
- Quelles colonnes ne seront probablement pas nécessaires pour répondre aux questions du client ?
- D’après les informations fournies jusqu’à présent, les données semblent-elles apporter des preuves d’un comportement saisonnier en matière de pourboires ?


## Barème d’évaluation

| Critère | Excellent | Adéquat | À améliorer |
| --- | --- | --- | --- |
| Analyse reproductible | Le notebook s’exécute depuis ce répertoire ; il vérifie les 200 lignes, les dates, les valeurs manquantes et les unités, et documente tout filtrage effectué. | Le code s’exécute et comprend des résumés de base. | Les résultats ne peuvent pas être reproduits ou les filtres ne sont pas expliqués. |
| Comparaisons | Compare janvier et juillet à l’aide de résumés et d’un graphique légendé ; distingue le montant du pourboire de son pourcentage et traite explicitement les tarifs nuls. | Effectue une comparaison légendée à l’aide d’un résumé pertinent. | Compare des quantités incompatibles ou ne précise pas clairement les unités. |
| Biais et facteurs de confusion | Aborde le type de paiement (les pourboires en espèces ne sont pas enregistrés),/la durée des trajets et la petite taille de l’échantillon non représentatif. | Explique au moins un facteur de confusion pertinent ou une limite liée à l’échantillonnage. | Traite une corrélation comme une preuve que la saison est à l’origine des pourboires. |
| Réponse | Répond aux trois questions en s’appuyant sur des éléments probants et en précisant l’incertitude ; « preuves insuffisantes » est une réponse acceptable. | Répond aux questions en s’appuyant sur certains éléments probants. | Affirme sans preuve que l’hiver/ou l’été est la période où l’on donne le plus de pourboires. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->