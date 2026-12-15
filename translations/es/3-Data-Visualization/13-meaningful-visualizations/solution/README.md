# Proyecto de visualización de datos de Dangerous Liaisons

Usa una versión compatible de Node.js del perfil para todo el repositorio en [INSTALLATION.md](../../../INSTALLATION.md), que también cumple el requisito de motor de esta aplicación. npm se incluye con Node.js. Ejecuta los siguientes comandos desde este `solution` directorio.

## Configuración del proyecto

```shell
npm ci
```

### Compila y recarga automáticamente para el desarrollo

```shell
npm run serve
```

### Compila y minifica para producción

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

### Validar el grafo

Ejecuta `npm test` aquí para comprobar la identidad de ambos conjuntos de datos (176 letras y 15 caracteres, incluida la letra 1) y el rechazo de nombres desconocidos. El código inicial `createLinks()` sigue siendo un ejercicio. El adaptador de D3 copia los nodos y enlaces al estado no reactivo de la simulación para que las actualizaciones de coordenadas de D3 no activen repetidamente los observadores de entrada de Vue; su función de actualización refresca el grafo renderizado y, al desmontarlo, detiene la simulación.

Para las pruebas en el navegador, prepara Chromium para Playwright mediante el proceso aprobado de instalación del navegador. Puedes hacer que `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` apunte a un ejecutable de Chromium existente en lugar de descargar uno. Desde la raíz del repositorio, compila ambas aplicaciones fuera de los directorios de salida del código fuente y luego ejecuta:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

La prueba inicia un servidor solo de loopback, bloquea las solicitudes externas del navegador y comprueba los nodos/enlaces, la animación, el cambio de tamaño y el desmontaje; guarda capturas de pantalla en `3-Data-Visualization/artifacts`y cierra el navegador y el servidor. Instala las dependencias en los directorios de ambas aplicaciones antes de compilar; Playwright es una dependencia de desarrollo solo de la solución.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->