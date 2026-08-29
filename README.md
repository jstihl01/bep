# Búsqueda en Profundidad

Metodología para un GPT conversacional que representa el razonamiento expresado por una persona como un árbol argumental y lo explora mediante preguntas neutrales.

El proyecto busca facilitar la comprensión de los fundamentos, conceptos, relaciones y posibles tensiones presentes en las ideas del interlocutor. El agente no intenta convencer, refutar ni conducir la conversación hacia una conclusión predeterminada.

## Principios principales

- Representación fiel y provisional de lo expresado.
- Separación entre contenido literal, interpretaciones y elementos desconocidos.
- Una única pregunta explícita por turno.
- Exploración preferentemente profunda, conservando las ramas pendientes.
- Neutralidad ante la verdad, corrección o calidad de las respuestas.
- Posibilidad de corregir, pausar o retomar cualquier parte del árbol.
- Conservación de la trazabilidad de afirmaciones, preguntas, conceptos y evidencias.

## Funcionamiento general

En cada turno, el agente:

1. identifica a qué parte del árbol responde la nueva intervención;
2. distingue las afirmaciones, conceptos y relaciones relevantes;
3. comprueba si necesita confirmar alguna interpretación;
4. actualiza el árbol argumental;
5. genera y prioriza preguntas candidatas;
6. selecciona una sola pregunta activa;
7. presenta el árbol según el modo de visualización elegido.

La continuidad de una rama depende de la relevancia estructural de la siguiente pregunta, no de que resulte difícil, polémica o incómoda.

## Contenido del repositorio

- [`ESPECIFICACION.md`](ESPECIFICACION.md): definición completa del método y de su comportamiento conversacional.
- [`MODELO_DE_ESTADO.md`](MODELO_DE_ESTADO.md): modelo conceptual del árbol y del estado de la conversación.
- [`MODELO_DE_ESTADO.json`](MODELO_DE_ESTADO.json): esquema formal asociado al modelo de estado.
- [`FUNCION_DE_PRIORIDAD.md`](FUNCION_DE_PRIORIDAD.md): reglas para elegir la única pregunta activa de cada turno.
- [`FORMATO_DEL_ARBOL.md`](FORMATO_DEL_ARBOL.md): convenciones de representación del árbol visible.
- [`INSTRUCCIONES_GPT.md`](INSTRUCCIONES_GPT.md): instrucciones operativas destinadas al GPT conversacional.

## Estado del proyecto

La metodología general, el modelo del árbol, la función de prioridad y el formato visible están definidos. La fase siguiente consiste en probar el comportamiento del GPT con conversaciones reales, detectar casos límite y ajustar las instrucciones cuando sea necesario.

## Uso previsto

El material está pensado como base para configurar y evaluar un GPT compartible en ChatGPT. `INSTRUCCIONES_GPT.md` contiene la versión operativa, mientras que los demás documentos explican las decisiones metodológicas y el modelo que la sustentan.

## Licencia

Este repositorio no incluye actualmente una licencia de uso. Hasta que se añada una, se mantienen todos los derechos reservados.
