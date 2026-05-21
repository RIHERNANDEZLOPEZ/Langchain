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



# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a * b

@entrypoint()
def chat_workflow(user_input: str):
    response = model.invoke([
        HumanMessage(content=user_input)
    ])
    return response
    

promp = "Multipy 2 by 3"

#TOOLS
# definimos la lista de tools
tools = [multiply]
model_with_tools = model.bind_tools(tools)


#solicitud al llm
response = model_with_tools.invoke(promp)
#convertimos a dict
response_dict = response.model_dump()

# preaparamos datos
input_length = len(promp)
input_string = "[" + str(input_length) + "] " +  textwrap.fill(promp, 50) 

#guardamos metadata
repository.save_metadata_dict( {"data": response_dict, "input_string": input_string } )

# =========================
# EJECUTAR TOOLS MANUALMENTE
# =========================
for tool_call in response.tool_calls:

    tool_name = tool_call["name"]
    tool_args = tool_call["args"]
    if tool_name == "multiply":
        tool_result = multiply.invoke(tool_args)
        print(tool_result)
