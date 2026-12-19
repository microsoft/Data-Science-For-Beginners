# Projet de visualisation de données Dangerous Liaisons

Utilisez une version de Node.js prise en charge, conforme au profil défini pour l’ensemble du dépôt dans [INSTALLATION.md](../../../INSTALLATION.md), qui satisfait également à l’exigence de version de cette application. npm est inclus avec Node.js. Exécutez les commandes suivantes depuis ce `solution` répertoire.

## Configuration du projet

```shell
npm ci
```

### Compile et recharge à chaud en mode développement

```shell
npm run serve
```

### Compile et réduit la taille pour la production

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
La version de compatibilité de Vue maintient le composant de la leçon `vue-d3-network` fonctionnel
sans conserver la chaîne de dépendances obsolète de Vue CLI.

### Valider le graphe

Exécutez `npm test` ici pour vérifier l’identité des deux jeux de données (176 lettres et 15 caractères, dont la lettre 1) et le rejet des noms inconnus. Le code de démarrage `createLinks()` reste un exercice. L’adaptateur D3 copie les nœuds et les liens dans l’état non réactif de la simulation afin que les mises à jour des coordonnées par D3 ne déclenchent pas continuellement les observateurs d’entrée de Vue ; son rappel à chaque tick actualise le graphe affiché, et le démontage arrête la simulation.

Pour les tests dans le navigateur, préparez Chromium pour Playwright en suivant votre procédure approuvée d’installation du navigateur. Vous pouvez indiquer `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` un exécutable Chromium existant au lieu d’en télécharger un. Depuis la racine du dépôt, créez les deux applications en dehors des répertoires de sortie du code source, puis exécutez :

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Le test démarre un serveur accessible uniquement via l’interface de bouclage, bloque les requêtes du navigateur vers l’extérieur, vérifie les nœuds/les liens, l’animation, le redimensionnement et le démontage, enregistre des captures d’écran dans `3-Data-Visualization/artifacts`, puis ferme le navigateur et le serveur. Installez les dépendances dans les deux répertoires d’application avant la compilation ; Playwright est une dépendance de développement de la solution uniquement.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->