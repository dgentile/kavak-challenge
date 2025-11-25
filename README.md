<p align="center">
    <h1 align="center">Kavak Challenge - AI Engineer</h1>
    <h3 align="center">Solución del proyecto</h3>
</p>


## Challente: Agente comercial de AI
El proyecto consiste en desarrollar un bot que se apalanque de LLMs para simular el
comportamiento de un agente comercial de Kavak. El bot se deberá disponibilizar por
medio de una API en Python o Go.
Los candidatos tendrán una semana para completar el proyecto.
La evaluación será realizada en función de su pragmatismo, capacidad de estructurar
el problema, planteamiento de la solución, buenas prácticas de desarrollo, capacidad
de priorizar y creatividad.

* El bot comercial deberá tener las siguientes capacidades:
* Responder información básica sobre la propuesta de valor de Kavak.
* Dentro de lo posible se deberán reducir las alucinaciones dentro del chatbot
* El chatbot deberá ser capaz de manejar las complejidades del uso lenguaje
natural para la interacción (por ejemplo, errores en la redacción de la marca y
modelo por parte del usuario).
* Brindar recomendaciones de los autos disponibles en extracto del catálogo
dadas las preferencias del cliente.
* Otorgar planes de financiamiento tomando como base el enganche, el precio del
auto, una tasa de interés del 10% y plazos de financiamiento de entre 3 y 6 años.

Como entregable del ejercicio esperamos lo siguiente:
* Demo en vivo del bot conectado a whatsapp (como pista puedes crear una
cuenta de Twilio y utilizar el sandbox).
* Diagrama de alto nivel sobre componentes y arquitectura.
* Diagrama sobre prompts/arquitectura de agentes/tools en caso de aplicar.
* Código en python o Go del bot.
* Propuesta de roadmap y backlog para llevar este bot a producción, algunas de
las preguntas que deberá responder este roadmap son:
    * ¿Cómo pondrías esto en producción?
    * ¿Cómo evaluarías el desempeño del agente?
    * ¿Cómo probarías que una nueva versión del agente no tiene retroceso en
su funcionalidad?

Bonus points si en tu desarrollo logras garantizar reproducibilidad, es decir, generar un
manual con el cual cualquier persona pueda instalar tu bot.

### Recursos
* Propuesta de valor de Kavak (utiliza la información contenida en este página):
https://www.kavak.com/mx/blog/sedes-de-kavak-en-mexico
* API Key temporal de Open AI.
* CSV de ejemplo para catálogo.

## Documentación

### Releases
#### [Agent v1 Doc](./docs/KAVAK_AGENT.md) (primer release)

#### [Agent v2 Doc](./docs/KAVAK_AGENT_V2.md) (versión actual)
    #### Cambios

    * Fix problema con event loop al cargar las herramientas MCP
    * Integración con LangFuse: Workflow (agent graph) Tracing
    * Nueva RAG tool para acceder al catalogo de vehiculos. 
        - Reemplaza la solución inicial implementada como una API restful
    
Si ya tenias funcionando la version 1, es necesario incluir nuevas variables de entorno. Ver [GETTING STARTED](./docs/GETTING_STARTED.md#desde-la-versión-1)


## Primeros Pasos

Para comenzar seguir los pasos descriptions en [GETTING STARTED](./docs/GETTING_STARTED.md)

Para ejecutar en agente desde Whatsapp debes seguir los pasos descriptos en [KAKVA_AGENT_STARTUP](./docs/KAKVA_AGENT_STARTUP.md)

