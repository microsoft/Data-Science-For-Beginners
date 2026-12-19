# Une expérience reproductible avec Azure ML SDK v2

## Instructions

Utilisez les données sur l’insuffisance cardiaque de la leçon, ou proposez un autre jeu de données tabulaires sous licence
pour la classification, avec une cible explicite et un moment de prédiction défini. N’utilisez pas
de dossiers médicaux privés. Préparez un dictionnaire des données, indiquez la source/la licence/et la somme de contrôle,
entraînement/test et une justification de l’exclusion des fuites de données.

Exécutez les tests locaux du schéma/et de la charge utile, puis construisez une tâche AutoML avec le SDK v2 et des
versions de données explicites, une métrique de validation et des paramètres de durée/de calcul limités.
Expliquez comment vous compareriez les résultats à une référence simple. Gardez le jeu de test final
à l’écart de la sélection du modèle.

Uniquement avec un espace de travail, des autorisations, un quota et un budget approuvés, lancez l’entraînement et
inscrivez le modèle sélectionné. Consignez la source/les hachages des partitions, la version des données, les identifiants des tâches parentes
et enfants, la version résolue de l’environnement, la métrique et la version du modèle.
Un déploiement HTTPS géré facultatif nécessite une approbation budgétaire distincte, ainsi que des vérifications valides des
requêtes/et des réponses et des preuves de nettoyage à portée limitée. Expliquez les limites du modèle ;
ne prétendez pas qu’il s’agit d’un système de prédiction clinique ni que les étiquettes sont garanties.

Sans accès, remettez les preuves locales et indiquez chaque étape en direct comme étant **bloquée**.
Un rendu hors ligne honnête peut satisfaire aux critères d’apprentissage ; il ne vaut pas acceptation dans le cloud
Comparez votre travail à [la solution de référence](solution/notebook.ipynb).

## Grille d’évaluation

| Critère | Excellent | Satisfaisant | À améliorer |
| --- | --- | --- | --- |
| Données/conception de l’évaluation | Cite la licence et la somme de contrôle ; justifie les caractéristiques, le moment de prédiction, la partition, la métrique et la référence. | Définit la cible et la partition, en signalant quelques limites. | Fuite de la cible/ou d’informations futures, ou absence de provenance. |
| SDK/reproductibilité | Utilise le SDK v2, des versions explicites et des vérifications hors ligne réussies du schéma/et de l’API ; consigne la lignée en direct ou indique clairement les étapes bloquées. | Crée une tâche valide et consigne la plupart des entrées. | Utilise des API obsolètes ou affirme que des étapes non exécutées ont réussi. |
| Interprétation | Explique l’incertitude, le déséquilibre des classes et l’utilisation du jeu de réserve, sans garantir de résultats. | Présente les résultats en mentionnant une limite. | Assimile les métriques de classement à une validité clinique ou à un lien de causalité. |
| Coûts/exploitation | Utilise un entraînement à coût nul, une recherche limitée, une mise en service facultative et un justificatif de nettoyage à portée limitée (ou un plan explicite de nettoyage non exécuté). | Décrit le calcul et le nettoyage, mais omet les coûts résiduels. | Ne tient pas compte des ressources payantes restantes ou propose une suppression générale. |

## Pour approfondir (facultatif)

Le cours de Microsoft [L’IA générative pour les débutants](https://github.com/microsoft/generative-ai-for-beginners)
propose une autre voie pour créer des applications. Pour un exercice de lecture non noté,
comparez ses questions d’évaluation aux métriques de cette tâche de classification et à son
jeu de test réservé. Ne remplacez pas le flux de travail Azure ML SDK v2 et ne déployez pas
de ressources supplémentaires pour cette comparaison.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->