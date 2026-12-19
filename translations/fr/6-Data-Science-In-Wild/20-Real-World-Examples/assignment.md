# Explorer un jeu de données Planetary Computer

## Instructions

Utilisez le [Catalogue](https://planetarycomputer.microsoft.com/catalog) et l’
[Explorer](https://planetarycomputer.microsoft.com/explore) publics pour étudier un
exemple simple et reproductible lié à la durabilité. Aucun abonnement Azure, aucune
demande de compte ni aucun Hub géré ne sont nécessaires pour cette activité principale.

1. Lisez le [guide de l’Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   ainsi que la description, la licence, les fournisseurs, les unités et la résolution d’une collection.
2. Sélectionnez [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   ou une autre collection documentée. Pour un exemple délimité, utilisez la
   région de Seattle (longitude de -122,4 à -122,2 ; latitude de 47,5 à 47,7) et le mois de juillet 2023.
3. Affichez une seule scène avant d’élargir la requête. Notez l’identifiant de la collection/de l’élément,
   l’emprise géographique, les dates, les bandes sélectionnées/l’échelle de couleurs et la date d’accès. Ne
   téléchargez pas une collection entière.
4. Incluez une capture d’écran et une description textuelle des mêmes éléments visibles.
   Distinguez vos observations des hypothèses qui nécessitent davantage de données.

### Alternative fondée sur les métadonnées publiques

L’exemple Python suivant, qui utilise la bibliothèque standard, lit au maximum une page contenant un
élément. Il nécessite une connexion Internet, mais ni connexion à un compte ni calcul payant. Il ne télécharge pas
de rasters satellite et ne prouve pas que l’Explorer les a affichés.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Cette requête a renvoyé `LC08_L2SP_046027_20230731_02_T1` lors de l’examen du 11 décembre 2026.
L’ordre ou le contenu du Catalogue peut changer ; notez l’élément réellement
reçu plutôt que d’imposer cet identifiant. L’emprise d’une scène peut dépasser
l’emprise géographique demandée. Les métadonnées décrivent une observation, et non une
conclusion environnementale.

Ouvrez le lien HTTPS de prévisualisation renvoyé pour voir cette scène sans télécharger
ses bandes raster en pleine résolution. Le fichier PNG de 1,24 Mo de l’exemple a été récupéré et
inspecté visuellement lors de l’examen : il montre de l’eau, des zones aménagées, de la végétation,
des montagnes et des nuages lumineux épars/de la neige. Ces observations ne démontrent pas
un changement d’utilisation des terres ni une tendance climatique. Notez les bandes rouge/verte/bleue sélectionnées et
les paramètres de couleur dans le lien renvoyé ; la validation de l’Explorer interactif reste une
vérification distincte.

### Solution de repli hors ligne

Si le service, le navigateur ou le réseau est indisponible, utilisez cette illustration historique
de l’Explorer fournie. Ajoutez la mention **illustration historique, pas une nouvelle requête**.
Décrivez uniquement ce qui est visible ; indiquez que la collection/la date/les détails des bandes sont
inconnus et expliquez ce qu’il faudrait vérifier. Vous pouvez répondre aux cinq mêmes
questions, mais ne devez pas prétendre avoir effectué une nouvelle mesure environnementale ou validé l’interface
actuelle.

![Interface historique de Planetary Computer Explorer utilisée pour la critique hors ligne](../../../../translated_images/fr/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Votre tâche

Répondez aux cinq questions :

1. Quelles sont les caractéristiques, les unités et la couverture spatiale/temporelle du jeu de données ?
2. Quelles observations la visualisation permet-elle de faire, et qu’est-ce qui reste une hypothèse ?
3. Comment ces observations pourraient-elles éclairer une question de durabilité ?
4. Quelles limites découlent de la résolution, des nuages, de l’échantillonnage, de la période ou du rendu ?
5. Quelle autre visualisation serait utile et de quelles données supplémentaires aurait-elle besoin ?

## Prolongement facultatif

Utilisez le notebook d’exemple documenté de la collection sur **votre ordinateur local** pour
explorer un petit sous-ensemble et créer l’autre visualisation. Prenez d’abord connaissance des
exigences relatives aux dépendances, à la taille du téléchargement et aux licences. Les URL signées des ressources
peuvent expirer ; utilisez le processus de signature Planetary Computer documenté plutôt que de
publier des jetons. Le traitement dans le cloud n’est pas nécessaire et n’est pas autorisé dans le cadre
de cet exercice.

## Grille d’évaluation

| Exemplaire | Satisfaisant | À améliorer |
| --- | --- | --- |
| Répond aux cinq questions ; consigne la requête reproductible/les choix de rendu ou indique clairement le recours à la solution hors ligne ; cite la licence/le fournisseur ; distingue les observations, les incertitudes et les hypothèses liées à la durabilité ; fournit une alternative textuelle. | Répond aux cinq questions en indiquant une source et certaines limites, mais la reproductibilité ou l’interprétation manque de détails. | Omet des questions ou l’attribution, présente l’image historique comme une preuve récente ou tire des conclusions non étayées par la visualisation. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->