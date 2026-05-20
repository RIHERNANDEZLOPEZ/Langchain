# from langchain.tools import tool
from langchain.chat_models import init_chat_model

from langgraph.func import entrypoint
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from dotenv import load_dotenv
import os
# --------------
import sys
from pathlib import Path
# Agregar carpeta padre al path
sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)
from libs.sqlite import LlmUsageRepository

# import json
#permite imprimir toda la respuesta
# from pprint import pprint



# load_dotenv()
load_dotenv(dotenv_path="../.env")


# maxima simplicidad
# muy buena documentacion
model = ChatOpenAI(
    model="deepseek-v4-pro",
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/zen/go/v1",
    temperature=0
)

# maxima portabilidad
# hay que saber como llamar a los modelos
# ******************************************
# util para 
# - Sistemas de agentes
# - Apps multi-provider
# - Experimentación rápida
# model = init_chat_model(
#     "deepseek-v4-pro",
#     model_provider="openai",
#     api_key=os.getenv("OPENCODE_API_KEY"),
#     base_url="https://opencode.ai/zen/go/v1",
#     temperature=0
# )


#---------------------------------------------------------------
# @entrypoint() Convierte una función normal en un workflow de LangGraph.
#---------------------------------------------------------------
# LangGraph la transforma en:
# un workflow ejecutable
# con runtime
# estado interno
# tracing
# persistencia potencial
# streaming
# retries
# integración con LangSmith
@entrypoint()
def chat_workflow(user_input: str):

    response = model.invoke([
        # crea un mensaje tipo usuario.
        # LangChain usa objetos estructurados para conversaciones.
        # Tipos de mensajes comunes
        # --------------------------------
        #  | Clase         | Role      |
        #  | ------------- | --------- |
        #  | HumanMessage  | user      |
        #  | AIMessage     | assistant |
        #  | SystemMessage | system    |
        HumanMessage(content=user_input)
    ])

    # response NO es string, Es un objeto:
    return response

# Es la forma estándar moderna en LangChain de ejecutar algo.
# Lo que realmente se envía
# Probablemente algo parecido a esto:
# [
#   {
#     "role": "user",
#     "content": "Hola, ¿quién eres?"
#   }
# ]
response = chat_workflow.invoke("Hola, ¿quién eres?")

repository = LlmUsageRepository()
repository.save_metadata(response)

# # print(response.content)

# print("\nRAW METADATA:")
# print(json.dumps(
#     response.response_metadata,
#     indent=2
# ))

# pprint(response.usage_metadata)

# usage = response.usage_metadata
# metadata = response.response_metadata
# print(metadata["model_provider"])
# print(metadata["model_name"])
# print(usage["input_tokens"])
# print(usage["output_tokens"])
# print(metadata["token_usage"]["completion_tokens_details"]["reasoning_tokens"])
# print(metadata["token_usage"]["prompt_cache_hit_tokens"])
# print(usage["total_tokens"])
# print(metadata["token_usage"]["prompt_cache_miss_tokens"])
#timestamp  datetime.utcnow().isoformat()




# ¿Qué ventaja tiene eso?
# Porque LangGraph puede agregar:

# streaming
# retries
# checkpoints
# persistencia
# tracing
# async
# observabilidad
# state management

