# Projet de visualisation des données de Dangerous Liaisons

Utilisez une version prise en charge de Node.js indiquée dans le profil à l’échelle du dépôt dans [INSTALLATION.md](../../../INSTALLATION.md), qui satisfait également à l’exigence de moteur de cette application. npm est inclus avec Node.js. Exécutez les commandes suivantes depuis ce `starter` répertoire.

## Configuration du projet

```shell
npm ci
```

### Compile et recharge à chaud pour le développement

```shell
npm run serve
```

### Compile et réduit pour la production

```shell
npm run build
```

### Vérifie le code avec ESLint

```shell
npm run lint
```

### Personnaliser la configuration

Consultez la [référence de configuration de Vite](https://vite.dev/config/).
Le serveur de développement écoute uniquement sur localhost. Les fichiers de production sont écrits dans `dist`.
La version de compatibilité de Vue permet au composant de la leçon `vue-d3-network` de fonctionner
sans conserver l’ancienne chaîne de dépendances de Vue CLI.

`createLinks()` dans `src/components/Nodes.vue` est volontairement inachevé : le projet de démarrage affiche 15 nœuds de caractères isolés jusqu’à ce que vous l’implémentiez. Suivez l’ [algorithme de la leçon qui préserve l’identité](../README.md); la solution de référence comporte 176 liens. Consultez les [instructions de validation de la solution](../solution/README.md#validate-the-graph) pour les vérifications du jeu de données et du navigateur communes aux deux applications.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->