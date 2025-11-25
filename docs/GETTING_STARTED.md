# Desde la versión 1

### Cambios en la version 2

    * Fix problema con event loop al cargar las herramientas MCP
    * Integración con LangFuse para monitoreo
    * Nueva RAG tool para acceder al catalogo de vehiculos. 
        - Reemplaza la solución inicial implementada como una API restful
    * Se elimina server-api y se disponibiliza la tool `financing_plans_calculator` via MCP


#### Nuevas configuraciones:

Instalar LangFuse via Docker: [instrucciones](#4-instalar-y-configurar-langfuse-docker) y configurar las variables 

```
LANGFUSE_TRACKING=true
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "pk-lf-..."
LANGFUSE_BASE_URL = "http://localhost:3000"
```
Si no queres utilizar LangFuse configura `LANGFUSE_TRACKING` en false

Inicializar Rag Tool: [instrucciones](#inicializando-rag-tool)

Esta nueva versión implementa la tool `financing_plans_calculator` con MCP. La misma puede ser inspeccionada utilizando MCP Inspector conectandose a `http://localhost:8091`

# Desde cero

### 1. Clonar Repositorio

```
git clone git@github.com:dgentile/kavak-challenge.git
cd kavak-challenge.git
```

### 2. Instalar uv Python package and project manager

Para instalarlo seguir las siguientes [instructiones](https://docs.astral.sh/uv/getting-started/installation/). 

### 3. Instalar dependencias del proyecto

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

### 4. Instalar Docker

Instalar [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### 5. Instalar y configurar LangFuse (docker)

Instalar siguiento los pasos detallados en [LangFuse Docker](https://langfuse.com/self-hosting/deployment/docker-compose)

Configuracion:
- 1 Crear Organización Kavak
- 2 Crear proyecto: kava-agent
<p align="center">
<img src="../img/langfuse-org-project.png" >
</p>

Generar las Key `LANGFUSE_SECRET_KEY` y `LANGFUSE_PUBLIC_KEY` y sumarlas a las variables de entorno del proyecto


En el dashboad principal se podrá ver un resumen general del uso
<p align="center">
<img src="../img/langfuse-dashboard.png" >
</p>


Ingresando a Tracing se podran ver las diferentes trazas
<p align="center">
<img src="../img/langfuse-tracing.png" >
</p>


### 6. Configurar variables de entorno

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

LANGFUSE_TRACKING=true
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "pk-lf-..."
LANGFUSE_BASE_URL = "http://localhost:3000"

TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_WHATSAPP_NUMBER=
```
Las variables de TWILIO solo son requeridas para acceder al ambiente de pruebas (sandbox). Para acceder desde Chainlit no son necesarias. 
Nota: Para poder configurar estas variables es necesario tener una cuenta (gratis) en Twilio.

### 6. Primer ejecución

Para ejecutar el projecto localmente debemos utilizar el archivo [Makefile](../Makefile).

Utilizar el comando `agent-run` para iniciar el proyecto:

```bash
make agent-run
```

Esto iniciará Docker Compose con los siguientes servicios: 

* Base de datos Qdrant (http://localhost:6333/dashboard)
* A Chainlit (http://localhost:8000)
* A WhatsApp Agent (requiere configuraciones extras. [Ver instrucciones](./KAKVA_AGENT_STARTUP.md))
* A MCP Server (http://localhost:8091) (Usar [MCP Inspector](https://modelcontextprotocol-io.translate.goog/docs/tools/inspector?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=es&_x_tr_pto=tc&_x_tr_hist=true) para listar/probar tools)
* Rag Tool - Data Loader: (http://localhost:8092/docs)


Para bajar la aplicación y eliminando el contenido generado, simplemente ejecute
```bash
make agent-delete
```

Este comando baja la aplicación utilizando `docker compose` y eliminará las bases de datos creadas localmente (directorios `short_term_memory` y `knowledge_data_store`)

Para mas detalle ver [Makefile](../Makefile).

####  Inicializando Rag Tool
Para poder utilizar el catalogo de vehiculos (RAG Tool), es necesario realizar la ingesta de datos.

Verificar que Qdrant este correctamente levantado y no exista la collection `vehicles_catalog`:

```bash
curl --location --request POST 'http://localhost:8092/ingest_data'
```

Verificar la ingesta de datos. 
Al ingresar a [Qdrant collections](http://localhost:6333/dashboard#/collections) deberias ver lo siguiente:

<p align="center">
<img src="../img/qdrant-collections.png" >
</p>


#### Accediendo via Chainlit

[Acceder a Chainlit](http://localhost:8000)


### Logs
Puedes ver los logs de cada contenedor desde el dasboard de Docker Desktop

#### Chanlit logs
<p align="center">
<img src="../img/docker-dashboard-logs-chainlit.png" >
</p>

#### Kavak API server logs
<p align="center">
<img src="../img/docker-dashboard-logs-apiserver.png" >
</p>