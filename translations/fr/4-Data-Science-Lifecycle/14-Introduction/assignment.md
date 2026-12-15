# Évaluer un jeu de données

Un client a sollicité votre équipe pour l’aider à étudier les habitudes saisonnières de dépenses des clients des taxis à New York.

Il veut savoir : **Les passagers des taxis jaunes de New York donnent-ils davantage de pourboires aux chauffeurs en hiver ou en été?**

Votre équipe se trouve à l’étape de [Collecte](README.md#capturing) du cycle de vie de la science des données, et vous êtes chargé de traiter le jeu de données. On vous a fourni un notebook et [des données](../../../../data/taxi.csv) à explorer.

Dans ce répertoire se trouve un [notebook](notebook.ipynb) qui utilise Python pour charger des données sur les trajets en taxi jaune provenant de la [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Vous pouvez également ouvrir le fichier de données sur les taxis dans un éditeur de texte ou un tableur comme Excel.

## Instructions

- Évaluez si les données de ce jeu de données peuvent ou non aider à répondre à la question.
- Explorez le [catalogue NYC Open Data](https://data.cityofnewyork.us/browse). Identifiez un jeu de données supplémentaire qui pourrait éventuellement aider à répondre à la question du client.
- Rédigez trois questions que vous poseriez au client pour clarifier le problème.

Consultez le [dictionnaire des données](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) et le [guide de l’utilisateur](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) pour en savoir plus.

## Barème

| Critère | Excellent | Adéquat | À améliorer |
| --- | --- | --- | --- |
| Pertinence des données | Vérifie les dates, les unités, les valeurs manquantes et l’échantillon de 200 lignes ; distingue cet échantillon de l’ensemble des trajets à New York. Explique que les pourboires enregistrés excluent les pourboires en espèces. | Vérifie les dates et les colonnes pertinentes ; relève au moins une limite. | Suppose que l’échantillon représente l’ensemble des trajets sans le vérifier. |
| Éléments de preuve supplémentaires | Cite un jeu de données supplémentaire et explique ses clés de jointure, sa couverture et en quoi il aiderait à répondre à la question. | Identifie un jeu de données pertinent et son utilité. | Ne fournit aucune source ou aucun lien avec la question. |
| Questions aux parties prenantes | Pose trois questions distinctes portant sur le sens de « plus » (montant ou pourcentage), la population/la période et la décision visée. | Pose trois questions pertinentes, dont certaines se recoupent. | Pose moins de trois questions pertinentes. |
| Conclusion | Justifie si des éléments de preuve supplémentaires sont nécessaires sans affirmer l’existence d’un effet saisonnier causal. | Formule une conclusion en mentionnant une limite. | Affirme sans fondement qu’une saison l’emporte. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->