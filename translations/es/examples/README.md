# Ejemplos de ciencia de datos para principiantes

Te damos la bienvenida al directorio de ejemplos! Esta colección de ejemplos sencillos y bien comentados está diseñada para ayudarte a iniciarte en la ciencia de datos, incluso si eres principiante absoluto.

## 📚 Qué encontrarás aquí

Cada ejemplo es independiente e incluye:

- **Comentarios claros** que explican cada paso
- **Código sencillo y legible** que demuestra un concepto a la vez
- **Contexto del mundo real** para ayudarte a entender cuándo y por qué usar estas técnicas
- **Resultado esperado** para que sepas qué buscar

## 🚀 Cómo empezar

### Requisitos previos

Antes de ejecutar estos ejemplos, asegúrate de tener:

- El entorno de la [Guía de instalación](../INSTALLATION.md): CPython 3.13.5 es la versión de referencia reproducible para la enseñanza; también se admiten Python 3.12 y las versiones de mantenimiento de 3.13. Lee la advertencia de seguridad de la guía antes de elegir la versión de parche exacta más antigua.
- Conocimientos básicos para ejecutar scripts de Python

### Instalación de las bibliotecas necesarias

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Ejecutar los ejemplos

Los scripts localizan los conjuntos de datos incluidos en relación con sus propios archivos, por lo que funcionan tanto desde la raíz del repositorio como desde `examples`. Por ejemplo:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

El ejemplo 05 se pausa después de plantear sus preguntas. Usa `--no-pause` para ejecutarlo sin supervisión. Los ejemplos 04 y 05 generan cuatro gráficos de miel y dos gráficos de aves, respectivamente; sin `--output-dir`, las imágenes se guardan en el directorio actual. No incluyas los gráficos generados en el repositorio. En una máquina sin pantalla, configura `MPLBACKEND=Agg` en la shell antes de ejecutar el script.

Resultados esperados: el ejemplo 01 muestra un promedio de **87.60** y la puntuación más alta de Diana: **95**; el ejemplo 02 carga **443 filas y 13 columnas**; el ejemplo 03 identifica **ND** con **33,120,000 libras** en 2012. El ejemplo 05 identifica al cisne mudo como el ave más pesada y al águila calva como el ave con mayor envergadura en los datos incluidos. Estos son resultados de conjuntos de datos históricos, no estimaciones actuales de población o producción.

Ejecuta `python -m unittest discover -s scripts -p "test_examples.py"` desde la raíz del repositorio para comprobar los scripts, los directorios de trabajo, la salida redirigida y los archivos PNG generados.

## 📖 Descripción general de los ejemplos

### 1. Hola, mundo: estilo de ciencia de datos

**Archivo:** `01_hello_world_data_science.py`

Tu primer programa de ciencia de datos! Aprende a:

- Cargar un conjunto de datos sencillo
- Mostrar información básica sobre tus datos
- Imprimir tu primer resultado de ciencia de datos

Ideal para principiantes absolutos que quieren ver su primer programa de ciencia de datos en acción.

---

### 2. Cargar y explorar datos

**Archivo:** `02_loading_data.py`

Aprende los fundamentos del trabajo con datos:

- Leer datos de archivos CSV
- Ver las primeras filas de tu conjunto de datos
- Obtener estadísticas básicas sobre tus datos
- Entender los tipos de datos

Este suele ser el primer paso de cualquier proyecto de ciencia de datos!

---

### 3. Análisis de datos sencillo

**Archivo:** `03_simple_analysis.py`

Realiza tu primer análisis de datos:

- Calcular estadísticas básicas (media, mediana y moda)
- Encontrar los valores máximo y mínimo
- Contar las apariciones de los valores
- Filtrar datos según condiciones

Descubre cómo responder preguntas sencillas sobre tus datos.

---

### 4. Fundamentos de la visualización de datos

**Archivo:** `04_basic_visualization.py`

Crea tus primeras visualizaciones:

- Crear un gráfico de barras sencillo
- Crear un gráfico de líneas
- Generar un gráfico circular
- Guardar tus visualizaciones como imágenes

Aprende a comunicar visualmente tus hallazgos!

---

### 5. Trabajar con datos reales

**Archivo:** `05_real_world_example.py`

Integra todo con un ejemplo completo:

- Cargar datos reales del repositorio
- Inspeccionar los datos faltantes y explicar las opciones adecuadas para limpiarlos
- Realizar análisis
- Crear visualizaciones significativas
- Sacar conclusiones

Este ejemplo te muestra un flujo de trabajo completo de principio a fin.

---

## 🎯 Cómo usar estos ejemplos

1. **Empieza por el principio**: Los ejemplos están numerados por orden de dificultad. Empieza con `01_hello_world_data_science.py` y continúa en orden.

2. **Lee los comentarios**: Cada archivo tiene comentarios detallados que explican qué hace el código y por qué. Léelos con atención!

3. **Experimenta**: Prueba a modificar el código. ¿Qué pasa si cambias un valor? Rompe cosas y arréglalas: así es como se aprende!

4. **Ejecuta el código**: Ejecuta cada ejemplo y observa el resultado. Compáralo con lo que esperabas.

5. **Amplíalo**: Cuando entiendas un ejemplo, intenta ampliarlo con tus propias ideas.

## 💡 Consejos para principiantes

- **No tengas prisa**: Tómate tu tiempo para entender cada ejemplo antes de pasar al siguiente
- **Escribe el código tú mismo**: No te limites a copiar y pegar. Escribirlo te ayuda a aprender y recordarlo
- **Busca los conceptos que no conozcas**: Si ves algo que no entiendes, búscalo en línea o en las lecciones principales
- **Haz preguntas**: Únete al [canal de Discord dedicado](https://aka.ms/foundry/discord) si necesitas ayuda
- **Practica con regularidad**: Intenta programar un poco todos los días en lugar de hacer sesiones largas una vez por semana

## 🔗 Próximos pasos

Después de completar estos ejemplos, estarás listo para:

- Seguir las lecciones del currículo principal
- Probar las tareas de cada carpeta de lecciones
- Explorar los cuadernos de Jupyter para aprender con más profundidad
- Crear tus propios proyectos de ciencia de datos

## 📚 Recursos adicionales

- [Currículo principal](../README.md) - El curso completo de 20 lecciones
- [Para docentes](../for-teachers.md) - Cómo usar este currículo en el aula
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Recursos gratuitos de aprendizaje en línea
- [Documentación de Python](https://docs.python.org/3/) - Referencia oficial de Python

## 🤝 Cómo contribuir

¿Encontraste un error o tienes una idea para un ejemplo nuevo? Agradecemos tus contribuciones! Consulta nuestra [Guía para contribuir](../CONTRIBUTING.md).

---

**¡Que disfrutes aprendiendo! 🎉**

Recuerda: todo experto fue principiante alguna vez. Avanza paso a paso y no tengas miedo de cometer errores: forman parte del proceso de aprendizaje!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->