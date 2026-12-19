# Cuestionarios

Estos cuestionarios son los cuestionarios previos y posteriores a las clases del currículo de ciencia de datos en https://aka.ms/datascience-beginners
## Cómo añadir un conjunto de cuestionarios traducido

Agrega una traducción de un cuestionario creando estructuras de cuestionario coincidentes en las `src/assets/translations` carpetas. Los cuestionarios canónicos están en `src/assets/translations/en`. Los cuestionarios están divididos en varios grupos. Asegúrate de que la numeración coincida con la sección correcta del cuestionario. Hay 40 cuestionarios en total en este plan de estudios, y el recuento comienza en 0.

Después de editar las traducciones, edita el archivo index.js de la carpeta de traducción para importar todos los archivos siguiendo las convenciones de `en`.

Edita el `index.js` archivo en `src/assets/translations` para importar los nuevos archivos traducidos.

Luego, edita el menú desplegable de `App.vue` en esta aplicación para añadir tu idioma. Haz coincidir la abreviatura localizada con el nombre de la carpeta de tu idioma.

Por último, edita todos los enlaces a cuestionarios en las lecciones traducidas, si existen, para incluir esta localización como parámetro de consulta: por ejemplo, `?loc=fr`.



## Configuración del proyecto

Usa Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), o 26+ y npm.
Las comprobaciones de entrega compartidas se ejecutaron con Node.js 22.24.0.
Ejecuta estos comandos desde `quiz-app`:

```sh
npm ci
```

### Compila y recarga automáticamente para el desarrollo

```sh
npm run serve
```

Abre la dirección que muestra Vite, normalmente `http://localhost:5173`.

### Compila y minimiza para producción

```sh
npm run build
```

### Analiza los archivos

```sh
npm run lint
```

Para aplicar correcciones automáticas, ejecuta `npm run lint -- --fix`.

### Ejecuta pruebas de regresión

```sh
npm test
npm audit
```

Las pruebas validan los 40 identificadores de cuestionarios en inglés y sus claves de respuesta, así como el comportamiento de cada pregunta en cuanto a
respuestas incorrectas/reintentos/finalización, recuperación de identificadores no válidos, selección de idioma,
Las preguntas avanzan según los datos de cada cuestionario, no según un número de preguntas codificado de forma fija.
Al completarse, se ocultan los botones de respuesta.

### Personaliza la configuración

La aplicación usa Vue 3, Vue Router 4, vue-i18n 11 y Vite. Consulta la
[referencia de configuración de Vite](https://vite.dev/config/). Vue CLI y Babel ya no
son necesarios. Los datos de los cuestionarios siguen en `src/assets/translations`; se muestran
como texto sin formato, no se compilan como plantillas de mensajes de vue-i18n.

La base pública predeterminada es `/`. Para una implementación en una subruta, ejecuta
`npm run build -- --base=/quizzes/` (o `npm run serve -- --base=/quizzes/`
para el desarrollo local). El historial del router y las URL de los recursos usan esa misma base.
Configura el host para que sirva `index.html` para rutas del historial como `/quiz/0`;
para una implementación en una subruta, limita también ese fallback a la subruta.
`public/staticwebapp.config.json` proporciona el fallback del historial de Azure Static
Web Apps para la implementación en la raíz; se excluyen los recursos para que los archivos faltantes devuelvan 404.
Para una implementación en una subruta, cambia el fallback del host a `/quizzes/index.html`.
La configuración en desuso `routes.json` no se utiliza.
Despliega `dist`, no la carpeta de origen. Los archivos rastreados `dist` se regeneran
con `npm run build`; recompila después de cambios en las dependencias o el código fuente.

`?loc=en`, `?loc=es`, y la traducción parcial existente `?loc=fr` sigue siendo compatible
es compatible. Los parámetros de configuración regional desconocidos o repetidos recurren al inglés.
Los enlaces a Inicio y a los cuestionarios conservan la configuración regional seleccionada.
Los ID de cuestionario no válidos muestran un enlace de recuperación en lugar de una tarjeta de cuestionario vacía.

Desde la raíz del repositorio, `npm run test:browser` genera copias aisladas de producción
para `/` y `/quizzes/`, prueba las cargas directas y las recargas en Chromium y luego
comprueba la barra lateral de Docsify y las imágenes locales. Elimina sus copias de compilación y
detiene su servidor local incluso si falla; nunca reemplaza ninguno de los `dist` archivos versionados.
La parte de Docsify requiere acceso a los recursos CDN fijados en `index.html`.

Créditos: Gracias a la versión original de esta aplicación de cuestionarios: https://github.com/arpan45/simple-quiz-vue

## Implementación en Azure

La implementación en Azure es opcional; el plan de estudios y los cuestionarios locales no requieren un
recurso en la nube de pago. Revisa primero el plan seleccionado, los permisos y los costos.

Sigue la [guía de inicio rápido actual de Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
para conectar un repositorio que controles. Usa estos ajustes de compilación para esta aplicación:

| Configuración | Valor |
| --- | --- |
| Ubicación de la aplicación | `quiz-app` |
| Ubicación de la API | Déjalo vacío; esta aplicación de cuestionarios no tiene API |
| Ubicación de salida | `dist` |
| Comando de compilación | `npm run build` |

Revisa el flujo de trabajo generado para tu implementación en lugar de copiar una antigua
plantilla de flujo de trabajo. Guarda las credenciales de implementación en los secretos de GitHub Actions, nunca
en los archivos de origen ni en los resultados de los notebooks. Usa la versión compatible de Node.js descrita
arriba e instala las dependencias con `npm ci`.

La compilación copia `public/staticwebapp.config.json` en `dist`. Consulta la
[referencia de configuración](https://learn.microsoft.com/azure/static-web-apps/configuration)
para el respaldo de navegación y las implementaciones en subrutas. Después de la implementación, abre y
vuelve a cargar una URL directa del cuestionario como `/quiz/0?loc=en`; confirma que las URL de recursos que faltan
devuelvan 404 en lugar del punto de entrada HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->