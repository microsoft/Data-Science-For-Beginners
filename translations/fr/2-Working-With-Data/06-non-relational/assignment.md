# Bénéfices de Soda

## Instructions

Le [feuille de calcul de Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) est dépourvue de certains calculs. Commencez par ouvrir une copie distincte dans Excel ou LibreOffice Calc. Les opérations de soustraction et `AVERAGE` sont prises en charge dans les deux logiciels, bien que la mise en forme puisse différer. Laissez les macros désactivées ; cet exercice n’en nécessite aucune.

Votre tâche consiste à :

1. Calculer les bénéfices bruts des exercices 2015, 2016, 2017 et 2018
    - Bénéfice brut = Chiffre d’affaires net d’exploitation - Coût des marchandises vendues
1. Calculer la moyenne de tous les bénéfices bruts. Essayez d’utiliser une fonction.
    - Moyenne = Somme des bénéfices bruts divisée par le nombre d’exercices fiscaux (10)
    - Documentation sur la [fonction AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Source des données : Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Barème

Excellent | Satisfaisant | À améliorer
--- | --- | -- |
Les quatre bénéfices manquants sont calculés à l’aide de formules, la moyenne sur dix ans référence dix bénéfices numériques et un résultat est vérifié de manière indépendante | Bénéfices et moyenne corrects, mais les formules ou une vérification indépendante manquent | Années manquantes, soustraction incorrecte ou moyenne calculée sur une plage erronée |

## Méthode de référence

Pour chaque colonne d’exercice fiscal, saisissez `=<revenue cell>-<cost cell>` dans la ligne du bénéfice brut, puis recopiez la formule sur les quatre années manquantes. Utilisez `=AVERAGE(<ten gross-profit cells>)` pour le récapitulatif, en vérifiant que la plage contient dix nombres et non des libellés ou des cellules vides. Sélectionnez une cellule remplie pour vérifier que les références pointent vers **la même année**. `SUM` des dix bénéfices, divisé par 10, doit correspondre à `AVERAGE`.

Dans le classeur fourni, saisissez `=I4-I5` dans `I6` et recopiez jusqu’à `L6`. Les bénéfices attendus (en millions de dollars US) sont **26,812**, **25,398**, **22,155**, et **20,086**. Dans `C8`, `=AVERAGE(C6:L6)` donne **25,061.2 millions de dollars US**. Vérifiez `=SUM(C6:L6)/10` le résultat de manière indépendante. Ces valeurs concernent les exercices 2009 à 2018, et non les finances actuelles de l’entreprise.

Enregistrez un exemplaire distinct du classeur complété et soumettez les quatre bénéfices, la moyenne sur dix ans, les références des formules et une capture d’écran ou une exportation textuelle accessible. Le fait de pouvoir ouvrir le conteneur ZIP ne valide pas le recalcul des formules.

Pour permettre aux responsables de maintenance de répéter les vérifications, exécutez `python 2-Working-With-Data/tests/validate_spreadsheets.py` depuis la racine du dépôt, avec LibreOffice Calc et Poppler (`pdftotext` et `pdftoppm`) installés. Le script termine et recalcule des copies temporaires, modifie une donnée de chiffre d’affaires pour vérifier la mise à jour des résultats dépendants et vérifie séparément l’exemple de graphique de la leçon 16. Les rapports et les artefacts générés sont enregistrés dans `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Cette vérification de Calc en mode sans interface ne garantit pas la compatibilité avec l’interface d’Excel et ne remplit pas le classeur original de l’apprenant.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->