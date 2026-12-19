# Guía de uso

Esta guía ofrece ejemplos y flujos de trabajo habituales para usar el currículo Ciencia de datos para principiantes.

## Índice

- [Cómo usar este currículo](#how-to-use-this-curriculum)
- [Cómo trabajar con las lecciones](#working-with-lessons)
- [Cómo trabajar con los cuadernos de Jupyter](#working-with-jupyter-notebooks)
- [Cómo usar la aplicación de cuestionarios](#using-the-quiz-application)
- [Flujos de trabajo habituales](#common-workflows)
- [Consejos para quienes aprenden por su cuenta](#tips-for-self-learners)
- [Consejos para docentes](#tips-for-teachers)

## Cómo usar este currículo

Este currículo está diseñado para ser flexible y se puede usar de varias maneras:

- **Aprendizaje a tu propio ritmo**: Avanza por las lecciones de forma independiente y a tu propio ritmo
- **Enseñanza en el aula**: Úsalo como un curso estructurado con instrucción guiada
- **Grupos de estudio**: Aprende en colaboración con tus compañeros
- **Formato de taller**: Sesiones intensivas de aprendizaje a corto plazo

## Cómo trabajar con las lecciones

Cada lección sigue una estructura uniforme para maximizar el aprendizaje:

### Estructura de la lección

1. **Cuestionario previo a la lección**: Pon a prueba tus conocimientos actuales
2. **Apunte visual** (Opcional): resumen visual de los conceptos clave
3. **Vídeo** (Opcional): contenido de vídeo complementario
4. **Lección escrita**: Conceptos y explicaciones fundamentales
5. **Cuaderno de Jupyter**: Ejercicios prácticos de programación
6. **Tarea**: Pon en práctica lo que has aprendido
7. **Cuestionario posterior a la lección**: Refuerza lo que has aprendido

### Ejemplo de flujo de trabajo para una lección

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Cómo trabajar con los cuadernos de Jupyter

### Iniciar Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Ejecutar celdas del cuaderno

1. **Ejecutar una celda**: Pulsa `Shift + Enter` o haz clic en el botón "Ejecutar"
2. **Ejecutar todas las celdas**: En JupyterLab, selecciona "Run" → "Run All Cells"
3. **Reiniciar el kernel**: Si tienes problemas, selecciona "Kernel" → "Restart"

### Ejemplo: trabajar con datos en un cuaderno

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Guardar el trabajo

- Jupyter guarda automáticamente de forma periódica
- Guardar manualmente: pulsa `Ctrl + S` (o `Cmd + S` en macOS)
- Tu progreso se guarda en el archivo `.ipynb` archivo

## Cómo usar la aplicación de cuestionarios

### Ejecutar la aplicación de cuestionarios localmente

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Realizar cuestionarios

1. Los cuestionarios previos a la lección están enlazados al principio de cada lección
2. Los cuestionarios posteriores a la lección están enlazados al final de cada lección
3. Cada cuestionario tiene 3 preguntas
4. Los cuestionarios están diseñados para reforzar el aprendizaje, no para evaluarlo exhaustivamente

### Numeración de los cuestionarios

- Los cuestionarios están numerados del 0 al 39 (40 cuestionarios en total)
- Cada lección suele tener un cuestionario previo y uno posterior
- Las URL de los cuestionarios incluyen el número del cuestionario: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Flujos de trabajo habituales

### Flujo de trabajo 1: recorrido para principiantes

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Flujo de trabajo 2: aprendizaje centrado en un tema

Si te interesa un tema específico:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Flujo de trabajo 3: aprendizaje basado en proyectos

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Flujo de trabajo 4: ciencia de datos en la nube

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Este itinerario utiliza aprendizaje automático clásico en Azure ML Studio y el
SDK v2. La IA generativa es un tema independiente y opcional: usa
[IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
para iniciarte en la IA generativa y Microsoft Foundry. No es un
requisito previo para completar estas lecciones.

## Consejos para quienes aprenden por su cuenta

### Mantén todo organizado

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Practica con regularidad

- Reserva un tiempo específico cada día o cada semana
- Completa al menos una lección por semana
- Repasa las lecciones anteriores periódicamente

### Participa en la comunidad

- Únete al [canal específico de Discord](https://aka.ms/foundry/discord)
- Comparte tu progreso y haz preguntas

### Crea tus propios proyectos

Después de completar las lecciones, aplica los conceptos a proyectos personales:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Consejos para docentes

### Preparación del aula

1. Consulta [for-teachers.md](for-teachers.md) para obtener instrucciones detalladas
2. Elige un entorno compartido, como Codespaces, y una herramienta compatible para gestionar tareas. GitHub Classroom dejó de estar disponible en agosto de 2026; consulta [for-teachers.md](for-teachers.md).
3. Establece un canal de comunicación (Discord, Slack o Teams)

### Planificación de las lecciones

**Calendario sugerido de 10 semanas:**

- **Semanas 1-2**: Introducción (Lecciones 1-4)
- **Semanas 3-4**: Trabajo con datos (Lecciones 5-8)
- **Semanas 5-6**: Visualización de datos (Lecciones 9-13)
- **Semanas 7-8**: Ciclo de vida de la ciencia de datos (Lecciones 14-16)
- **Semana 9**: Ciencia de datos en la nube (Lecciones 17-19)
- **Semana 10**: Aplicaciones del mundo real y proyectos finales (Lección 20)

### Ejecutar Docsify para acceder sin conexión

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Calificación de las tareas

- Revisa los cuadernos de los estudiantes para comprobar que hayan completado los ejercicios
- Comprueba la comprensión mediante las puntuaciones de los cuestionarios
- Evalúa los proyectos finales según los principios del ciclo de vida de la ciencia de datos

### Creación de tareas

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Trabajar sin conexión

### Descargar recursos

Los conjuntos de datos locales incluidos y las bibliotecas de Python instaladas se pueden usar sin conexión a la red. El sitio web de documentación sigue cargando recursos desde una CDN, y los cuadernos remotos, los vídeos, los cuestionarios alojados en otros sitios y los ejercicios de Azure tienen requisitos de conexión independientes. Prueba de antemano las actividades que planeas realizar en el aula sin conexión, en lugar de suponer que un clon incluye todos los recursos.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Ejecutar la documentación localmente

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Ejecutar la aplicación de cuestionarios localmente

```bash
cd quiz-app
npm run serve
```

## Acceder al contenido traducido

Hay traducciones disponibles en más de 40 idiomas:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Cada traducción conserva la misma estructura que la versión en inglés.

## Recursos adicionales

### Continúa con los currículos de Microsoft

- [Aprendizaje automático para principiantes](https://github.com/microsoft/ML-For-Beginners): profundiza en la regresión clásica, la clasificación, la agrupación en clústeres y la evaluación de modelos después de las lecciones sobre preparación de datos.
- [IA para principiantes](https://github.com/microsoft/AI-For-Beginners): explora las redes neuronales, la visión artificial y el procesamiento del lenguaje después de comprender el flujo de trabajo fundamental de los datos.
- [Desarrollo web para principiantes](https://github.com/microsoft/Web-Dev-For-Beginners): adquiere conocimientos de HTML, CSS y JavaScript antes de ampliar la visualización interactiva de la lección 13.

Estos son pasos siguientes opcionales, no requisitos previos para todas las lecciones. El itinerario en la nube de este curso sigue usando **Azure Machine Learning** para el aprendizaje automático clásico con datos tabulares, con los flujos de trabajo actuales de Studio y el SDK v2; no cambia a otra plataforma de IA.

### Sigue aprendiendo

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Itinerarios de aprendizaje adicionales
- [Centro para estudiantes](https://docs.microsoft.com/learn/student-hub) - Recursos para estudiantes
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Foro comunitario opcional sobre IA, independiente del itinerario de Azure ML clásico de este curso

### Currículos relacionados

- [IA para principiantes](https://aka.ms/ai-beginners)
- [Aprendizaje automático para principiantes](https://aka.ms/ml-beginners)
- [Desarrollo web para principiantes](https://aka.ms/webdev-beginners)
- [IA generativa para principiantes](https://aka.ms/genai-beginners)

## Obtener ayuda

- Consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md) para encontrar soluciones a problemas habituales
- Busca en [los problemas de GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Únete a nuestro [Discord](https://aka.ms/ds4beginners/discord)
- Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para informar de problemas o contribuir

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->