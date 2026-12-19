# Devoir sur le traitement des données en Python

Dans ce devoir, nous vous demanderons de développer le code que nous avons commencé à élaborer dans nos exercices. Le devoir se compose de deux parties :

## Modélisation de la propagation de la COVID-19

 - [ ] Tracez le ratio de croissance des cas signalés sur quatre jours dans 5 à 6 pays, sur des périodes correspondantes ; indiquez qu’il s’agit d’un indicateur indirect et non d’une estimation validée de Rₜ
 - [ ] Examinez la corrélation entre le nombre de décès et de guérisons et le nombre de cas d’infection.
 - [ ] Comparez les courbes décalées des cas/et des décès, et discutez des retards et des anomalies de déclaration. Expliquez pourquoi les courbes agrégées ne permettent pas de déterminer la durée de la maladie chez une personne.
 - [ ] Calculez un ratio descriptif entre les décès signalés/et les cas signalés/en gérant explicitement les valeurs nulles et manquantes. Expliquez pourquoi il ne s’agit pas d’un taux de létalité infectieuse et comment la détection incomplète des cas et le suivi incomplet l’influencent.

## Analyse d’articles sur la COVID-19

- [ ] Créez une matrice de cooccurrence des différents médicaments afin de voir lesquels sont souvent mentionnés ensemble (c’est-à-dire mentionnés dans un même résumé). Vous pouvez modifier le code de création de la matrice de cooccurrence des médicaments et des diagnostics.
- [ ] Visualisez cette matrice sous forme de carte thermique.
- [ ] Pour aller plus loin, visualisez la cooccurrence des médicaments à l’aide d’un [diagramme en cordes](https://en.wikipedia.org/wiki/Chord_diagram). [Cette bibliothèque](https://pypi.org/project/chord/) peut vous aider à dessiner un diagramme en cordes.
- [ ] Pour aller plus loin encore, extrayez les posologies de différents médicaments (comme **400 mg** dans *prendre 400 mg de chloroquine par jour*) à l’aide d’expressions régulières, puis créez un dataframe présentant les différentes posologies des différents médicaments. **Remarque**: tenez compte des valeurs numériques qui se trouvent à proximité du nom du médicament dans le texte.

## Barème

Excellent | Satisfaisant | À améliorer
--- | --- | -- |
Réalise les quatre tâches sur les séries temporelles et la matrice de cooccurrence des médicaments/ainsi que la carte thermique, indique la provenance des données d’entrée et leurs limites, et vérifie des invariants pertinents | Réalise au moins quatre tâches principales, avec des graphiques lisibles et quelques limites mentionnées | Moins de quatre tâches principales, ou conclusions médicales/causales non étayées par ces données |

Les objectifs supplémentaires sont facultatifs et ne sont pas nécessaires pour obtenir la totalité des points. Utilisez les résumés synthétiques par défaut ou une version réelle de CORD-19 clairement identifiée ; ne présentez jamais des résultats synthétiques comme des conclusions biomédicales.

## Vérifications de référence

Pour les médicaments/la cooccurrence des médicaments, créez une matrice binaire de présence `present = df[medications].gt(0).to_numpy(dtype=int)` et calculez `present.T @ present`. Le résultat est une matrice de 11 × 11, symétrique et non négative, dont la diagonale correspond au nombre de résumés mentionnant chaque médicament. Les mentions répétées dans un même résumé ne sont comptabilisées qu’une fois.

Pour la COVID, chaque agrégat par pays/et par date doit correspondre à la somme des lignes de ses provinces. Laissez manquantes les fenêtres de calcul du ratio de croissance lorsque les dénominateurs sont nuls ou que les corrections de déclaration sont négatives. Indiquez les dates réelles des instantanés et distinguez les décomptes historiques signalés des conditions actuelles. Une bonne explication de l’incertitude est plus importante qu’une courbe visuellement lisse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->