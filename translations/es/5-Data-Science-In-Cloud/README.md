# Ciencia de datos en la nube

![imagen-de-la-nube](../../../translated_images/es/cloud-picture.f5526de3c6c6387b.webp)

> Foto de [Jelleke Vanooteghem](https://unsplash.com/@ilumire) de [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Cuando los datos o las cargas de trabajo de entrenamiento superan la capacidad de una computadora portátil, los recursos de la nube pueden ayudar.
Estas tres lecciones presentan la nube y, después, exploran la clasificación tabular clásica
con Azure Machine Learning Studio y el SDK de Python compatible
v2 (`azure-ai-ml`). El conjunto de datos histórico sobre insuficiencia cardíaca registra **la muerte durante el
seguimiento de pacientes con insuficiencia cardíaca**, no los infartos ni la aparición de la
insuficiencia cardíaca. Es un ejemplo educativo, no una herramienta para tomar decisiones clínicas.

Ambas rutas comparten un contrato de datos/esquema y despliegue HTTPS administrado opcional.
La preparación local y las comprobaciones de objetos del SDK no requieren una cuenta de Azure. El entrenamiento
y el despliegue requieren aprobación explícita del espacio de trabajo, los permisos, la cuota y el presupuesto;
aún **no** se han validado mediante las comprobaciones sin conexión.

![esquema-del-proyecto](../../../translated_images/es/project-schema.420e56d495624541.webp)

## Temas

1. [¿Por qué usar la nube para la ciencia de datos?](17-Introduction/README.md)
2. [Ciencia de datos en la nube: la forma «sin código/y con poco código» ](18-Low-Code/README.md)
3. [Ciencia de datos en la nube: la forma «SDK de Azure ML» ](19-Azure/README.md)

## Aprendizaje adicional opcional

El curso de [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
de Microsoft explora cómo crear aplicaciones de IA generativa. Es una ruta de aprendizaje
independiente y opcional, no un requisito previo ni un reemplazo del aprendizaje automático tabular clásico de este módulo
con Azure Machine Learning Studio y el SDK v2.

## Créditos

Estas lecciones fueron escritas con ☁️ y 💕 por [Maud Levy](https://twitter.com/maudstweets) y [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Los ejemplos en la nube utilizan el conjunto de datos [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
La lección 19 identifica el archivo de origen exacto y la suma de comprobación que usan ambas lecciones en la nube. El conjunto de datos también tiene un
espejo en [Kaggle compartido por Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
no se deben sustituir silenciosamente los bytes de un espejo por los de la fuente verificada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->