# Projet de visualisation de données Liaisons dangereuses

Pour commencer, installez npm et Node.js **20.19+ ou 22.12+**. Installez les dépendances (`npm ci`), puis exécutez le projet localement (`npm run serve`).

## Configuration du projet
```
npm ci
```

### Compile et recharge à chaud pour le développement
```
npm run serve
```

### Compile et minifie pour la production
```
npm run build
```

### Vérifie le code avec ESLint
```
npm run lint
```

### Personnaliser la configuration
Consultez la [référence de configuration de Vite](https://vite.dev/config/).
Le serveur de développement écoute uniquement sur l’hôte local. Les fichiers de production sont écrits dans `dist`.
Le build de compatibilité de Vue permet au composant `vue-d3-network` de la leçon de fonctionner
sans conserver la chaîne de dépendances obsolète de Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->