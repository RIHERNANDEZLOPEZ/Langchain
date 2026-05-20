from langchain.tools import tool
from langchain.chat_models import init_chat_model

from langgraph.func import entrypoint
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

import os
import textwrap

# --------------
import sys
from pathlib import Path
# Agregar carpeta padre al path
sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)
from libs.sqlite import LlmUsageRepository


# Carga el environment variable
load_dotenv(dotenv_path="../.env")


model = init_chat_model(
    "deepseek-v4-flash",
    model_provider="openai",
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/zen/go/v1",
    temperature=0
)

repository = LlmUsageRepository()

print("Chat interactivo (escribe 'exit | q' para terminar)")


while True:
    user_input = input("Tú: ")
    if user_input.lower() == "salir" or user_input.lower()=="q":
        break
    response = model.invoke([HumanMessage(content=user_input)])

        
    # preaparamos datos
    input_length = len(user_input)
    input_string = "[" + str(input_length) + "] " +  textwrap.fill(user_input, 50)

    #convertimos a dict
    response_dict = response.model_dump()

    #guardamos metadata
    repository.save_metadata_dict( {"data": response_dict, "input_string": input_string } )

    ## response = model_with_tools.invoke(promp)
    print(f"Bot: {response.content}")

