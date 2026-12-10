# Cuestionarios

Estos cuestionarios son los cuestionarios previos y posteriores a las clases del currículo de ciencia de datos en https://aka.ms/datascience-beginners
## Cómo añadir un conjunto de cuestionarios traducido

Añade la traducción de un cuestionario creando estructuras de cuestionarios coincidentes en las carpetas `assets/translations`. Los cuestionarios canónicos están en `assets/translations/en`. Los cuestionarios están divididos en varios grupos. Asegúrate de que la numeración coincida con la sección de cuestionarios correspondiente. En total, este currículo tiene 40 cuestionarios y el recuento empieza en 0.

Después de editar las traducciones, edita el archivo index.js de la carpeta de traducción para importar todos los archivos siguiendo las convenciones de `en`.

Edita el archivo `index.js` en `assets/translations` para importar los nuevos archivos traducidos.

Luego, edita el menú desplegable de `App.vue` en esta aplicación para añadir tu idioma. Haz coincidir la abreviatura localizada con el nombre de la carpeta de tu idioma.

Por último, edita todos los enlaces a cuestionarios en las lecciones traducidas, si existen, para incluir esta localización como parámetro de consulta: por ejemplo, `?loc=fr`.



## Configuración del proyecto

Usa Node.js 22.13.0+ (22.x), 24+ (24.x) o 26+, y npm.
Ejecuta estos comandos desde `quiz-app`:

```sh
npm ci
```

### Compila y recarga automáticamente para el desarrollo

```
npm run serve
```

### Compila y minimiza para producción

```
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

Las pruebas cubren el enrutamiento de cuestionarios, la selección de la configuración regional, la retroalimentación de las respuestas y la finalización.

### Personaliza la configuración

La aplicación usa Vue 3, Vue Router 4, vue-i18n 11 y Vite. Consulta la
[referencia de configuración de Vite](https://vite.dev/config/). Vue CLI y Babel ya no
son necesarios. Los datos de los cuestionarios siguen en `src/assets/translations`; se muestran
como texto sin formato, no se compilan como plantillas de mensajes de vue-i18n.

La base pública predeterminada es `/`. Para implementar en una subruta, ejecuta
`npm run build -- --base=/quizzes/` (o `npm run serve -- --base=/quizzes/`
para el desarrollo local). El historial del enrutador y las URL de los recursos usan esa misma base.
Configura el host para que sirva `index.html` para las rutas del historial, como `/quiz/0`;
para una implementación en una subruta, limita también esa alternativa a la subruta.
Los archivos `public/routes.json` existentes y el favicon se copian a `dist` sin cambios.
Implementa `dist`, no la carpeta de origen. Los archivos `dist` incluidos en el control de versiones se regeneran
con `npm run build`; vuelve a compilar después de cambios en las dependencias o el código fuente.

`?loc=en`, `?loc=es` y la traducción parcial existente de `?loc=fr` siguen
siendo compatibles. Los parámetros de configuración regional desconocidos o repetidos usan el inglés como alternativa.
Los enlaces de inicio y de los cuestionarios conservan la configuración regional seleccionada.

Créditos: Gracias a la versión original de esta aplicación de cuestionarios: https://github.com/arpan45/simple-quiz-vue

## Implementación en Azure

Aquí tienes una guía paso a paso para empezar:

1. Haz un fork de un repositorio de GitHub
Asegúrate de que el código de tu aplicación web estática esté en tu repositorio de GitHub. Haz un fork de este repositorio.

2. Crea una aplicación web estática de Azure
- Crea una [cuenta de Azure](http://azure.microsoft.com)
- Ve al [portal de Azure](https://portal.azure.com) 
- Haz clic en «Crear un recurso» y busca «Static Web App».
- Haz clic en «Crear».

3. Configura la aplicación web estática
- Conceptos básicos: Suscripción: Selecciona tu suscripción de Azure.
- Grupo de recursos: Crea un grupo de recursos nuevo o usa uno existente.
- Nombre: Proporciona un nombre para tu aplicación web estática.
- Región: Elige la región más cercana a tus usuarios.

- #### Detalles de implementación:
- Origen: Selecciona «GitHub».
- Cuenta de GitHub: Autoriza a Azure para acceder a tu cuenta de GitHub.
- Organización: Selecciona tu organización de GitHub.
- Repositorio: Elige el repositorio que contiene tu aplicación web estática.
- Rama: Selecciona la rama desde la que quieres implementar.

- #### Detalles de compilación:
- Ajustes preestablecidos de compilación: Elige el framework con el que está creada tu aplicación (p. ej., React, Angular, Vue, etc.).
- Ubicación de la aplicación: Especifica la carpeta que contiene el código de tu aplicación (p. ej., / si está en la raíz).
- Ubicación de la API: Si tienes una API, especifica su ubicación (opcional).
- Ubicación de salida: Especifica la carpeta donde se genera el resultado de la compilación (p. ej., build o dist).

4. Revisa y crea
Revisa la configuración y haz clic en «Crear». Azure configurará los recursos necesarios y creará un flujo de trabajo de GitHub Actions en tu repositorio.

5. Flujo de trabajo de GitHub Actions
Azure creará automáticamente un archivo de flujo de trabajo de GitHub Actions en tu repositorio (.github/workflows/azure-static-web-apps-<name>.yml). Este flujo de trabajo gestionará el proceso de compilación e implementación.

6. Supervisa la implementación
Ve a la pestaña «Actions» de tu repositorio de GitHub.
Deberías ver un flujo de trabajo en ejecución. Este flujo de trabajo compilará e implementará tu aplicación web estática en Azure.
Cuando termine el flujo de trabajo, tu aplicación estará disponible en la URL de Azure proporcionada.

### Ejemplo de archivo de flujo de trabajo

Este es un ejemplo de cómo podría ser el archivo de flujo de trabajo de GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Recursos adicionales
- [Documentación de Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentación de GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->