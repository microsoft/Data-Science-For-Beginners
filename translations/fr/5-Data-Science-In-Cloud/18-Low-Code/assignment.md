# Planifier et évaluer une expérience de classification low-code

## Instructions

Utilisez le jeu de données de la leçon ou proposez un jeu de données tabulaire sous licence et non privé.
Décrivez la cible, le moment de la prédiction, la source,/la licence, les types de colonnes et les risques de fuite de données.
Préparez des données distinctes pour l’entraînement et le test final, et justifiez une métrique
d’évaluation et une référence simple.

Configurez (ou, sans accès, documentez) une tâche AutoML bornée dans Azure ML Studio :
des données versionnées, zéro nœud/d’entraînement au minimum, un au maximum, un essai simultané et des
limites explicites de durée/et d’essais. L’exécution réelle nécessite un espace de travail approuvé, des rôles,
un quota et un budget. Consignez les identifiants réels des données,/du modèle,/de l’environnement/et de la tâche, ainsi que les métriques, uniquement
si vous avez exécuté la tâche ; sinon, indiquez que ces étapes sont **bloquées**.

Le déploiement HTTPS géré est facultatif et nécessite un budget distinct. Si vous l’effectuez,
vérifiez la forme de la réponse/à une requête authentifiée et la gestion des entrées mal formées, évaluez
le jeu de retenue final sans réajustement, et vérifiez que le nettoyage est bien limité au périmètre prévu. Expliquez pourquoi le
modèle n’est pas un outil clinique. N’affirmez pas qu’un algorithme ou une étiquette particulière est
garanti.

## Barème

| Critère | Excellent | Satisfaisant | À améliorer |
| --- | --- | --- | --- |
| Contrat des données | Cite la licence/et la source, vérifie le schéma et les versions, explique le moment de la prédiction et les fuites de données exclues. | Définit la cible et vérifie la plupart des colonnes. | Ne précise pas la provenance ou inclut une/fuite de la cible depuis le futur. |
| Expérience | Paramètres bornés et reproductibles, validation justifiée,/jeu de retenue et référence ; consigne les preuves d’exécution réelle ou les obstacles explicites. | Décrit les principaux paramètres, mais omet certaines limites ou preuves. | Utilise des valeurs par défaut non maîtrisées ou invente une exécution réussie. |
| Interprétation | Explique la métrique, le déséquilibre, l’incertitude et les interprétations non causales. | Présente les résultats avec une limite. | Considère le meilleur résultat du classement comme une preuve de sécurité en conditions réelles. |
| Opérations | La mise en service facultative est autorisée ; le nettoyage limité au périmètre prévu et les coûts résiduels sont consignés, ou prévus en toute transparence sans avoir été exécutés. | Inclut le nettoyage, mais ne tient pas compte de certaines ressources. | Ne tient pas compte des ressources encore en cours d’exécution ou propose une suppression trop générale. |

## Pour aller plus loin (facultatif)

Lisez le contenu de Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
pour comparer la génération de contenu à la prédiction d’une cible de classification tabulaire.
Ce sujet distinct n’est pas évalué ici et ne nécessite aucun déploiement supplémentaire ;
limitez ce devoir à Azure ML Studio classique.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->