# Beneficios de Soda

## Instrucciones

La [hoja de cálculo de Coca Cola Co.](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) no contiene algunos cálculos. Primero, abre una copia independiente en Excel o LibreOffice Calc. Ambos admiten la resta básica y `AVERAGE` aunque el formato puede variar. Mantén las macros desactivadas; este ejercicio no las necesita.

Tu tarea es:

1. Calcular los beneficios brutos de los años fiscales 2015, 2016, 2017 y 2018
    - Beneficio bruto = ingresos operativos netos - costo de los bienes vendidos
1. Calcular el promedio de todos los beneficios brutos. Intenta hacerlo con una función.
    - Promedio = suma de los beneficios brutos dividida entre el número de años fiscales (10)
    - Documentación sobre la función [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Crédito de la fuente de datos: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Rúbrica

Sobresaliente | Adecuado | Necesita mejorar
--- | --- | -- |
Las cuatro ganancias que faltaban se calculan con fórmulas, el promedio de diez años hace referencia a diez ganancias numéricas y uno de los resultados se verifica de forma independiente | Ganancias y promedio correctos, pero faltan fórmulas o una verificación independiente | Faltan años, la resta es incorrecta o el promedio abarca un rango equivocado |

## Método de referencia

Para cada columna de año fiscal, introduce `=<revenue cell>-<cost cell>` en la fila de beneficio bruto correspondiente y, después, arrastra la fórmula por los cuatro años que faltan. Usa `=AVERAGE(<ten gross-profit cells>)` para el resumen y comprueba que el rango contenga diez números, no etiquetas ni celdas vacías. Selecciona una celda con datos para verificar que las referencias correspondan a **el mismo año**. `SUM` de esas diez ganancias, dividida entre 10, debe coincidir con `AVERAGE`.

En el libro incluido, introduce `=I4-I5` en `I6` y arrastra hasta `L6`. Las ganancias previstas (millones de USD) son **26,812**, **25,398**, **22,155**, y **20,086**. En `C8`, `=AVERAGE(C6:L6)` da como resultado **25.061,2 millones de USD**. Compruébalo `=SUM(C6:L6)/10` de forma independiente. Estos valores corresponden a los años fiscales 2009–2018, no a las finanzas actuales de la empresa.

Guarda un libro completado aparte y entrega las cuatro ganancias, el promedio de diez años, las referencias de las fórmulas y una captura de pantalla o una exportación de texto accesible. Que el contenedor ZIP se abra correctamente no valida las fórmulas recalculadas.

Para realizar comprobaciones reproducibles de mantenimiento, ejecuta `python 2-Working-With-Data/tests/validate_spreadsheets.py` desde la raíz del repositorio con LibreOffice Calc y Poppler (`pdftotext` y `pdftoppm`) instalados. El proceso completa y recalcula copias desechables, cambia un dato de ingresos para comprobar que se actualicen los resultados dependientes y verifica por separado el ejemplo de gráfico de la lección 16. Los informes y los archivos generados se guardan en `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->