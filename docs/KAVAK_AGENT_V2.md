# Kavak Agent v2

## Arquitectura
<p align="center">
<img src="../img/architecture-v2.png" >
</p>


## Docker Agent Deployment
<p align="center">
<img src="../img/docker-deployment-v2.png" >
</p>


## Rag Tool: Vehicles Catalog 

### Pipeline
<p align="center">
<img src="../img/rag-tool-pipeline.png" >
</p>

### Preparación de datos

#### Carga inicial
 <p align="center">
<img src="../img/rag-tool-ingest-first-load.png" >
</p>

- 1: Obtiene catalog desde archivo CSV (información básica)
- 2: Procesa cada row para sumar información sobre las caracteristicas del vehiculo
    - Prompt
<p align="center">
<img src="../img/rag-tool-prompt.png" >
</p>

- 3: Genera JSON Dump
- 4: Carga JSON Dump 
- 5: Genera chunks utilizando un custom splitter
    - Aplana JSON y genera 1 chunk por cada tupla (propiedad, valor)
- 6: Embeddings: Genera vectores a partir de los chunks
- 7: Guarda los embeddings en Qdrant



### Recuperación de datos
Como retriever se utiliza la siguiente tool de Langchain:

```python
# ##### Catalog RAG Tool #####
class RagToolSchema(BaseModel):
    query: str 

@tool(args_schema=RagToolSchema, response_format="content_and_artifact")
def catalog_retriever(query: str):
    """Retrieve information to help answer a question.

        Args
        - query: question in English
    """
    logger.info(f"Calling catalog_retriever with: {query}")    
    retriever = catalog_manager.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs={
            "score_threshold": settings.VCATALOG_SIMILARITY_SCORE_THRESHOLD, 
            "k": settings.VCATALOG_RESULTS_TOP_K
        },
    )
    retrieved_docs = retriever.invoke(query)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}")
        for doc in retrieved_docs
    )

    return serialized, retrieved_docs
```


### RAG Tool Synchro - no implementado -
Es necesario implementar un mecanismo que mantenga actualizada la fuente de datos de la tool RAG. A continuación se presenta una posible solución:
<p align="center">
<img src="../img/rag-tool-synch.png" >
</p>


### Tool Package

[Catalog Rag Tool](../src/kavak/catalog_rag_tool/)

