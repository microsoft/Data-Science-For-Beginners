# Guía de solución de problemas

Esta guía ofrece soluciones a los problemas habituales que puedes encontrar al trabajar con el plan de estudios Data Science for Beginners.

## Índice

- [Problemas con Python y Jupyter](#python-and-jupyter-issues)
- [Problemas con paquetes y dependencias](#package-and-dependency-issues)
- [Problemas con los cuadernos de Jupyter](#jupyter-notebook-issues)
- [Problemas con la aplicación de cuestionarios](#quiz-application-issues)
- [Problemas con Git y GitHub](#git-and-github-issues)
- [Problemas con la documentación de Docsify](#docsify-documentation-issues)
- [Problemas con los datos y los archivos](#data-and-file-issues)
- [Problemas de rendimiento](#performance-issues)
- [Cómo obtener ayuda adicional](#getting-additional-help)

## Problemas con Python y Jupyter

### No se encuentra Python o se usa una versión incorrecta

**Problema:** `python: command not found` o una versión incorrecta de Python

**Solución:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Solución para Windows:**

1. Vuelve a instalar Python desde [python.org](https://www.python.org/)
2. Durante la instalación, marca «Add Python to PATH»
3. Reinicia el terminal/el símbolo del sistema

### Problemas al activar el entorno virtual

**Problema:** El entorno virtual no se activa

**Solución:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Verifica que esté activado:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemas con el kernel de Jupyter

**Problema:** «No se encontró el kernel» o «El kernel se cierra continuamente»

**Solución:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problema:** Versión incorrecta de Python en Jupyter

**Solución:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemas con paquetes y dependencias

### Errores de importación

**Problema:** `ModuleNotFoundError: No module named 'pandas'` (u otros paquetes)

**Solución:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Fallos de instalación con pip

**Problema:** `pip install` falla con errores de permisos

**Solución:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problema:** `pip install` falla con errores de certificado SSL

**Solución:**

Comprueba el reloj del sistema, la configuración del proxy y la cadena de certificados. En una red administrada, pide al administrador la configuración de paquetes aprobada y el certificado de CA. Mantén habilitada la verificación de certificados; no uses `--trusted-host` para omitir una comprobación de confianza que falla. No copies direcciones de fuentes privadas ni credenciales en los archivos del curso.

### Conflictos entre versiones de paquetes

**Problema:** Versiones de paquetes incompatibles

**Solución:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemas con los cuadernos de Jupyter

### Jupyter no se inicia

**Problema:** `jupyter lab` no se encuentra el comando

**Solución:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### El cuaderno no se carga o no se guarda

**Problema:** «No se pudo cargar el cuaderno» o errores al guardar

**Solución:**

1. Comprueba los permisos del archivo

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Comprueba si el archivo está dañado

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Cierra y vuelve a abrir JupyterLab después de guardar una copia de tu trabajo. Si el archivo no contiene JSON válido, borrar la caché del navegador no lo reparará; compáralo con la versión original del repositorio sin sobrescribir el trabajo que no hayas guardado.

### La celda no se ejecuta

**Problema:** La celda se queda atascada en «In [*]» o tarda muchísimo

**Solución:**

1. **Interrumpe el kernel**: Haz clic en el botón «Interrupt» o pulsa `I, I`
2. **Reinicia el kernel**: Menú Kernel → Restart
3. **Comprueba si hay bucles infinitos** en tu código
4. **Borra la salida**: Celda → Todas las salidas → Borrar

### Los gráficos no se muestran

**Problema:** `matplotlib` los gráficos no aparecen en el cuaderno

**Solución:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Gráficos interactivos opcionales:** instala el elemento compatible `ipympl` en tu entorno antes de usar la siguiente magia, que solo funciona en cuadernos. Las comprobaciones estándar del curso usan gráficos estáticos y no lo requieren.

```python
%matplotlib widget
```

## Problemas con la aplicación de cuestionarios

### npm ci falla

**Problema:** Errores durante `npm ci`

**Solución:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Conserva el archivo de bloqueo incluido en el repositorio. No lo elimines ni uses `--legacy-peer-deps` para ocultar un conflicto de dependencias. Si el error está relacionado con la autenticación o la red, usa la configuración de paquetes aprobada por tu organización. Incluye el error exacto y las versiones del entorno de ejecución en la solicitud de asistencia, pero elimina los tokens y los detalles de hosts privados.

### La aplicación de cuestionarios no se inicia

**Problema:** `npm run serve` falla

**Solución:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### El puerto ya está en uso

**Problema:** El puerto predeterminado de la aplicación de cuestionarios, 5173, ya está en uso.

**Solución:** Usa la dirección que muestra Vite, que puede elegir otro puerto, o selecciona explícitamente un puerto que no esté en uso. No finalices un proceso de otra aplicación solo para liberar un puerto.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### El cuestionario no carga o muestra una página en blanco

**Problema:** La aplicación de cuestionarios carga, pero muestra una página en blanco

**Solución:**

1. Comprueba si hay errores en la consola del navegador (F12)
2. Borra la caché y las cookies del navegador
3. Prueba con otro navegador
4. Asegúrate de que JavaScript esté habilitado
5. Comprueba si hay bloqueadores de anuncios que estén interfiriendo

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemas con Git y GitHub

### No se reconoce Git

**Problema:** `git: command not found`

**Solución:**

**Windows:**

- Instala Git desde [git-scm.com](https://git-scm.com/)
- Reinicia el terminal después de la instalación

**macOS:**

> **Nota:** Si no tienes Homebrew instalado, sigue las instrucciones en [https://brew.sh/](https://brew.sh/) para instalarlo primero.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Falla la clonación

**Problema:** `git clone` falla con errores de autenticación

**Solución:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Permiso denegado (publickey)

**Problema:** Falla la autenticación con clave SSH

**Solución:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Problemas con la documentación de Docsify

### No se encuentra el comando Docsify

**Problema:** `docsify: command not found`

**Solución:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### La documentación no se carga

**Problema:** Docsify se ejecuta, pero el contenido no se carga

**Solución:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Las imágenes no se muestran

**Problema:** Las imágenes muestran el icono de enlace roto

**Solución:**

1. Comprueba que las rutas de las imágenes sean relativas
2. Asegúrate de que los archivos de imagen existan en el repositorio
3. Borra la caché del navegador
4. Comprueba que las extensiones de archivo coincidan (distinguen mayúsculas de minúsculas en algunos sistemas)

## Problemas con los datos y los archivos

### Errores de archivo no encontrado

**Problema:** `FileNotFoundError` al cargar datos

**Solución:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### Errores al leer archivos CSV

**Problema:** Errores al leer archivos CSV

**Solución:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Errores de memoria con conjuntos de datos grandes

**Problema:** `MemoryError` al cargar archivos grandes

**Solución:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Problemas de rendimiento

### El cuaderno funciona lentamente

**Problema:** Los cuadernos se ejecutan muy lentamente

**Solución:**

1. **Reinicia el kernel y borra la salida**
   - Kernel → Restart & Clear Output

2. **Cierra los cuadernos que no uses**

3. **Optimiza el código:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Usa muestras de los conjuntos de datos grandes:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### El navegador se bloquea

**Problema:** El navegador se bloquea o deja de responder

**Solución:**

1. Cierra las pestañas que no uses
2. Borra la caché del navegador
3. Aumenta la memoria del navegador (Chrome: `chrome://settings/system`)
4. Usa JupyterLab en su lugar:

```bash
pip install jupyterlab
jupyter lab
```

## Cómo obtener ayuda adicional

### Antes de pedir ayuda

1. Consulta esta guía de solución de problemas
2. Busca en [Problemas de GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Consulta [INSTALLATION.md](INSTALLATION.md) y [USAGE.md](USAGE.md)
4. Prueba a buscar en Internet el mensaje de error

### Cómo pedir ayuda

Al crear una incidencia o pedir ayuda, incluye lo siguiente:

1. **Sistema operativo**: Windows, macOS o Linux (y la distribución)
2. **Versión de Python**: Ejecuta `python --version`
3. **Mensaje de error**: Copia el mensaje de error completo
4. **Pasos para reproducirlo**: Qué hiciste antes de que se produjera el error
5. **Qué has intentado**: Las soluciones que ya has probado

**Ejemplo:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Recursos de la comunidad

- **Problemas de GitHub**: [Informar de un error reproducible en una lección o un ejemplo](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Haz preguntas sobre el curso o la configuración en el canal correspondiente](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Foros de preguntas y respuestas](https://docs.microsoft.com/answers/)

### Documentación relacionada

- [INSTALLATION.md](INSTALLATION.md) - Instrucciones de configuración
- [USAGE.md](USAGE.md) - Cómo usar el plan de estudios
- [CONTRIBUTING.md](CONTRIBUTING.md) - Cómo contribuir
- [README.md](README.md) - Descripción general del proyecto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->