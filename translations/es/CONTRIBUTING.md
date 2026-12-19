# Colaborar con Data Science for Beginners

Gracias por tu interés en contribuir al currículo de Data Science for Beginners! Damos la bienvenida a las contribuciones de la comunidad.

## Índice

- [Código de conducta](#code-of-conduct)
- [¿Cómo puedo contribuir?](#how-can-i-contribute)
- [Primeros pasos](#getting-started)
- [Pautas para las contribuciones](#contribution-guidelines)
- [Proceso de solicitudes de incorporación](#pull-request-process)
- [Pautas de estilo](#style-guidelines)
- [Acuerdo de licencia del colaborador](#contributor-license-agreement)

## Código de conducta

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obtener más información, consulta las [Preguntas frecuentes sobre el Código de conducta](https://opensource.microsoft.com/codeofconduct/faq/)
o ponte en contacto con [opencode@microsoft.com](mailto:opencode@microsoft.com) si tienes otras preguntas o comentarios.

## ¿Cómo puedo contribuir?

### Informar de errores

Si tienes preguntas sobre el curso o la configuración, pregunta en el
[canal dedicado de Discord](https://aka.ms/foundry/discord).
Si encuentras un error reproducible en una lección o ejemplo, revisa los
[problemas](https://github.com/microsoft/Data-Science-For-Beginners/issues) existentes para evitar duplicados.
Si no estás seguro de si se trata de un error, pregunta en Discord y comparte lo que has probado.
Al crear un informe de error, incluye tantos detalles como sea posible:

- **Usa un título claro y descriptivo**
- **Describe los pasos exactos para reproducir el problema**
- **Proporciona ejemplos concretos** (fragmentos de código, capturas de pantalla)
- **Describe el comportamiento que observaste y lo que esperabas**
- **Incluye los detalles de tu entorno** (sistema operativo, versión de Python, navegador)

No incluyas credenciales ni datos privados en los informes o las capturas de pantalla. Informa de las presuntas
vulnerabilidades de seguridad de forma privada, tal como se describe en [SECURITY.md](SECURITY.md).

### Sugerir mejoras

Las sugerencias de mejoras son bienvenidas! Al sugerir mejoras:

- **Usa un título claro y descriptivo**
- **Proporciona una descripción detallada de la mejora sugerida**
- **Explica por qué sería útil esta mejora**
- **Menciona funciones similares en otros proyectos, si corresponde**

### Colaborar con la documentación

Siempre agradecemos las mejoras en la documentación:

- **Corrige errores tipográficos y gramaticales**
- **Mejora la claridad de las explicaciones**
- **Añade la documentación que falte**
- **Actualiza la información obsoleta**
- **Añade ejemplos o casos de uso**

### Colaborar con el código

Damos la bienvenida a contribuciones de código, entre ellas:

- **Nuevas lecciones o ejercicios**
- **Correcciones de errores**
- **Mejoras en los cuadernos existentes**
- **Nuevos conjuntos de datos o ejemplos**
- **Mejoras en la aplicación de cuestionarios**

## Primeros pasos

### Requisitos previos

Antes de contribuir, asegúrate de tener:

1. Una cuenta de GitHub
2. Git instalado en tu sistema
3. Python 3.12 o 3.13 y el entorno raíz `requirements.txt` para las lecciones locales de Python
4. Node.js y npm (para contribuir a la aplicación de cuestionarios)
5. Familiaridad con la estructura del currículo

Consulta [INSTALLATION.md](INSTALLATION.md) para obtener instrucciones detalladas de configuración.

### Bifurcar y clonar

1. **Bifurca el repositorio** en GitHub
2. **Clona tu bifurcación** localmente:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Añade un remoto ascendente**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Crear una rama

Crea una rama nueva para tu trabajo:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Convenciones para los nombres de las ramas:

- `feature/` - Funciones o lecciones nuevas
- `fix/` - Correcciones de errores
- `docs/` - Cambios en la documentación
- `refactor/` - Refactorización del código

## Pautas para las contribuciones

### Contenido de las lecciones

Al contribuir con lecciones o modificar las existentes:

1. **Sigue la estructura existente**:
   - README.md con el contenido de la lección
   - Cuaderno de Jupyter con ejercicios
   - Tarea (si corresponde)
   - Enlace a los cuestionarios previos y posteriores

2. **Incluye estos elementos**:
   - Objetivos de aprendizaje claros
   - Explicaciones paso a paso
   - Ejemplos de código con comentarios
   - Ejercicios para practicar
   - Enlaces a recursos adicionales

3. **Asegúrate de que sea accesible**:
   - Usa un lenguaje claro y sencillo
   - Proporciona texto alternativo para las imágenes
   - Incluye comentarios en el código
   - Ten en cuenta los distintos estilos de aprendizaje

### Cuadernos de Jupyter

1. **Borra todos los resultados** antes de confirmar los cambios:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Incluye celdas Markdown** con explicaciones

3. **Usa un formato coherente**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Prueba el cuaderno** por completo antes de enviarlo

### Código Python

Sigue las pautas de estilo de [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Contribuciones a la aplicación de cuestionarios

Al modificar la aplicación de cuestionarios:

1. **Haz pruebas localmente**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Ejecuta el linter**:
   ```bash
   npm run lint
   ```

3. **Asegúrate de que la compilación se realice correctamente**:
   ```bash
   npm run build
   ```

4. **Sigue la guía de estilo de Vue.js** y los patrones existentes

### Traducciones

Al añadir o actualizar traducciones:

1. Sigue la estructura de la carpeta `translations/` de traducciones
2. Usa el código del idioma como nombre de la carpeta (por ejemplo, `fr` para francés)
3. Mantén la misma estructura de archivos que la versión en inglés
4. Actualiza los enlaces de los cuestionarios para incluir el parámetro de idioma: `?loc=fr`
5. Prueba todos los enlaces y el formato

## Proceso de solicitudes de incorporación

### Antes de enviar

1. **Actualiza tu rama** con los cambios más recientes:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Prueba tus cambios**:
   - Ejecuta todos los cuadernos modificados
   - Prueba la aplicación de cuestionarios si la modificaste
   - Verifica que todos los enlaces funcionen
   - Comprueba que no haya errores ortográficos ni gramaticales

3. **Confirma tus cambios**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Escribe mensajes de confirmación claros:
   - Usa el tiempo presente («Add feature» y no «Added feature»)
   - Usa el modo imperativo («Move cursor to...» y no «Moves cursor to...»)
   - Limita la primera línea a 72 caracteres
   - Haz referencia a problemas y solicitudes de incorporación cuando sea pertinente

4. **Envía los cambios a tu bifurcación**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Crear la solicitud de incorporación

1. Ve al [repositorio](https://github.com/microsoft/Data-Science-For-Beginners)
2. Haz clic en «Pull requests» → «New pull request»
3. Haz clic en «compare across forks»
4. Selecciona tu bifurcación y tu rama
5. Haz clic en «Create pull request»

### Formato del título de la solicitud de incorporación

Usa títulos claros y descriptivos que sigan este formato:

```text
[Component] Brief description
```

Ejemplos:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Descripción de la solicitud de incorporación

Incluye en la descripción de tu solicitud de incorporación:

- **Qué**: ¿Qué cambios hiciste?
- **Por qué**: ¿Por qué son necesarios estos cambios?
- **Cómo**: ¿Cómo implementaste los cambios?
- **Pruebas**: ¿Cómo probaste los cambios?
- **Capturas de pantalla**: Incluye capturas de pantalla si los cambios son visuales
- **Problemas relacionados**: Enlace a los problemas relacionados (p. ej., «Corrige #123")

### Proceso de revisión

1. **Las comprobaciones automatizadas** se ejecutarán en tu solicitud de incorporación
2. **Los responsables del mantenimiento revisarán** tu contribución
3. **Responde a los comentarios** haciendo confirmaciones adicionales
4. Una vez aprobada, una persona **responsable del mantenimiento combinará** tu solicitud de incorporación

### Después de combinar tu solicitud de incorporación

1. Elimina tu rama:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Actualiza tu bifurcación:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Pautas de estilo

### Markdown

- Usa niveles de encabezado coherentes
- Deja líneas en blanco entre las secciones
- Usa bloques de código con especificadores de lenguaje:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Añade texto alternativo a las imágenes: `![Alt text](image.png)`
- Procura que las líneas tengan una longitud razonable (de unos 80 a 100 caracteres)

### Python

- Sigue la guía de estilo PEP 8
- Usa nombres de variables significativos
- Añade docstrings a las funciones
- Incluye sugerencias de tipos cuando corresponda:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Sigue los patrones existentes para componentes de Vue.js 3
- Usa la configuración de ESLint proporcionada
- Escribe componentes modulares y reutilizables
- Añade comentarios para la lógica compleja

### Organización de archivos

- Mantén juntos los archivos relacionados
- Usa nombres de archivo descriptivos
- Sigue la estructura de directorios existente
- No confirmes archivos innecesarios (.DS_Store, .pyc, node_modules, etc.)

## Acuerdo de licencia del colaborador

Este proyecto agradece las contribuciones y sugerencias. La mayoría de las contribuciones requieren que
aceptes un Acuerdo de licencia del colaborador ((CLA)) en el que declaras que tienes derecho a
y que, de hecho, nos otorgas los derechos para usar tu contribución. Para obtener más información, visita
https://cla.microsoft.com.

Al enviar una solicitud de incorporación, un bot de CLA determinará automáticamente si necesitas
proporcionar un CLA y añadirá la información correspondiente a la solicitud (por ejemplo, una etiqueta o un comentario). Solo tienes que seguir las
instrucciones que proporcione el bot. Solo tendrás que hacerlo una vez para todos los repositorios que usan nuestro CLA.

## ¿Tienes preguntas?

Si necesitas ayuda con el curso o la configuración, pregunta en el
[canal dedicado de Discord](https://aka.ms/foundry/discord).
Consulta [SUPPORT.md](SUPPORT.md) para obtener guías de configuración e
instrucciones para informar de errores reproducibles o solicitar funciones.

## ¡Gracias!!

¡Tus contribuciones mejoran este currículo para todos! Gracias por dedicar tiempo a contribuir.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->