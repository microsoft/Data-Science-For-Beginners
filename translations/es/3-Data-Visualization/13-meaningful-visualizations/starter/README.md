# Proyecto de visualización de datos de Dangerous Liaisons

Usa una versión compatible de Node.js del perfil de todo el repositorio en [INSTALLATION.md](../../../INSTALLATION.md), que también cumple el requisito de versión de Node.js de esta aplicación. npm se incluye con Node.js. Ejecuta los siguientes comandos desde este `starter` directorio.

## Configuración del proyecto

```shell
npm ci
```

### Compila y recarga en caliente para el desarrollo

```shell
npm run serve
```

### Compila y minimiza para producción

```shell
npm run build
```

### Comprueba el código con ESLint

```shell
npm run lint
```

### Personalizar la configuración

Consulta la [referencia de configuración de Vite](https://vite.dev/config/).
El servidor de desarrollo solo escucha en localhost. Los archivos de producción se escriben en `dist`.
La compilación de compatibilidad de Vue mantiene el `vue-d3-network` componente de la lección en funcionamiento
sin conservar la obsoleta cadena de dependencias de Vue CLI.

`createLinks()` en `src/components/Nodes.vue` está deliberadamente sin terminar: el proyecto inicial muestra 15 nodos de personaje aislados hasta que lo implementes. Sigue el [algoritmo de la lección que preserva la identidad](../README.md); la solución de referencia tiene 176 enlaces. Consulta las [instrucciones para validar la solución](../solution/README.md#validate-the-graph) para ver las comprobaciones del conjunto de datos y del navegador compartidas por ambas aplicaciones.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->