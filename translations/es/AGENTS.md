# AGENTS.md

## Descripción general del proyecto

Data Science for Beginners es un currículo integral de 10 semanas y 20 lecciones creado por Microsoft Azure Cloud Advocates. El repositorio es un recurso de aprendizaje que enseña conceptos fundamentales de ciencia de datos mediante lecciones basadas en proyectos, incluidos cuadernos de Jupyter, cuestionarios interactivos y tareas prácticas.

Usa [study_guide.md](study_guide.md) para el recorrido del estudiante,
[INSTALLATION.md](INSTALLATION.md) para los entornos compatibles,
[VALIDATION.md](VALIDATION.md) para las comprobaciones de aceptación y
[CHANGELOG.md](CHANGELOG.md) para el historial de actualizaciones en inglés.

**Tecnologías clave:**

- **Cuadernos de Jupyter**: Medio de aprendizaje principal, con Python 3
- **Bibliotecas de Python**: pandas, numpy, matplotlib para el análisis y la visualización de datos
- **Vue.js 3 y Vite**: Aplicación de cuestionarios (carpeta quiz-app)
- **Docsify**: Alojamiento local de la documentación; los recursos CDN aún requieren acceso a la red
- **Node.js/npm**: Gestión de paquetes para componentes de JavaScript
- **Markdown**: Todo el contenido de las lecciones y la documentación
- **R y SQL**: Ejemplos independientes en R y ejercicios locales con datos relacionales
- **Azure Machine Learning SDK v2**: Aprendizaje automático clásico con datos tabulares; se requiere un entorno de Python independiente y validación con el servicio en vivo

**Arquitectura:**

- Repositorio educativo multilingüe con amplias traducciones
- Organizado en módulos de lecciones (de 1-Introduction a 6-Data-Science-In-Wild)
- Cada lección incluye un README, cuadernos, tareas y cuestionarios
- Aplicación de cuestionarios independiente con Vue.js para evaluaciones/previas y posteriores a las lecciones
- Se puede usar GitHub Codespaces después de la configuración documentada; no hay ninguna configuración de Dev Container incluida en el repositorio

## Alcance y seguridad

Para trabajar en el currículo en inglés, modifica las fuentes originales, no las traducciones
. `scripts/english-manifest.json` define el inventario de fuentes.
Incluye `quiz-app/src/assets/translations/en` como excepción explícita a
la exclusión del directorio de traducciones.

- Conserva todos los demás árboles de traducciones, cuadernos localizados y bloques generados
  de CO-OP TRANSLATOR en los documentos raíz.
- Conserva el orden de las 20 lecciones, los identificadores de los cuestionarios y los TODO intencionales para el estudiante.
  No conviertas un ejercicio en una solución completa para conseguir que una prueba pase.
- Mantén Azure Machine Learning clásico en las lecciones 18 y 19. Los recursos relacionados de Foundry o de
  currículos de IA generativa son extensiones opcionales, no plataformas de reemplazo.
- No incluyas en las confirmaciones credenciales, configuraciones específicas de una cuenta, conjuntos de datos generados por una prueba,
  descargas de modelos ni resultados de cuadernos ejecutados.
- Usa únicamente recursos de Azure autorizados de forma explícita. Determina la cuenta,
  la suscripción, la región y la propiedad del recurso antes de una prueba en vivo; no
  debilites la autenticación, las políticas ni la configuración de recursos compartidos para hacerla pasar.

## Comandos de configuración

### Configuración del repositorio

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configuración del entorno de Python

El perfil de enseñanza local admite Python 3.12 y 3.13. CI también comprueba la
base exacta CPython 3.13.5; es un objetivo de reproducibilidad anterior, no una
recomendación de evitar parches de seguridad posteriores. No mezcles los perfiles de dependencias locales y de
ML.

En PowerShell, se puede usar un entorno sin cambiar la directiva de activación:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Para otros shells, sigue las instrucciones de activación de `INSTALLATION.md`.
Los comandos siguientes presuponen que el entorno previsto está activo; de lo contrario, usa la ruta completa de su
intérprete. Trata `requirements.in` como la especificación de dependencias directas y
como `requirements.txt` el perfil resuelto. Prueba los cambios de dependencias en lugar de reemplazar las versiones fijadas con instalaciones sin restricciones
de `latest` paquetes.

### Configuración de la aplicación de cuestionarios

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Usa una versión de Node.js que cumpla el campo `engines` . La URL de desarrollo de Vite
suele ser `http://localhost:5173`; si el puerto está ocupado, usa la dirección que indique
el servidor.

### Servidor de documentación Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configuración de proyectos de visualización

Para proyectos de visualización como meaningful-visualizations (de la lección 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

La lección 13 usa intencionalmente la compilación de compatibilidad de Vue para su componente de grafo existente. Mantén
y las versiones de `vue` emparejadas y ejecuta pruebas del comportamiento del grafo `@vue/compat` tras los cambios en las dependencias o los componentes.
Desarrollo

## Flujo de trabajo de desarrollo

### Trabajo con cuadernos de Jupyter

1. Inicia Jupyter desde la raíz del repositorio: `jupyter notebook`
2. Ve a la carpeta de la lección que quieras
3. Abre los archivos `.ipynb` para trabajar en los ejercicios
4. Sigue el directorio de trabajo y las rutas de datos auxiliares declarados en el cuaderno
5. La mayoría de los cuadernos usan pandas, numpy y matplotlib; asegúrate de que estén instalados

### Estructura de las lecciones

Cada lección suele contener:

- `README.md` - Contenido principal de la lección, con teoría y ejemplos
- `notebook.ipynb` - Ejercicios prácticos en cuadernos de Jupyter
- `assignment.ipynb` o `assignment.md` - Tareas prácticas
- `solution/` carpeta: cuadernos y código de soluciones
- `images/` carpeta: materiales visuales complementarios

### Desarrollo de la aplicación de cuestionarios

- Aplicación Vue.js 3 con recarga en caliente de Vite durante el desarrollo
- Cuestionarios almacenados en `quiz-app/src/assets/translations/`
- Cada idioma tiene su propia carpeta de traducción (en, fr, es, etc.)
- La numeración de los cuestionarios empieza en 0 y llega hasta 39 (40 cuestionarios en total)

### Cómo añadir traducciones

- Las traducciones van en la carpeta `translations/` en la raíz del repositorio
- Cada idioma tiene una estructura completa de lecciones que refleja la del inglés
- La configuración de Co-op Translator incluida en el repositorio está en
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, no es un flujo de trabajo activo.
  Confirma el proceso de traducción de los responsables de mantenimiento antes de volver a generar el contenido.
- Los cambios de traducción son una tarea aparte: lee el archivo `AGENTS.md`
  de ese idioma y conserva la estructura generada. No los incluyas en una
  actualización solo en inglés.

## Instrucciones de prueba

### Pruebas de la aplicación de cuestionarios

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Pruebas de cuadernos

- Ejecuta `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` desde la raíz del repositorio; el directorio de salida debe estar fuera del repositorio
- Mantén actualizado el inventario de recursos en inglés en `scripts/python-assets.json` vigente
- Conserva los TODO intencionales para el estudiante y las excepciones didácticas definidas de forma precisa
- Verifica que se pueda acceder a los archivos de datos y que los resultados se generen correctamente
- Comprueba que las visualizaciones se representen correctamente
- Ejecuta `python -m unittest discover -s scripts -p "test_*.py"` para los ejemplos introductorios y las protecciones del ejecutor
- Valida por separado las rutas de R, hojas de cálculo, navegador y Azure en vivo; consulta `VALIDATION.md`
- El ejecutor local de cuadernos informa que los recursos de perfiles separados están bloqueados,
  en lugar de ejecutar servicios de pago. Que el alcance local habitual se complete correctamente no significa que
  haya pasado todo el curso. Usa `--require-all` solo cuando estén disponibles todos los perfiles
  necesarios.

### Pruebas de hojas de cálculo y bases de datos

Ejecuta las pruebas de regresión de las herramientas auxiliares locales de bases de datos y hojas de cálculo desde la raíz del repositorio
:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

El segundo comando requiere LibreOffice Calc y Poppler. Vuelve a calcular
copias desechables de los libros y renderiza los gráficos; si faltan motores, la prueba queda bloqueada,
no aprobada. El flujo de trabajo en inglés ejecuta esta validación en un perfil Linux
y conserva sus evidencias. Un recorrido por la interfaz de Excel es una comprobación aparte.

La validación de Cosmos es opcional y separada del perfil local de Python. Su
herramienta auxiliar no aprovisiona una cuenta de Azure. Verifica primero la identidad elegida y
el destino de prueba dedicado, usa el acceso mínimo necesario y asigna explícitamente
la responsabilidad de limpieza. No ejecutes pruebas en la nube de pago ni flujos de inicio de sesión en el portal desde
los trabajos habituales de solicitudes de incorporación de cambios.

El trabajo del SDK sin conexión instala y comprueba los perfiles de ML y Cosmos, y luego
ejecuta sus pruebas de contrato y aislamiento sin autenticación. La ejecución de ML en vivo
usa el adaptador de puntuación de la lección en un entorno remoto revisado y versionado;
el perfil local del SDK no es ese entorno de ejecución. Registra las respuestas HTTP reales, válidas y
malformadas, antes de la limpieza, no solo las excepciones del cliente.

### Pruebas de documentación

Desde la raíz del repositorio:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Estas comprobaciones usan el inventario en inglés, conservan los bloques de traducción generados
y comprueban los destinos y anclajes locales. Las comprobaciones de Markdown también abarcan la raíz
`AGENTS.md`. No demuestran que todas las URL externas o los servicios alojados estén
disponibles. Inspecciona el documento renderizado que verá el estudiante después de cambios sustanciales
en el diseño o el contenido.

Usa `npm run test:browser` para probar el sitio web real y el flujo/del cuestionario, no solo una página del
navegador en blanco. La lección 13 tiene pruebas independientes del grafo en el navegador. Cuando corresponda,
usa `PUPPETEER_EXECUTABLE_PATH` o
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` para seleccionar un navegador compatible que esté instalado.
Mantén activado su aislamiento y detén solo los procesos creados por la prueba.

### Automatización de solicitudes de incorporación de cambios

`.github/workflows/english-curriculum-validation.yml` es el flujo de trabajo principal de aceptación
entre entornos de ejecución. `.github/workflows/curriculum-build-validation.yml`
y `.github/workflows/codeql.yml` proporcionan compilaciones complementarias y/comprobaciones de seguridad.
Cuando sea práctico, amplía los trabajos existentes en lugar de duplicar comprobaciones costosas.

- Mantén las comprobaciones habituales de solicitudes de incorporación de cambios reproducibles, sin privilegios y sin
  credenciales de Azure ni aprovisionamiento de pago.
- Fija las acciones de terceros siguiendo la práctica existente del repositorio.
  No ejecutes código de una solicitud de incorporación de cambios con un `pull_request_target`
  token con privilegios.
- Carga diagnósticos de errores útiles sin credenciales ni detalles de configuración privada. Un entorno omitido o bloqueado no es un entorno aprobado.
  No se considera aprobado un entorno de ejecución omitido o bloqueado.
- Al corregir un comportamiento, añade pruebas de regresión directamente relacionadas. Informa de la
  revisión, el entorno y el resultado del comando que se probaron realmente.

### Comprobaciones de calidad del código

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Pautas de estilo del código

### Python (Cuadernos de Jupyter)

- Sigue las pautas de estilo PEP 8 para el código Python
- Usa nombres de variables claros que expliquen los datos que se analizan
- Incluye celdas Markdown con explicaciones antes de las celdas de código
- Limita cada celda de código a un solo concepto u operación
- Usa pandas para manipular datos y matplotlib para visualizarlos
- Patrón de importación habitual:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Sigue los patrones y las prácticas recomendadas existentes para los componentes de Vue.js 3
- Configuración de ESLint en `quiz-app/eslint.config.js`
- Usa componentes de archivo único de Vue (archivos .vue)
- Mantén una arquitectura basada en componentes
- Ejecuta `npm run lint` antes de confirmar los cambios

### Documentación Markdown

- Usa una jerarquía clara de encabezados (# ## ### etc.)
- Incluye bloques de código con especificadores de lenguaje
- Añade texto alternativo a las imágenes
- Enlaza lecciones y recursos relacionados
- Procura que las líneas tengan una longitud razonable para facilitar la lectura
- Define los nuevos términos técnicos, explica por qué es importante un ejemplo y relaciónalo
  con el concepto anterior. Prefiere un lenguaje claro y alentador a las promesas
  de precisión o resultados garantizados.
- En las nuevas guías de aprendizaje, presenta las secciones antes de las listas o el código. Desarrolla los ejemplos de código
  partiendo de una base sencilla, añade una idea y luego presenta una
  operación reutilizable; explica el resultado y los errores probables.
- Conserva los anclajes útiles de los encabezados. Identifica claramente el pseudocódigo y el material histórico
  y mantén alineadas las filas de las tablas con las definiciones de sus columnas.
- Actualiza `study_guide.md` y `CHANGELOG.md` cuando un cambio afecte la ruta del estudiante
  o la experiencia de aprendizaje admitida.

### Organización de archivos

- Contenido de las lecciones en carpetas numeradas (01-defining-data-science, etc.)
- Soluciones en `solution/` subcarpetas específicas
- Las traducciones replican la estructura del inglés en la `translations/` carpeta
- Mantén los archivos de datos en `data/` o en carpetas específicas de la lección

## Compilación y despliegue

### Despliegue de la aplicación de cuestionarios

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Despliegue en Azure Static Web Apps

La aplicación quiz-app se puede desplegar en Azure Static Web Apps:

1. Crea un recurso de Azure Static Web App
2. Conéctalo al repositorio de GitHub
3. Configura los parámetros de compilación:
   - Ubicación de la aplicación: `quiz-app`
   - Ubicación de salida: `dist`
4. Configura por separado el flujo de trabajo de alojamiento y verifica un enlace profundo desplegado

Los flujos de trabajo de validación no configuran por sí solos el alojamiento de producción.
Usa `public/staticwebapp.config.json`; `routes.json` obsoleto
no es la configuración admitida. El archivo `quiz-app/dist` existente y registrado
es una excepción deliberada a la regla de resultados generados: vuelve a compilarlo a partir de los cambios finales en las fuentes,
nunca copies un paquete con hash de otra rama.

### Sitio de documentación

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Este repositorio no incluye una configuración de contenedor de desarrollo
- Sigue `INSTALLATION.md` en el entorno de Codespaces disponible
- Abre el repositorio en Codespaces desde la interfaz de GitHub
- Instala explícitamente las dependencias fijadas de Python y JavaScript

## Pautas para solicitudes de incorporación de cambios

### Antes de enviar

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formato del título de la solicitud de incorporación de cambios

- Usa títulos claros y descriptivos
- Formato: `[Component] Brief description`
- Ejemplos:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Comprobaciones obligatorias

- Asegúrate de que todo el código se ejecute sin errores
- Verifica que se ejecuten los cuadernos de referencia y las celdas declaradas de configuración de ejercicios;
  conserva los ejercicios intencionales y las excepciones didácticas definidas de forma precisa
- Confirma que las aplicaciones de Vue.js se compilen correctamente
- Comprueba que funcionen los enlaces de la documentación
- Prueba la aplicación de cuestionarios si se ha modificado
- Verifica que las traducciones generadas no relacionadas/permanezcan sin cambios
- Comprueba por separado las validaciones pertinentes de R, bases de datos, hojas de cálculo, navegador y nube;
  documenta las comprobaciones no disponibles en lugar de afirmar que una ejecución local correcta
  demuestra que todo el curso funciona

### Pautas de contribución

- Sigue el estilo y los patrones de código existentes
- Añade comentarios explicativos para la lógica compleja
- Actualiza la documentación pertinente
- Prueba los cambios en distintos módulos de lecciones, si corresponde
- Revisa el archivo CONTRIBUTING.md

## Notas adicionales

### Bibliotecas de uso común

- **pandas**: Manipulación y análisis de datos
- **numpy**: Computación numérica
- **matplotlib**: Visualización y trazado de datos
- **seaborn**: Visualización estadística de datos (algunas lecciones)
- **scikit-learn**: Aprendizaje automático (lecciones avanzadas)

### Trabajo con archivos de datos

- Archivos de datos ubicados en la `data/` carpeta o en directorios específicos de las lecciones
- La mayoría de los cuadernos espera encontrar archivos de datos en rutas relativas
- Los archivos CSV son el formato de datos principal
- Algunas lecciones usan JSON para ejemplos de datos no relacionales

### Compatibilidad multilingüe

- Más de 40 traducciones de idiomas con instrucciones de Co-op Translator en el repositorio
- El YAML de Co-op Translator es una plantilla de/referencia en
  `.github/PULL_REQUEST_TEMPLATE/`; no se ejecuta desde ese directorio
- Las traducciones están en la `translations/` carpeta con códigos de idioma
- Las traducciones de los cuestionarios están en la `quiz-app/src/assets/translations/`

### Opciones del entorno de desarrollo

1. **Desarrollo local**: Instala Python, Jupyter y Node.js localmente
2. **GitHub Codespaces**: Entorno de desarrollo alojado en el navegador con la configuración específica del curso
3. **Contenedores personalizados**: Entornos administrados por colaboradores; no se proporciona ninguna configuración de Dev Container
4. **Otros servicios de alojamiento de cuadernos**: Entornos opcionales que requieren sus propias comprobaciones de dependencias y ejecución

### Directrices para el contenido de las lecciones

- Cada lección es independiente, pero se basa en conceptos anteriores
- Los cuestionarios previos a las lecciones evalúan los conocimientos previos
- Los cuestionarios posteriores a las lecciones refuerzan el aprendizaje
- Las tareas ofrecen práctica práctica
- Los apuntes visuales ofrecen resúmenes gráficos

### Solución de problemas comunes

**Problemas con el kernel de Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Fallos de instalación de npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Errores de importación en los cuadernos:**

- Comprueba que estén instaladas todas las bibliotecas necesarias
- Usa Python 3.12 o 3.13 para el perfil local del curso; Azure ML tiene un perfil de dependencias independiente
- Asegúrate de que el entorno virtual esté activado

**Docsify no se carga:**

- Comprueba que estés sirviendo el contenido desde la raíz del repositorio
- Comprueba que `index.html` exista
- Asegúrate de tener acceso adecuado a la red (puerto 3000)

### Consideraciones de rendimiento

- Los conjuntos de datos grandes pueden tardar en cargarse en los cuadernos
- La representación de visualizaciones puede ser lenta en gráficos complejos
- El servidor de desarrollo de Vue.js permite la recarga en caliente para iterar rápidamente
- Las compilaciones de producción están optimizadas y minimizadas

### Notas de seguridad

- No se deben incluir datos confidenciales ni credenciales en el repositorio
- Prefiere el método documentado de autenticación de Azure sin claves. No incluyas
  identidades de cuenta, credenciales, fuentes de paquetes privadas ni cadenas de conexión
  en ejemplos, capturas de pantalla, resultados de cuadernos o informes públicos.
- Las lecciones relacionadas con Azure pueden requerir credenciales de una cuenta de Azure
- Mantén las dependencias actualizadas para recibir parches de seguridad

## Contribuir a las traducciones

- Sigue el proceso de traducción de los mantenedores; no actives ni cambies
  la automatización de traducciones como parte de una actualización solo en inglés
- Se agradecen las correcciones manuales para mejorar la precisión de las traducciones
- Sigue la estructura existente de carpetas de traducción
- Actualiza los enlaces de los cuestionarios para incluir el parámetro de idioma: `?loc=fr`
- Prueba que las lecciones traducidas se muestren correctamente

## Recursos relacionados

- Plan de estudios principal: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Centro para estudiantes: https://learn.microsoft.com/training/student-hub/
- Canal exclusivo de Discord: https://aka.ms/foundry/discord
- Otros planes de estudios de Microsoft: ML para principiantes, IA para principiantes, Desarrollo web para principiantes

## Mantenimiento del proyecto

- Actualizaciones periódicas para mantener el contenido al día
- Se agradecen las contribuciones de la comunidad
- Incidencias registradas en GitHub
- Las solicitudes de incorporación de cambios son revisadas por los mantenedores del plan de estudios
- Revisiones y actualizaciones mensuales del contenido

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->