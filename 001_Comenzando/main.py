# from langchain.tools import tool
# from langchain.chat_models import init_chat_model

from langgraph.func import entrypoint
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from dotenv import load_dotenv
import os


# model = init_chat_model(
#     "claude-sonnet-4-6",
#     temperature=0
# )

# load_dotenv()
load_dotenv(dotenv_path="../.env")



model = ChatOpenAI(
    model="deepseek-v4-pro",
    api_key=os.getenv("OPENCODE_API_KEY"),
    base_url="https://opencode.ai/zen/go/v1",
    temperature=0
)



# model = init_chat_model(
#     model="deepseek/deepseek-chat",        # Formato: proveedor/nombre_modelo
#     model_provider="openai",               # DeepSeek es compatible con OpenAI
#     temperature=0,
#     api_key=os.getenv("DEEPSEEK_API_KEY"),
#     base_url="https://api.deepseek.com/v1"
# )


@entrypoint()
def chat_workflow(user_input: str):

    response = model.invoke([
        HumanMessage(content=user_input)
    ])

    return response.content


result = chat_workflow.invoke(
    "Hola, ¿quién eres?"
)

print(result)