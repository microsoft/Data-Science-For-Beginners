# Proyecto de visualización de datos de Dangerous Liaisons

Para empezar, instala npm y Node.js **20.19+ o 22.12+**. Instala las dependencias (`npm ci`) y luego ejecuta el proyecto localmente (`npm run serve`).

## Configuración del proyecto
```
npm ci
```

### Compila y recarga en caliente para desarrollo
```
npm run serve
```

### Compila y minimiza para producción
```
npm run build
```

### Comprueba el código con ESLint
```
npm run lint
```

### Personaliza la configuración
Consulta la [referencia de configuración de Vite](https://vite.dev/config/).
El servidor de desarrollo escucha únicamente en localhost. Los archivos de producción se escriben en `dist`.
La compilación de compatibilidad de Vue mantiene funcionando el componente `vue-d3-network`
de la lección sin conservar la cadena de dependencias obsoleta de Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->