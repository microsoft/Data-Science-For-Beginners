# Explora un conjunto de datos de Planetary Computer

## Instrucciones

Usa el [Catálogo](https://planetarycomputer.microsoft.com/catalog) público y el
[Explorer](https://planetarycomputer.microsoft.com/explore) para investigar un ejemplo pequeño y reproducible de sostenibilidad. No se requiere una suscripción, una cuenta
de Azure, una aplicación ni un Hub administrado para esta actividad básica.
No se requiere una suscripción, una cuenta de Azure, una aplicación ni un Hub administrado para esta actividad básica.

1. Lee la [guía de Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   y la descripción, la licencia, los proveedores, las unidades y la resolución de una colección.
2. Selecciona [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   u otra colección documentada. Para un ejemplo acotado, usa el área de Seattle
   con (longitud de -122.4 a -122.2; latitud de 47.5 a 47.7) y julio de 2023.
3. Representa una sola escena antes de ampliar la consulta. Registra el elemento de la colección/ID,
   cuadro delimitador, fechas y bandas seleccionadas/escala de color y fecha de acceso. No
   descargues una colección entera.
4. Incluye una captura de pantalla y una descripción textual de la misma evidencia visible.
   Distingue tus observaciones de las hipótesis que requieren más datos.

### Alternativa con metadatos públicos

El siguiente ejemplo de Python de biblioteca estándar lee como máximo una página con un
elemento. Requiere internet, pero no iniciar sesión ni usar cómputo de pago. No descarga
rásteres satelitales ni demuestra que Explorer los haya renderizado.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Esta consulta devolvió `LC08_L2SP_046027_20230731_02_T1` durante la revisión del 11 de diciembre de 2026
El orden o el contenido del catálogo pueden cambiar; registra el elemento que realmente
obtengas, en lugar de forzar ese ID. La huella de una escena puede extenderse más allá del
cuadro delimitador solicitado. Los metadatos describen una observación, no una
conclusión medioambiental.

Abre el enlace HTTPS de vista previa devuelto para ver esa escena sin descargar
sus bandas ráster de resolución completa. Durante la revisión se recuperó e inspeccionó visualmente el PNG de 1,24 MB del ejemplo: muestra agua, zonas urbanizadas, vegetación,
montañas y nubes brillantes dispersas
nieve. Esas observaciones no demuestran/un cambio en el uso del suelo ni una tendencia climática. Registra las bandas roja
verde/azul seleccionadas y los/ajustes de color en el enlace devuelto; la validación interactiva de Explorer sigue siendo una
comprobación aparte.
Alternativa sin conexión

### Si el servicio, el navegador o la red no están disponibles, usa esta ilustración histórica de Explorer

incluida en el paquete. Etiquétala como
ilustración histórica, no como una consulta nueva **.**.
Describe solo lo visible; indica como desconocidos los detalles de la colección,/la fecha y/las bandas, y explica qué necesitarías verificar. Puedes responder las mismas cinco
preguntas, pero no debes afirmar que se trata de una nueva medición medioambiental ni de una validación de la interfaz de usuario actual.
No debes afirmar que se trata de una nueva medición medioambiental ni de una validación de la interfaz de usuario actual.
Interfaz histórica de Planetary Computer Explorer utilizada para la crítica sin conexión

![Tu tarea](../../../../translated_images/es/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Responde las cinco preguntas:

¿Qué características, unidades y cobertura espacial

1. y temporal tiene el conjunto de datos?/¿Qué observaciones respalda la visualización y qué sigue siendo una hipótesis?
2. ¿Cómo podrían esas observaciones orientar una cuestión de sostenibilidad?
3. ¿Qué limitaciones se derivan de la resolución, las nubes, el muestreo, el intervalo de fechas o el renderizado?
4. ¿Qué visualización alternativa sería útil y qué datos adicionales necesitaría?
5. Ampliación opcional

## Usa el cuaderno de ejemplo documentado de la colección en

tu equipo local **para** explorar un subconjunto pequeño y crear la visualización alternativa. Lee primero sus requisitos de
dependencias, tamaño de descarga y licencia. Las URL de los recursos firmadas
pueden caducar; usa el flujo de trabajo documentado de firma de Planetary Computer en lugar de
publicar tokens. El procesamiento en la nube no es obligatorio ni está autorizado en
esta tarea.
Rúbrica

## Sobresaliente

| Adecuado | Necesita mejorar | Responde las cinco preguntas; registra las opciones reproducibles de consulta |
| --- | --- | --- |
| y de representación, o etiqueta claramente la alternativa sin conexión; cita la licencia/y el proveedor; distingue las observaciones, la incertidumbre y las hipótesis de sostenibilidad; incluye una alternativa textual./Responde las cinco preguntas con una fuente y algunas limitaciones, pero la reproducibilidad o la interpretación requiere más detalle. | Omite preguntas o atribución, presenta la imagen histórica como evidencia nueva o extrae conclusiones que la visualización no respalda. | Omite preguntas o atribución, presenta la imagen histórica como evidencia nueva o extrae conclusiones que la visualización no respalda. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->