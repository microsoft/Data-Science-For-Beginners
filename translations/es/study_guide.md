# Guía de estudio: gana confianza con los datos

Te damos la bienvenida! No necesitas comprender todo el campo de la ciencia de datos antes de
empezar. Comienza con una pregunta que te interese, trabaja con un ejemplo pequeño
y usa lo que aprendas para plantear una pregunta mejor.

Esta guía te ayuda a recorrer el [plan de estudios de 20 lecciones](README.md#lessons).
Es un complemento de las lecciones, no un sustituto de sus explicaciones,
conjuntos de datos, cuestionarios ni tareas. Toma tus propias notas a medida que avanzas.

## Introducción

La ciencia de datos usa observaciones para investigar preguntas. Por ejemplo, una lista
de temperaturas diarias puede ayudarte a describir una semana, pero no puede explicar todos los
motivos por los que cambió el tiempo. Aprender a distinguir lo que muestran los datos de lo que
no permiten establecer es tan importante como aprender a escribir código.

Pasarás de las preguntas y el uso responsable de los datos a la preparación, los gráficos
y la comunicación. Las lecciones posteriores presentan servicios en la nube y aprendizaje
automático, donde un programa aprende patrones a partir de ejemplos. Empieza por las
actividades locales; no necesitas una cuenta de Azure para comenzar.

## Objetivos de aprendizaje

El objetivo es explicar tus decisiones, no solo reproducir un resultado. Un resultado útil
incluye la pregunta, los datos utilizados, los pasos que seguiste y las limitaciones
de tu conclusión.

Usa los siguientes objetivos para comprobar tu progreso. Si alguno aún te resulta desconocido,
vuelve a la lección correspondiente e intenta con un ejemplo más pequeño antes de continuar.

- **Plantear una pregunta útil**: Identifica qué quieres aprender y si las
  observaciones disponibles pueden ayudar a responderlo.
- **Trabajar responsablemente con los datos**: Comprueba los permisos, la privacidad y los posibles sesgos,
  es decir, una distorsión sistemática en los datos o en la forma de interpretarlos.
- **Preparar y explorar observaciones**: Busca valores ausentes, compara grupos y
  elige cálculos adecuados para la pregunta.
- **Explicar un resultado con claridad**: Elige un gráfico adecuado, describe sus unidades
  y evita afirmar que una relación demuestra causa y efecto.
- **Hacer que tu trabajo sea reproducible**: Registra suficiente información para que otra persona
  pueda repetir tus pasos con los mismos datos y el mismo software.

## Conceptos básicos esenciales

Empieza por la [guía de instalación](INSTALLATION.md), y luego ejecuta uno de los
[ejemplos introductorios](examples/README.md). Estos pequeños programas te permiten
comprobar tu configuración antes de abrir un cuaderno más extenso.

Un cuaderno combina explicaciones con celdas de código ejecutable. Su *kernel* es
el proceso que ejecuta el código y recuerda los valores entre celdas. Reiniciar
el kernel y ejecutar las celdas en orden ayuda a revelar pasos que dependen accidentalmente
de un experimento anterior.

- **Fundamentos de Python**: Practica cómo guardar valores, usar una lista de elementos y llamar a
  una función, es decir, una operación con nombre que puede aceptar entradas y devolver un
  resultado. La lección 07 se basa en estas ideas, en lugar de enseñar Python en su totalidad.
- **Un entorno independiente**: Usa el entorno de Python documentado para el curso,
  una colección de paquetes aislada de tus otros proyectos. Sigue las
  versiones compatibles y las notas de seguridad de la guía de instalación en lugar de
  instalar las versiones que estén disponibles en ese momento.
- **Un espacio para tu trabajo**: Mantén tus notas y copias de los ejercicios separadas de las
  soluciones de referencia. No incluyas credenciales, registros privados ni resultados generados
  cuando compartas una bifurcación del repositorio.

## Planifica tu recorrido

El curso propone diez semanas, con dos lecciones por semana. Tómalo como una
ayuda para planificar, no como un plazo: la estadística o una nueva herramienta de programación pueden
merecer una sesión de estudio adicional.

La tabla ofrece un pequeño resultado al que aspirar en cada etapa. Completa también
las actividades de cada lección; estos breves puntos de control no sustituyen sus
instrucciones sobre tareas o calificación.

| Semana | Lecciones | Un punto de control útil |
| --- | --- | --- |
| 1 | [01: Definición de la ciencia de datos](1-Introduction/01-defining-data-science/README.md) y [02: Ética](1-Introduction/02-ethics/README.md) | Escribe una pregunta e identifica quién podría verse afectado por el uso de los datos. |
| 2 | [03: Definición de los datos](1-Introduction/03-defining-data/README.md) y [04: Estadística y probabilidad](1-Introduction/04-stats-and-probability/README.md) | Describe los tipos de valores de un conjunto de datos y explica un resumen sin afirmar que existe una relación causal. |
| 3 | [05: Datos relacionales](2-Working-With-Data/05-relational-databases/README.md) y [06: Datos no relacionales](2-Working-With-Data/06-non-relational/README.md) | Explica cuándo las tablas relacionadas o los registros estructurados como documentos se ajustan a una pregunta. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) y [08: Preparación](2-Working-With-Data/08-data-preparation/README.md) | Carga una tabla, inspecciona los valores ausentes y explica una decisión de limpieza. |
| 5 | [09: Cantidades](3-Data-Visualization/09-visualization-quantities/README.md) y [10: Distribuciones](3-Data-Visualization/10-visualization-distributions/README.md) | Compara grupos y muestra cómo se distribuyen las mediciones. |
| 6 | [11: Proporciones](3-Data-Visualization/11-visualization-proportions/README.md) y [12: Relaciones](3-Data-Visualization/12-visualization-relationships/README.md) | Etiqueta una comparación de parte y totalidad y explica por qué la correlación no demuestra causalidad. |
| 7 | [13: Visualizaciones significativas](3-Data-Visualization/13-meaningful-visualizations/README.md) y [14: Ciclo de vida de la ciencia de datos](4-Data-Science-Lifecycle/14-Introduction/README.md) | Elige un gráfico para una audiencia y registra de dónde proceden los datos. |
| 8 | [15: Análisis](4-Data-Science-Lifecycle/15-analyzing/README.md) y [16: Comunicación](4-Data-Science-Lifecycle/16-communication/README.md) | Presenta un hallazgo con las pruebas que lo respaldan y sus limitaciones. |
| 9 | [17: Conceptos de la nube](5-Data-Science-In-Cloud/17-Introduction/README.md) y [18: Aprendizaje automático con poco código](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explica cuándo son útiles los recursos en la nube e identifica sus permisos, costos y necesidades de limpieza. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) y [20: Ejemplos del mundo real](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Distingue el entrenamiento (de aprender patrones) de la inferencia, (que usa un modelo entrenado para hacer predicciones), y evalúa una afirmación del mundo real. |

Como lenguaje alternativo para crear gráficos, la
[ruta de visualización con R](3-Data-Visualization/R/README.md) abarca las lecciones 09-12.
Sigue sus propias instrucciones de configuración; tener un entorno de Python operativo no instala R.

## Crea una rutina para las lecciones

Ya tienes un recorrido por el curso. Una rutina repetible facilita
determinar si una dificultad se debe a una idea nueva, a los datos o a tu configuración.

Prueba la misma secuencia en cada lección. Los cuestionarios son oportunidades para notar
qué debes repasar, no un motivo para apresurarte ni comparar tu ritmo con
el de otra persona.

1. **Prueba el cuestionario previo a la lección** y anota los términos que no conozcas.
2. **Lee la lección en secciones pequeñas**, y explica cada idea nueva con tus propias
   palabras antes de copiar el código.
3. **Ejecuta el ejemplo en su entorno y directorio de trabajo documentados**.
   El directorio de trabajo es la carpeta que se usa para resolver las rutas de archivo relativas.
4. **Cambia una entrada y predice el resultado**. Compara tu predicción con
   lo que ocurre realmente y luego intenta hacer la tarea antes de abrir su solución.
5. **Haz el cuestionario posterior a la lección y escribe una breve reflexión sobre**: lo que funcionó,
   lo que te sorprendió y lo que quieres repasar.

A veces, dejar intencionadamente una celda de ejercicio sin terminar es parte de la actividad. Sigue las
instrucciones de la lección y la [guía de validación](VALIDATION.md) para distinguir una indicación
TODO para el estudiante de un ejemplo de referencia que debería ejecutarse sin cambios.

## Practica un cálculo pequeño

Antes de trabajar con un conjunto de datos más grande, prueba un cálculo que puedas verificar a mano.
Las tres masas de aves que aparecen abajo son **valores ficticios de práctica, expresados en gramos,**, no son
observaciones del conjunto de datos de aves del curso ni una muestra de una población real.

Ejecuta cada ejemplo en su propia celda de Python. Cada bloque incluye las entradas que
necesita, así que también puedes ejecutarlo por separado. Primero contaremos las observaciones,
luego calcularemos su media y, por último, haremos que el cálculo pueda reutilizarse.

### Paso 1: contar las observaciones

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Los corchetes crean una *lista,*, una colección ordenada de valores.
`len` cuenta sus elementos y `print` muestra el resultado: `3`. Piensa en esto como
comprobar cuántas mediciones hay en una hoja de registro antes de resumirlas.

### Paso 2: calcular la media

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

La *media* es la suma de las mediciones dividida por su cantidad.
Aquí, `20 + 35 + 45` es `100`, y `100 / 3` es aproximadamente `33.3` gramos.
También puedes imaginar que se reparte la masa total por igual entre tres observaciones.

El programa imprime `Mean mass: 33.3 g`. El `f` que aparece antes de las comillas
permite que un valor entre llaves aparezca en el texto; `:.1f` muestra un decimal.
El redondeo que se muestra no cambia el cálculo almacenado.

### Paso 3: reutilizar el cálculo

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` define una función, y `masses` nombra la lista que se le pasa cuando se
llama. `return` devuelve la media calculada a quien llamó a la función. El resultado sigue siendo
un `Mean mass: 33.3 g`, pero ahora puedes reutilizar la misma operación con otra
lista de mediciones numéricas en gramos.

`if not masses` comprueba si la lista está vacía. En ese caso,
`raise ValueError(...)` se detiene con un mensaje claro en lugar de dividir por cero.
Una lista vacía no significa que la media sea cero; significa que no se puede calcular una media
a partir de las observaciones proporcionadas.

## Unir todos los elementos

El pequeño ejemplo sigue el mismo patrón que un análisis más amplio: plantear una
pregunta, examinar las observaciones, realizar un cálculo adecuado y explicar
qué significa el resultado. Un gráfico o un modelo entrenado añade herramientas a este proceso;
no elimina la necesidad de usar el criterio propio.

Usa este ciclo para conectar las secciones del curso. Los permisos, la privacidad y los posibles
sesgos son importantes durante todo el proceso, y un resultado inesperado puede hacer que vuelvas a tu
pregunta original.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

El diagrama usa Mermaid, un formato de diagramas basado en texto que admite GitHub.
Si el lector muestra el código fuente en lugar del dibujo, lee los pasos así:
pregunta, datos, preparación, análisis, comunicación y, luego, otra pregunta.

## Práctica guiada

Has contado observaciones y calculado una media. Ahora cambia las entradas
para ver qué partes del resultado dependen de los datos y cuáles dependen de su
orden.

Haz una predicción antes de cada cambio y vuelve a ejecutar el tercer ejemplo.
Conserva los valores originales en tus notas para poder comparar los resultados en lugar de
intentar recordarlos.

1. Añade `100` a la lista de práctica. Predice si la media aumentará o disminuirá.
2. Restaura los valores originales y reordénalos como `[45, 20, 35]`. Predice
   si cambiar el orden modifica la media.
3. Prueba `mean_mass([])` después de definir la función. Lee el mensaje de error
   y explica por qué devolver cero sería engañoso.
4. Escribe dos oraciones: una que describa la media calculada y otra
   que explique por qué estas observaciones ficticias no pueden describir a todas las aves.

Como siguiente paso con datos reales del curso, prueba los
[ejemplos de carga y análisis](examples/README.md). Comprueba su fuente de datos,
las descripciones de las columnas y las unidades antes de interpretar un valor.

## Recorrido de las soluciones

Después de intentar la práctica, compara tu razonamiento con estas explicaciones.
Un resultado inesperado es una prueba útil: comprueba los valores de entrada y la
operación antes de suponer que necesitas un método más complicado.

La misma función sirve para los dos primeros cambios porque acepta una lista como
entrada. El tercer cambio pone a prueba intencionadamente su comprobación de entrada vacía; ese
error es esperado, no indica que la instalación esté dañada.

- **Añadir una observación mayor**: El total pasa a ser `200` y la cantidad
  pasa a ser `4`, por lo que la media es `50.0 g`. Un valor mayor puede desplazar bastante la media,
  lo cual es uno de los motivos para inspeccionar también la distribución.
- **Cambiar el orden**: El total y la cantidad siguen siendo `100` y `3`, así que la
  media mostrada sigue siendo `33.3 g`.
- **Eliminar todas las observaciones**: La función genera `ValueError` con
  `Provide at least one mass in grams.` Recopila o proporciona observaciones válidas
  antes de calcular una media.
- **Explicar la limitación**: Podrías escribir: «La media de estos tres
  valores de práctica es de unos 33,3 g. Se inventaron para este ejercicio, así que no
  permiten establecer la masa media de ninguna población de aves».

## Comprobación de conocimientos

Haz una pausa e intenta explicar estas ideas sin mirar el código. Poder ofrecer
una explicación en lenguaje sencillo es una buena manera de comprobar que el cálculo tiene
sentido para ti.

Si algo no queda claro, vuelve al pequeño ejemplo en lugar de añadir más
herramientas. Puedes comparar tu razonamiento con las respuestas sugeridas a continuación.

1. ¿Por qué una lista vacía no debería producir una media igual a cero?
2. Si dos mediciones tienden a aumentar juntas, ¿eso demuestra que una causa que la
   otra cambie?

<details>
<summary>Compara tu razonamiento</summary>

Una lista vacía no contiene observaciones. Cero es un resultado medido posible,
no sustituye las pruebas que faltan.

No. Una relación puede reflejar otras influencias, la forma en que se
seleccionaron las observaciones o el azar. Establecer causalidad requiere pruebas adicionales y
un diseño de estudio adecuado.

</details>

## Celebra tus avances y elige el siguiente paso

Tienes una ruta de estudio, una rutina de lecciones repetible y un pequeño cálculo
que puedes explicar y adaptar. Mantén esos hábitos cuando los conjuntos de datos sean más grandes:
inspecciona los datos de entrada, comprueba la operación y explica las limitaciones del resultado.

Continúa con la siguiente lección del plan de estudios antes de añadir otra plataforma.
Las actividades en la nube requieren sus propios permisos y tareas de limpieza, y una comprobación
local o automatizada satisfactoria no demuestra que todos los servicios alojados estén
disponibles para tu cuenta.

- **Profundiza en el aprendizaje automático clásico**: Continúa con
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  si quieres practicar más cómo elegir y evaluar modelos.
- **Explora conceptos más amplios de IA**: Usa
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) para estudiar
  enfoques que van más allá de este curso de ciencia de datos.
- **Explora la IA generativa por separado**: Usa
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  para estudiar sistemas que generan contenido. Esta extensión opcional no sustituye
  la ruta clásica de Azure Machine Learning del curso.

Si algún paso no funciona, consulta [solución de problemas](TROUBLESHOOTING.md) y
[soporte](SUPPORT.md), o pregunta en el
[canal dedicado de Discord](https://aka.ms/foundry/discord).
Al pedir ayuda, incluye la lección, el comando,
las versiones del software y el mensaje de error, pero elimina las credenciales y los datos personales.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->