
# LangChain vs LangGraph - Básico

## 1. Fundamentos de LLMs
Aprender:
- Qué es un LLM
- Tokens
- Temperature : [0 a 0.3] => análisis de datos, Programación, [0.4 a 0.7] -> $edacción de artículos generales o respuestas informativas. [0.8 a 1.0 o más] =>  sesiones de lluvia, de ideas, escritura creativa, (cuentos, novelas, poemas) o marketing de contenidos.
- System prompts: cómo debe comportarse el modelo
- Prompting: lo que el usuario quiere hacer.
- Context window: la cantidad máxima de información que el modelo puede “tener en memoria” en una sola petición.
- Streaming: Permite que un LLM genere y muestre su respuesta en tiempo real
- Function calling: capacidad del llm que permite ejecutar código externo o interactuar con bases de datos
- Structured output: técnica que obliga al modelo a entregar sus respuestas en un formato predefinido y estricto (como JSON o XML)
- Embeddings: técnica que convierte datos complejos —como palabras, frases, imágenes o audios— en listas de números (vectores)
- RAG (conceptualmente): técnica de IA que conecta un modelo de lenguaje con fuentes de información externas

---

## 2. Configuración del entorno
Aprender:
- Python virtualenv / uv / poetry
- Variables de entorno
- API keys
- `.env`

Librerías:
```bash
langchain
langchain-core
langchain-openai
python-dotenv
```

---

## 3. Chat Models: Los modelos chat trabajan con mensajes. system, human, ai
Aprender:
- `ChatOpenAI`
  * SystemMessage define:
    - comportamiento
    - reglas
    - rol del modelo
  * HumanMessage define:
    - Representa lo que dice el usuario.
  * AIMessage
    - Representa respuestas previas del modelo.
    - Se usa para:
      * continuar conversaciones
      * mantener contexto
- `invoke()`: Pides comida y te quedas parado esperando.
  * Cuando se incluyen los tres, el LLM ve algo asi
    ```python
        response = llm.invoke([
            SystemMessage(content="Eres experto en Python"),
            
            HumanMessage(content="¿Qué es un decorator?"),
            
            AIMessage(content="Un decorator permite modificar funciones."),
            
            HumanMessage(content="Dame un ejemplo")
        ])
    ```
    ```text
        SYSTEM:
        Eres experto en Python

        USER:
        ¿Qué es un decorator?

        ASSISTANT:
        Un decorator permite modificar funciones.

        USER:
        Dame un ejemplo
    ```
- `ainvoke()`: Pides comida y haces otras cosas mientras llega.
- `stream()`: devuelve la respuesta poco a poco, token por token, en tiempo real. En vez de esperar toda la respuesta completa.
    ```python
        for chunk in llm.stream("Explica Python"):
          print(chunk.content, end="")
    ```
    - Qué es chunk: Es un pedazo de la respuesta.
- `batch()` : sirve para hacer múltiples llamadas al modelo al mismo tiempo.
  * **¿Por qué usarlo?**   Porque es:
    - más rápido
    - más eficiente
    - mejor para procesamiento masivo
  * **Casos típicos**
    - clasificar muchos textos
    - resumir documentos
    - generar embeddings
    - evaluar prompts
    - procesar datasets
  ```python
    responses = llm.batch([
        "Pregunta 1",
        "Pregunta 2",
        "Pregunta 3"
    ])
  ```

Conceptos:
- mensajes system/human/ai
- sincronía vs asincronía

---

## 4. Prompt Templates:
### ChatPromptTemplate
Sirve para construir prompts dinámicos y reutilizables.
  ```python
  # en vez de esto:
  question = "¿Qué es Python?"

  prompt = f"""
    Eres experto en programación.
    Responde:
    {question}
  """

  #hacemos esto
  prompt = ChatPromptTemplate.from_messages([
      ("system", "Eres experto en programación"),
      ("human", "{question}")
  ])
  messages = prompt.invoke({
      "question": "¿Qué es Python?"
  })
  ```
  **Resultado final enviado al LLM**
  ```text
    SYSTEM:
    Eres experto en programación

    USER:
    ¿Qué es Python?
  ```

  **El template controla:**
  - instrucciones
  - contexto
  - comportamiento
  - formato
  - personalidad
  - datos enviados

### placeholders
un espacio dinámico dentro del template. En este caso es "{question}"

### variables dinámicas
los valores reales que reemplazan los placeholders. En este caso es el valor de  "{question}", es decir "¿Qué es Python?"

### partials
sirve para pre rellenar variables del template. Así no tienes que enviarlas siempre.
  ```python
  prompt = prompt.partial(
      role="experto en Python"
  )
  prompt.invoke({
      "question": "¿Qué es un decorator?"
  })
  ```

   **Resultado final enviado al LLM**
  ```text
    SYSTEM:
    Eres experto en programación

    USER:
    ¿Qué es Python?
  ```
### few-shot prompting
Sirve para darle ejemplos al LLM antes de la pregunta real. El modelo aprende el patrón de esos ejemplos.
  ```python
  prompt = ChatPromptTemplate.from_messages([
      ("system", "Clasifica sentimientos"),

      ("human", "Me encantó la película"),
      ("ai", "positivo"),

      ("human", "La película fue horrible"),
      ("ai", "negativo"),

      ("human", "{text}")
  ])
  ```
---

## 5. Output Parsers
Sirve para transformar o estructurar la respuesta del LLM. Porque los LLM normalmente responden texto libre.
### StrOutputParser
  Sive para transformar la salida del llm en texto
  ```python
  # Modelo
  llm = ChatOpenAI(model="gpt-4.1-mini")

  # Parser
  parser = StrOutputParser()

  # LLM + parser
  chain = llm | parser

  # Pregunta
  response = chain.invoke("¿Qué es Python?")

  print(response)
  ```
  **Resultado:** AIMessage(content='Python es un lenguaje...')

### parseo básico
Es tomar la respuesta del LLM y convertirla en algo más útil.
  Sive para transformar la salida del llm en texto
  ```python
  # Modelo
  llm = ChatOpenAI(model="gpt-4.1-mini")

  # Parser
  parser = StrOutputParser()

  # Respuesta del LLM
  response = parser.invoke("¿Qué es Python?")

  print(response)
  ```
  **Resultado:**  'Python es un lenguaje...'
### validación
verificar que la salida del LLM tenga el formato esperado.
  ```python
  # Modelo esperado
  class User(BaseModel):
      name: str
      age: int

  # Parser
  parser = PydanticOutputParser(pydantic_object=User)

  # Prompt template
  prompt = ChatPromptTemplate.from_messages([
      (
          "system",
          "Responde SOLO en formato JSON válido."
      ),
      (
          "human",
          """
          Genera un usuario con:
          - name
          - age

          {format_instructions}
          """
      )
  ])

  # Modelo
  llm = ChatOpenAI(model="gpt-4.1-mini")

  # Eso es LCEL (LangChain Expression Language).
  # significa conectar pasos en secuencia.
  # El operador |  Es como: “la salida de uno entra al siguiente”.
  chain = prompt | llm | parser

  #Flujo
  #1. prompt
  # Construye los mensajes.

  #2. llm
  #Envía esos mensajes al modelo.

  #3. parser
  #Transforma/valida la respuesta.

  # Ejecutar
  response = chain.invoke({
      "format_instructions": parser.get_format_instructions()
  })

  print(response)
  ```
---

## 6. LCEL (MUY IMPORTANTE)
El corazón de LangChain moderno.
LCEL = LangChain Expression Language. Es una forma declarativa de conectar componentes usando operadores como: |

- operador `|`: Es simplemente el operador que conecta componentes.
- composición: crear sistemas complejos uniendo piezas pequeñas
- pipelines: múltiples etapas de procesamiento
- chaining: encadenar pasos

Ejemplo conceptual:

```python
prompt | llm | parser
```

---

## 7. Runnables
Si LCEL es el lenguaje. los Runnables son las piezas fundamentales. TODO en LangChain moderno gira alrededor de esto.
- Es algo que recibe entrada y produce salida
- Los runnables permiten construir pipelines funcionales
- Un Runnable es cualquier objeto que puede:

  * .invoke()
  * .batch()
  * .stream()

### Ejemplos de runnables
```text
| Runnable      |	Qué hace                  
| Prompt        |	genera prompts            
| LLM           |	genera texto              
| Parser        |	parsea salida             
| Retriever     |	busca documentos          
| Lambda        |	ejecuta función Python    
| Parallel      |	ejecuta ramas             
| Passthrough   |	pasa datos                
```

El runable te permite meter lógica personalizada dentro del pipeline.
```python
def limpiar(texto):
    return texto.strip().replace("\n", " ")

cleaner = RunnableLambda(limpiar)
#integrado con LCEL
chain = prompt | llm | parser | cleaner
```

### RunnableLambda
```python
def agregar_longitud(data):
    data["longitud"] = len(data["texto"])
    return data

transformer = RunnableLambda(agregar_longitud)
```

### RunnableSequence
Representa una secuencia de runnables.
Aunque normalmente usarás: |
```python
chain = RunnableSequence(
    prompt,
    llm,
    parser
)

#Equivalente moderno : chain = prompt | llm | parser
```

### RunnableParallel
ermite ejecutar múltiples ramas al mismo tiempo.
```python
# Runnable 1
upper = RunnableLambda(
    lambda x: x.upper()
)

# Runnable 2
count = RunnableLambda(
    lambda x: len(x)
)

# Ejecutar ambos en paralelo
pipeline = RunnableParallel({
    "texto_mayusculas": upper,
    "longitud": count
})

resultado = pipeline.invoke("hola langchain")

print(resultado)
```


### RunnablePassthrough
Hace NADA, literalmente. Recibe input y lo regresa igual
Sirve para mantener datos disponibles dentro del pipeline.

### Ejemplo:
Supongamos que quieres:
- conservar el texto original
- generar una versión en mayúsculas y devolver ambas.

---

**Sin RunnablePassthrough**
```python
# Simulamos un retriever
retriever = RunnableLambda(
    lambda q: f"Contexto sobre: {q}"
)

pipeline = RunnableParallel({
    "contexto": retriever
})

resultado = pipeline.invoke("¿Qué es LangChain?")

print(resultado)
```
Resultado
```json
{
    'contexto': 'Contexto sobre: ¿Qué es LangChain?'
}

🚨 Problema
Perdiste la pregunta original.
Ya no tienes: "¿Qué es LangChain?"
```

---

**SOLUCIÓN: RunnablePassthrough**
```python
retriever = RunnableLambda(
    lambda q: f"Contexto sobre: {q}"
)

# REGLA INTERNA
# Un dict de Runnables = RunnableParallel
# aqui convierte este dict a RunnableParallel
pipeline = {
    "pregunta": RunnablePassthrough(),
    "contexto": retriever
}

resultado = pipeline.invoke("¿Qué es LangChain?")

print(resultado)
```
Resultado
```json
{
    'pregunta': '¿Qué es LangChain?',
    'contexto': 'Contexto sobre: ¿Qué es LangChain?'
}
```

Finalmente sabemos que los runables nos permiten hacer:
- transformación de datos
- pipelines funcionales

### PIPELINE
Un pipeline es una secuencia (o grafo) de transformaciones de datos

```text
                ┌──────────────────────┐
                │ RunnablePassthrough  │ ─────► "¿Qué es LangChain?"
input ─────────►│                      │
                └──────────────────────┘
                         │
                         ▼
                      pregunta


                ┌──────────────────────┐
                │ retriever            │ ─────► "contexto..."
input ─────────►│                      │
                └──────────────────────┘
                         │
                         ▼
                      contexto


Entonces el pipeline es:
input
  ├──► identidad (passthrough)
  └──► transformación (retriever)
          ↓
     resultado combinado



Incluye:
- entrada
- transformaciones
- ramas (paralelo o secuencial)
- salida final
```

Hay dos tipos de pipelines:
1. RunnableSequence
2. RunnableParallel


---

## 8. Structured Output
forzar al modelo a devolver datos con formato controlado

- Pydantic: Pydantic es una librería de Python para definir: esquemas de datos + validación
- JSON schema: Es lo mismo concepto, pero en formato JSON.
```text
| Pydantic           | JSON Schema        |
| ------------------ | ------------------ |
| Python             | JSON               |
| fácil de usar      | estándar universal |
| usado en LangChain | usado por APIs     |

```
- `.with_structured_output()`: Convierte un LLM normal en uno que responde: SIEMPRE en formato estructurado

```python
class Ciudad(BaseModel):
    pais: str
    capital: str

llm = ChatOpenAI(model="gpt-4.1-mini")

structured_llm = llm.with_structured_output(Ciudad)

resultado = structured_llm.invoke("Dame el país y capital de Francia")

print(resultado)
print(resultado.pais)
print(resultado.capital)
```
---

## 9. Manejo de contexto
Este punto es clave porque aquí entiendes algo que mucha gente mezcla:
- 👉 un LLM no “recuerda” nada por sí solo
- Cada llamada es independiente.

```
Si haces esto:

llm.invoke("Me llamo Ricardo")
llm.invoke("¿Cómo me llamo?")

El modelo responde:

"No sé"
💥 ¿Por qué?


Porque cada invoke() es aislado: 
input → LLM → output

No hay memoria automática.

--------------------------------------------------------------
🧠 Entonces ¿qué es “contexto”?

Contexto =

información que tú le vuelves a mandar en cada request
```

### Historial manual: Tú construyes la conversación.
```json
messages = [
    HumanMessage(content="Me llamo Ricardo"),
    AIMessage(content="Encantado Ricardo"),
    HumanMessage(content="¿Cómo me llamo?")
]

respuesta = llm.invoke(messages)
print(respuesta.content)
---------------------------------------------
💥 Output:
Te llamas Ricardo
```
### Mensajes
LangChain usa objetos estructurados:
- HumanMessage
- AIMessage
- SystemMessage
```python
messages = [
    SystemMessage(content="Eres un asistente experto en programación"),
    HumanMessage(content="Explícame Python")
]


🧠 Qué hace SystemMessage
Define reglas:
cómo debe comportarse el modelo

```

### 3. Conversación simple
---
- Memory (actual) - Context management

  Aquí NO usamos memoria automática.

  Solo vamos agregando mensajes manualmente.

  ```python

  llm = ChatOpenAI(model="gpt-4.1-mini")
  chat_history = []

  # turno 1
  chat_history.append(HumanMessage(content="Me llamo Ricardo"))
  chat_history.append(llm.invoke(chat_history))

  # turno 2
  chat_history.append(HumanMessage(content="¿Cuál es mi nombre?"))

  respuesta = llm.invoke(chat_history)
  print(respuesta.content)

  ```

- Memory (DEPRECADA) - clásica manera antigua vieja
  ```
  Antes LangChain tenía:

  ConversationBufferMemory
  ConversationChain
  Memory wrappers automáticos
  Problema de esa approach
  opaco + difícil de controlar + deprecated en muchos casos
  💥 En el enfoque moderno

  👉 tú controlas el contexto manualmente o con LCEL
  ```
