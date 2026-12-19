# Classification des jeux de données

## Consignes

Suivez les indications de ce devoir pour identifier et classer les données selon un type de chacune des catégories suivantes :

**Types de structure**: Structurées, semi-structurées ou non structurées

**Types de valeurs**: Qualitatives ou quantitatives 

**Types de sources**: Primaires ou secondaires

Indiquez le point de vue adopté et les champs que vous classez. Donnez une raison en une phrase pour chaque choix ; les champs mixtes et les autres réponses défendables sont acceptés. L’extension d’un fichier ne détermine pas à elle seule la réponse.

1. Une entreprise a été rachetée et a désormais une société mère. Les spécialistes des données ont reçu de la société mère un tableur contenant les numéros de téléphone des clients. 

Type de structure :

Type de valeur : 

Type de source : 

---

2. Une montre connectée a recueilli les données de fréquence cardiaque de la personne qui la porte, et les données brutes sont au format JSON.

Type de structure :

Type de valeur : 

Type de source : 

---

3. Une enquête sur le moral des employés au travail, stockée dans un fichier CSV. 

Type de structure :

Type de valeur : 

Type de source : 

---

4. Des astrophysiciens consultent une base de données de galaxies recueillie par une sonde spatiale. Les données indiquent le nombre de planètes dans chaque galaxie.

Type de structure :

Type de valeur : 

Type de source : 

---

5. Une application de finances personnelles utilise des API pour se connecter aux comptes financiers d’un utilisateur afin de calculer son patrimoine net. Elle permet de consulter toutes les transactions sous forme de lignes et de colonnes, dans une présentation similaire à celle d’un tableur.

Type de structure :

Type de valeur : 

Type de source : 

## Barème

Excellent | Satisfaisant | À améliorer
--- | --- | -- |
Classe les cinq scénarios, explique les types de champs et le point de vue de l’analyste, et justifie les cas ambigus | Propose des classifications défendables et les justifie pour au moins trois scénarios | Donne des étiquettes non justifiées ou traite moins de trois scénarios |

## Raisonnement de référence

1. **Numéros de téléphone des clients**: Tableur structuré ; identifiants qualitatifs ; source secondaire pour les analystes qui les reçoivent. Les opérations arithmétiques sur les numéros de téléphone n’ont pas de sens.
2. **Mesures de la montre**: JSON semi-structuré (ou structuré si un schéma fixe est imposé); fréquence cardiaque quantitative et horodatages temporels ; source primaire pour la personne qui recueille les mesures dans le cadre de cette étude, secondaire pour un chercheur qui les réutilise.
3. **Enquête sur le moral**: CSV structuré ; catégories ordinales pour les échelles d’évaluation et texte libre qualitatif. Les scores nécessitent une analyse justifiée, sans supposer que les écarts entre les catégories sont égaux. Source primaire pour l’équipe qui mène l’enquête ; secondaire en cas de réutilisation.
4. **Base de données de galaxies**: Tableau structuré ; décomptes quantitatifs et identifiants de galaxies catégoriels ; source primaire pour l’étude de la mission qui a recueilli les données, secondaire pour les autres analystes. La question de savoir si les mesures permettent réellement d’étayer les nombres de planètes indiqués relève d’un problème distinct de qualité des données.
5. **Application financière**: Tableau structuré de transactions contenant des montants quantitatifs, des identifiants de compte qualitatifs et des dates temporelles. Source généralement secondaire pour l’analyse de l’application, car les transactions ont été recueillies par la banque.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->