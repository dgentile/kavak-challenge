# 1. Clonar Repositorio

```
git clone git@github.com:dgentile/kavak-challenge.git
cd kavak-challenge.git
```

# 2. Instalar uv Python package and project manager

Para instalarlo seguir las siguientes [instructiones](https://docs.astral.sh/uv/getting-started/installation/). 

# 3. Instalar dependencias del proyecto

Primero es necesario crear el entorno virtual

```bash
uv venv .venv
# macOS / Linux
source .venv/bin/activate
uv pip install -e .
```
Luego comprobar la versión de Python

```bash
 uv run python --version
```

La versión debería ser `Python 3.13`.

# 4. Configurar variables de entorno

Crear file `.env` a partir del template `.env.example`

```
cp .env.example .env
```

Luego es necesario configurar cada una de las variables

```
AGENT_MODELS="" -> OpenAI | Groq
GROQ_API_KEY="" -> Solo si se utiliza el cliente Groq
OPENAI_API_KEY="" -> Solo si se utiliza el cliente OpenAI

QDRANT_URL="" -> No es necesario si se utiliza la imagen de docker(*)
QDRANT_API_KEY="" -> No es necesario si se utiliza la imagen de docker(*)

TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_WHATSAPP_NUMBER=
```
Las variables de TWILIO solo son requeridas para acceder al ambiente de pruebas (sandbox). Para acceder desde Chainlit no son necesarias. 
Nota: Para poder configurar estas variables es necesario tener una cuenta (gratis) en Twilio.

# 5. Primer ejecución - Accediendo via Chainlit

Primero necestitamos tener instalado Docker [Desktop](https://www.docker.com/products/docker-desktop/). 

Una vez instalado Docker, para ejecutar el projecto localmente debemos utilizar el archivo [Makefile](../Makefile).

Utilizar el comando `agent-run` para iniciar el proyecto:

```bash
make agent-run
```

Esto iniciará Docker Compose con los siguientes servicios: 

* Base de datos Qdrant (http://localhost:6333/dashboard)
* A Chainlit (http://localhost:8000)
* A FastAPI application (http://localhost:8080/docs)

Para bajar la aplicación y eliminando el contenido generado, simplemente ejecute
```bash
make agent-delete
```

Esto bajar la aplicación utilizando `docker compose` y eliminará las bases de datos creadas localmente (directorios `short_term_memory` y `knowledge_data_store`)

Para mas detalle ver [Makefile](../Makefile).

# Logs
Puedes ver los logs de cada contenedor desde el dasboard de Docker Desktop

### Chanlit logs
<p align="center">
<img src="../img/docker-dashboard-logs-chainlit.png" >
</p>

### Kavak API server logs
<p align="center">
<img src="../img/docker-dashboard-logs-apiserver.png" >
</p>