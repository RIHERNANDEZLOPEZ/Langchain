# LangChain vs LangGraph


Para elegir la mejor herramienta, debes considerar las siguientes características clave:
## LangChain
LangChain se enfoca en crear flujos de trabajo secuenciales (paso a paso) rápidos de desarrollar. 

- **Enfoque principal:** Creación rápida de prototipos y flujos de trabajo lineales.
- **Estructura:** Funciona mediante "cadenas" (chains), donde el flujo de información va en una sola dirección.
- **Gestión de Estado:** Limitada. Está orientada a la memoria a corto plazo y a guardar historiales de chat básicos.
- **Casos de uso ideales:** Sistemas de preguntas y respuestas sobre documentos (RAG), chatbots sencillos y automatizaciones simples.

## LangGraph
LangGraph es una extensión diseñada para sistemas de agentes de IA más complejos, permitiendo bucles (loops), lógica condicional, retroalimentación y la gestión de múltiples 
agentes interactuando al mismo tiempo.
- **Enfoque principal:** Sistemas de agentes autónomos y lógica avanzada de producción.
- **Estructura:** Utiliza una arquitectura basada en grafos (nodos y aristas). Esto permite que el agente "piense", evalúe un resultado, corrija errores y repita un paso si es necesario.
- **Gestión de Estado:** Muy robusta y explícita. Todos los agentes comparten y pueden modificar un estado central, lo que facilita pausar, auditar o regresar a un paso anterior en la conversación.
- **Casos de uso ideales:** Asistentes de servicio al cliente complejos, sistemas multi-agente donde varios bots colaboran (ej. uno busca y otro redacta), y flujos con intervención humana requerida.

## Cuándo usar cada uno

Aunque son herramientas diferentes, a menudo se utilizan juntas: se usan los componentes modulares de LangChain (conectores, modelos, herramientas de búsqueda) dentro de la estructura y orquestación de LangGraph.

Para una demostración visual clara de cómo LangGraph maneja los bucles y las decisiones en comparación con el flujo secuencial de LangChain:
- [Curso Básico](01_basico/readme.md)
- [Curso Intermedio](02_intermedio/readme.md)
- [Curso Avanzado](03_avanzado/readme.md)