# Guía de instalación

Esta guía te ayudará a configurar tu entorno para trabajar con el plan de estudios de Ciencia de datos para principiantes.

## Índice

- [Requisitos previos](#prerequisites)
- [Opciones de inicio rápido](#quick-start-options)
- [Instalación local](#local-installation)
- [Verifica la instalación](#verify-your-installation)

## Requisitos previos

Antes de empezar, debes tener:

- Conocimientos básicos de la línea de comandos/terminal
- Una cuenta de GitHub (gratuita)
- Una conexión a Internet estable para la configuración inicial

## Opciones de inicio rápido

### Opción 1: GitHub Codespaces

GitHub Codespaces proporciona una máquina de desarrollo en el navegador. Este repositorio no incluye una configuración personalizada de Dev Container, por lo que abrir un Codespace **no** instala las dependencias del curso.

1. Ve al [repositorio](https://github.com/microsoft/Data-Science-For-Beginners)
2. Haz clic en el menú desplegable **Code** menú desplegable
3. Selecciona la pestaña **Codespaces** pestaña
4. Haz clic en **Create codespace on main**
5. Espera a que se inicialice el entorno y luego sigue los pasos 3-5 a continuación en su terminal.

Comprueba el límite de uso de Codespaces de tu cuenta y detén el Codespace cuando termines. El desarrollo en el navegador es práctico, pero el uso de recursos que supere tu límite puede generar cargos.

### Opción 2: Desarrollo local

Si trabajas en tu propio equipo, sigue las instrucciones detalladas que aparecen a continuación.

## Instalación local

### Paso 1: Instala Git

Git es necesario para clonar el repositorio y hacer un seguimiento de tus cambios.

**Windows:**

- Descarga desde [git-scm.com](https://git-scm.com/download/win)
- Ejecuta el instalador con la configuración predeterminada

**macOS:**

- Instálalo mediante Homebrew: `brew install git`
- O descárgalo desde [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Paso 2: Clona el repositorio

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Paso 3: Instala Python y Jupyter

La base reproducible para la enseñanza es **CPython 3.13.5**. El perfil de dependencias del curso
también es compatible con Python 3.12 y las versiones de mantenimiento actuales de Python 3.13;
CI comprueba estas versiones junto con la versión base exacta en Linux y Windows.

**Nota de seguridad:** 3.13.5 es una versión de parche anterior, no la versión de seguridad más reciente
publicada. No vuelvas a una versión anterior de un entorno existente y mantenido solo para seguir las
lecciones. Para el trabajo cotidiano nuevo, es preferible usar una versión de parche 3.13 compatible y actual; utiliza un
entorno aislado con 3.13.5 cuando necesites reproducir exactamente esa base de enseñanza.
La [página de la versión 3.13.5](https://www.python.org/downloads/release/python-3135/)
proporciona sus instaladores oficiales.

No combines las dependencias del curso con un entorno global antiguo de Python.
Las lecciones de Azure Machine Learning tienen un entorno y una lista de verificación
de permisos independientes en la [lección 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Descarga un instalador compatible de Python 3.13 desde [python.org](https://www.python.org/downloads/), o utiliza la versión base exacta enlazada arriba.
2. Durante la instalación, marca «Add Python to PATH»
3. Verifica la instalación:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Si está fuera del intervalo compatible de 3.12/a 3.13, instala un intérprete compatible
siguiendo las instrucciones de tu distribución o mediante un gestor de versiones aprobado.
No sustituyas el Python propio del sistema operativo. En macOS/y
Linux, utiliza el comando del intérprete verificado (por ejemplo `python3.13`) en lugar de `python`
para crear el entorno virtual a continuación.

### Paso 4: Configura el entorno de Python

Se recomienda utilizar un entorno virtual para mantener las dependencias aisladas.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Símbolo del sistema:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Si tu organización restringe la activación de PowerShell, no cambies su directiva: utiliza `.\venv\Scripts\python.exe` en lugar de `python` en los comandos siguientes.

### Paso 5: Instala los paquetes de Python

Instala el perfil de dependencias incluido en el repositorio en tu entorno virtual:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` enumera las dependencias directas; `requirements.txt` registra las versiones resueltas. Mantén la configuración de paquetes de tu organización fuera de este repositorio. No copies tokens ni direcciones de registros privados en los archivos del proyecto. Las lecciones de R requieren una instalación de R independiente y los paquetes indicados en su [guía de configuración](3-Data-Visualization/R/README.md); instalar paquetes de Python no instala R.

### Paso 6: Instala Node.js y npm (Para Quiz App)

Utiliza **Node.js 22.24 o una versión LTS posterior compatible que cumpla el `engines` requisito**, de cada aplicación, junto con npm. Node es necesario para el cuestionario, el proyecto web de visualización y la exportación a PDF, pero no para los scripts introductorios de Python.

**Windows/macOS:**

- Descarga desde [nodejs.org](https://nodejs.org/) (Se recomienda la versión LTS)
- Ejecuta el instalador

**Linux:**
Sigue las [instrucciones oficiales de instalación de Node.js](https://nodejs.org/en/download)
para tu distribución o utiliza un gestor de versiones aprobado. Comprueba que la versión seleccionada
cumple el `engines` requisito del proyecto; la versión predeterminada de una distribución
puede ser anterior. No canalices una descarga que no hayas revisado hacia un intérprete de comandos con privilegios.

```bash
# Verify installation
node --version
npm --version
```

### Paso 7: Instala las dependencias de Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Paso 8: Instala Docsify (Opcional)

Para servir la documentación localmente:

```bash
npm install -g docsify-cli
```

El alojamiento local no es lo mismo que el funcionamiento sin conexión: los recursos CDN de Docsify, los vídeos, los enlaces externos y los servicios en la nube siguen necesitando acceso a la red.

## Verifica la instalación

### Prueba Python y Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

El navegador debería abrirse con la interfaz de Jupyter. Abre el archivo de una lección y selecciona el `.ipynb` kernel de Python del entorno virtual. Reinicia el kernel antes de **Ejecutar todo**. Sigue las instrucciones de la lección sobre el directorio de trabajo: muchos cuadernos cargan los datos en relación con su propio directorio.

Desde la raíz del repositorio, verifica los ejemplos introductorios:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consulta [VALIDATION.md](VALIDATION.md) para conocer los límites de validación de los cuadernos en inglés, R, web y nube. Una comprobación local correcta no valida las operaciones de Azure de pago.

### Prueba la aplicación de cuestionarios

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Abre la dirección que muestra Vite, normalmente `http://localhost:5173`. Si ese puerto está ocupado, Vite puede seleccionar otro.

### Prueba el servidor de documentación

```bash
# From the root directory of the repository
docsify serve
```

La documentación debería estar disponible en `http://localhost:3000`.

## Uso de VS Code

Instala las extensiones de Python y Jupyter de VS Code, abre el repositorio y selecciona el intérprete dentro de `venv`. Puedes usar los mismos comandos que en la instalación local anterior.

No hay ninguna configuración de `.devcontainer` incluida en el repositorio. Si decides crear una, instala el mismo perfil de dependencias y verifícala antes de compartirla con una clase; «Reopen in Container» por sí solo no configura el curso por completo.

## Pasos siguientes

- Explora el archivo [README.md](README.md) para obtener una descripción general del plan de estudios
- Lee [USAGE.md](USAGE.md) para conocer flujos de trabajo y ejemplos habituales
- Consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md) si tienes problemas
- Revisa [CONTRIBUTING.md](CONTRIBUTING.md) si quieres contribuir

## Obtener ayuda

Si tienes problemas:

1. Consulta la [guía TROUBLESHOOTING.md](TROUBLESHOOTING.md) guía
2. Busca en los [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Únete a nuestra [comunidad de Discord](https://aka.ms/ds4beginners/discord)
4. Crea una incidencia nueva con información detallada sobre tu problema

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->