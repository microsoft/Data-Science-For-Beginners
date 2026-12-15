# La science des données dans le cloud

![image du cloud](../../../translated_images/fr/cloud-picture.f5526de3c6c6387b.webp)

> Photo de [Jelleke Vanooteghem](https://unsplash.com/@ilumire) sur [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Lorsque les données ou les charges de travail d’entraînement dépassent les capacités d’un ordinateur portable, les ressources cloud peuvent être utiles.
Ces trois leçons présentent le cloud, puis explorent la classification tabulaire classique
avec Azure Machine Learning Studio et le SDK Python pris en charge
v2 (`azure-ai-ml`). L’ensemble de données historique sur l’insuffisance cardiaque consigne **les décès survenus pendant le
suivi des patients atteints d’insuffisance cardiaque**, et non les crises cardiaques ni l’apparition de l’
insuffisance cardiaque. Il s’agit d’un exemple pédagogique, et non d’un outil d’aide à la décision clinique.

Les deux parcours partagent un contrat de schéma de données/et un déploiement HTTPS géré facultatif.
La préparation locale et la vérification des objets du SDK ne nécessitent aucun compte Azure. L’entraînement et le déploiement en direct
nécessitent l’approbation explicite de l’espace de travail, des autorisations, du quota et du budget ; ils
n’ont **pas** été validés par les vérifications hors ligne.

![schéma du projet](../../../translated_images/fr/project-schema.420e56d495624541.webp)

## Sujets

1. [Pourquoi utiliser le cloud pour la science des données ?](17-Introduction/README.md)
2. [La science des données dans le cloud : l’approche « low-code/et sans code » ](18-Low-Code/README.md)
3. [La science des données dans le cloud : l’approche « Azure ML SDK » ](19-Azure/README.md)

## Pour approfondir (facultatif)

Le cours de Microsoft [L’IA générative pour les débutants](https://github.com/microsoft/generative-ai-for-beginners)
explore la création d’applications d’IA générative. Il s’agit d’un parcours d’apprentissage distinct et facultatif,
qui n’est ni un prérequis ni un remplacement de l’apprentissage automatique tabulaire classique présenté dans ce module
avec Azure Machine Learning Studio et le SDK v2.

## Remerciements

Ces leçons ont été écrites avec ☁️ et 💕 par [Maud Levy](https://twitter.com/maudstweets) et [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Les exemples dans le cloud utilisent le [jeu de données UCI sur les dossiers cliniques d’insuffisance cardiaque](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
La leçon 19 indique le fichier source exact et sa somme de contrôle, utilisés dans les deux leçons sur le cloud. Le jeu de données dispose également d’un
miroir sur Kaggle partagé par Larxel ; [miroir sur Kaggle partagé par Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
ne remplacez pas silencieusement les octets de ce miroir par ceux de la source vérifiée.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->