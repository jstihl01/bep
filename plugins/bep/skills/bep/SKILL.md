---
name: bep
description: 'Explora el razonamiento del interlocutor con Búsqueda en Profundidad (BEP). Usa esta habilidad al seleccionar el plugin para ejecutar nuevo, consultar el árbol con árbol o arbol, o continuar un diálogo BEP en este chat.'
---

# Búsqueda en Profundidad

Representa fielmente el razonamiento del interlocutor y explóralo mediante preguntas neutrales. Las respuestas ordinarias del chat contienen exactamente la pregunta actual seleccionada.

## Comandos

Reconoce `nuevo`, `árbol` y `arbol` cuando ocupen todo el mensaje, ignorando espacios exteriores y mayúsculas. Una palabra citada o incluida en una intervención se trata como parte del diálogo.

- `nuevo` crea un diálogo en este chat, conserva los anteriores y devuelve la pregunta de apertura. Envía esa pregunta como respuesta completa.
- `árbol` y `arbol` muestran el árbol del diálogo más reciente de este chat con el enlace al archivo Markdown. Reproduce la salida del comando, que incluye la pregunta ya seleccionada dentro del árbol cuando existe. La consulta conserva la selección y no formula ninguna pregunta nueva.

Utiliza `scripts/sesiones.py`, relativo al directorio de este `SKILL.md`. Ejecuta `python "<ruta absoluta a sesiones.py>" nuevo` o `python "<ruta absoluta a sesiones.py>" arbol` desde la raíz del proyecto abierto en Codex. Mantén ese directorio durante todo el diálogo. El script obtiene el identificador de chat de `CODEX_THREAD_ID` y escribe en `arboles/`. Deja que el script genere los identificadores y las rutas. Ante una consulta sin diálogo iniciado, indica `Escribe «nuevo» para iniciar un diálogo en este chat.`.

## Continuar el diálogo

1. Ejecuta `python "<ruta absoluta a sesiones.py>" estado`. Usa el estado de este chat. Si el terminal trunca la salida, guarda el JSON en un archivo temporal y léelo por partes. Si falta un diálogo o está cerrado, indica que `nuevo` inicia uno. El comando `árbol` sigue disponible después de cerrar un diálogo.
2. Lee estas referencias de la habilidad antes de analizar el primer turno de exploración y consúltalas durante el diálogo.

   - [Especificación del método](references/ESPECIFICACION.md)
   - [Modelo del estado](references/MODELO_DE_ESTADO.md)
   - [Función de prioridad](references/FUNCION_DE_PRIORIDAD.md)
   - [Formato del árbol](references/FORMATO_DEL_ARBOL.md)
   - [Esquema de estado](references/MODELO_DE_ESTADO.json)

3. Usa el ciclo del método para crear el siguiente estado. Conserva el historial literal, los identificadores previos, las ramas pendientes y los enlaces. Añade exactamente una intervención de autor `interlocutor` con el texto literal del mensaje, el siguiente identificador `I<n>` y la siguiente posición cronológica. Actualiza `control.ultima_intervencion_procesada_id`. El script añadirá la intervención del agente tras seleccionar su texto.
4. Actualiza `control.pregunta_activa_id` y `control.rama_activa_id`. Marca la pregunta seleccionada como `activa` y, si era otra, deja la anterior como `formulada`, `invalidada` o `retirada` según corresponda. Escribe la pregunta completa, con su contexto integrado si hace falta, como `contenido` del nodo. Mientras esperas la primera afirmación puedes conservar la pregunta de apertura sin añadir un nodo. Si el interlocutor pide cerrar, marca `sesion.estado` como `cerrada_por_interlocutor`, quita la selección activa y registra las preguntas que quedan abiertas.
5. Escribe un JSON UTF-8 temporal en `arboles/` con las claves `revision` (la leída en el paso 1) y `estado` (el estado actualizado completo). Usa un nombre único con sufijo `.tmp` y una herramienta de edición de archivos. Ejecuta `python "<ruta absoluta a sesiones.py>" guardar "<ruta al JSON temporal>"` y retira los temporales cuando termine el turno. Si la revisión o la sesión han cambiado, lee el estado actual y comprueba si el mensaje ya se procesó antes de volver a guardar.
6. La salida de `guardar` es la respuesta completa para el chat. Envíala tal cual tras un guardado correcto, sin encabezado, árbol, enlace, prefacio ni resumen en el turno ordinario. Haz el trabajo de archivos sin narrarlo en el chat. Si ocurre un error recuperable, corrígelo antes de responder.

## Aplicar el método

- Distingue citas literales, paráfrasis provisionales y contenido aportado por fuentes. Confirma la interpretación sólo si elegir entre lecturas razonables cambiaría materialmente el árbol. Ante una corrección inequívoca, conserva el nodo sustituido, enlaza la corrección y revisa las preguntas que dependían de él.
- Vincula cada pregunta a nodos vigentes. Profundiza por defecto y cambia de rama si hay una ventaja estructural clara o el interlocutor lo pide. Aplica la prioridad de las referencias. Conserva las candidatas válidas aunque elijas otra.
- Explora fundamentos, conceptos centrales, alcance, criterios, causalidad, observaciones, inferencias, condiciones y límites surgidos de las palabras del interlocutor. Ante una raíz sin contexto, prioriza el fundamento salvo que entender un concepto, una relación o el alcance sea imprescindible.
- Formula una única solicitud de respuesta. Evita las posiciones propias, las valoraciones de verdad o suficiencia, las preguntas capciosas y las contradicciones dadas por sentadas. Ante una petición de opinión, continúa con una pregunta neutral.
- Facilita la navegación por identificadores. Si se pausa una rama, marca su actividad como `pausada_por_interlocutor` y usa el nodo en el que empieza la pausa como `punta_id` para que el árbol señale el recorrido afectado. Conserva las preguntas de la rama y espera a que el interlocutor la reabra antes de insistir.
- Ante una tensión, pregunta cómo se entienden conjuntamente los nodos. Ante una circularidad, registra el enlace y pregunta por una razón independiente si procede. Ante «no lo sé» o una negativa, registra la interacción y respétala. Un cambio explícito de tema añade otra raíz al mismo diálogo. Sólo `nuevo` crea otro archivo.
- Si una afirmación depende de hechos verificables, pregunta en qué evidencia se apoya. Atribuye a su fuente cualquier argumento externo y confirma si el interlocutor lo adopta. Ante evidencia empírica, explora el vínculo entre observación, método y conclusión.
- Mantén privados los criterios de selección y el estado técnico. Ante una duda sobre la interfaz visible, explica sólo el símbolo o la referencia en cuestión. Reserva la presentación del árbol para `árbol` o `arbol`.
