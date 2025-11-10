# Kavak Agent

## Arquitectura

<p align="center">
    <img src="../img/architecture.png" >
</p>

## Agent Graph (LangGraph)

<p align="center">
    <img src="../img/agent-graph.png" >
</p>

### Nodos

* memory_extraction_node
    * Encargado de extraer información relevante de la conversación y almacenarla en la memoria de largo plazo

* memory_injection_node
    * Encargado de injectar información relevante (en el system prompt)
* convertation_node
    * Encargado de procesar la conversación con el LLM (agent brain)
* tools_node
    * Nodo especial para interactuar con las herramientas provistas
* summarize_convertaion_node
    * Encargado de sumarizar la conversación cada N mensajes


## Docker compose

<p align="center">
    <img src="../img/docker-compose.png" >
</p>

## Docker Agent deployment

<p align="center">
    <img src="../img/docker-deployment.png" >
</p>


## Roadmap

### ¿Como pontrias el agente en producción?

Rodmap y backlog propuesto para llevar el agente a producción


<p align="center">
    <img src="../img/roadmap.png" >
</p>

### ¿Cómo evaluarías el desempeño del agente?
Evaluar el desempeño del agente implica la evaluación de multiples indicadores que dan seguimiento a objetivos definidos (en su mayoria) al inicio del proyecto.
Cada indicador debe tener una manera clara de medición y los valores a cumplir en cada etapa del ciclo de vida el agente.
Los objetivos a medir pueden (y deben) ser tanto de negocio como técnicos, ej:
- Negocio:
    - Tasa de atención: cuantos clientes atiende en un rango de tiempo.
    - Tasa de conversión: ventas concreatadas / clientes atendidos.
    - Satisfacción del cliente: Realizar encuestas aleatorias para entender que tan conforme estan los clientes con la atención recibida.

- Técnicas
    - Uptime
    - Tasa de fallos
    - Tiempos de respuesta

Si bien pueden no tener impacto en el desempeño del agente, existen otras métricas a considerar para evaluar la solución, ej:
- Costos de infraestructura (cloud, modelos, etc)
- Costos desarrollo y mantenimiento


### ¿Cómo probarías que una nueva versión del agente no tiene retroceso en su funcionalidad?

En la medida que la nueva versión del agente cuente con el mismo, o mas conocimiento y herramientas que su predecesor, su funcionalidad y capacidades no deberían ver afectadas. 
Por otro lado, si la nueva versión implica un cambio en el modelo utilizado, es posible que sea vea afectado su desempeño y sea necesario mejorar los prompts.
