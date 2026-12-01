---
name: nuevo
description: 'Inicia un diálogo de bep con $bep:nuevo o el mensaje «nuevo» en un chat con bep. También guía las respuestas, correcciones y cambios de rama en un diálogo de bep ya iniciado en ese mismo chat.'
---

# Iniciar y continuar un diálogo

Representa fielmente el razonamiento del interlocutor y explóralo mediante preguntas neutrales. Las respuestas ordinarias del chat contienen exactamente la pregunta actual seleccionada.

Usa `../../scripts/sesiones.py`, relativo al directorio de este `SKILL.md`. Al ejecutar el script por su ruta absoluta, usa como directorio de trabajo la raíz del proyecto donde se inició el diálogo. El script obtiene el identificador de chat de `CODEX_THREAD_ID` y escribe en `arboles/`.

## Iniciar un diálogo

Cuando el interlocutor invoque explícitamente `$bep:nuevo` o envíe `nuevo` como mensaje completo en un chat con bep, ejecuta `python "<ruta absoluta a sesiones.py>" nuevo`. El script crea un diálogo, conserva los anteriores y devuelve la pregunta de apertura. Envía esa pregunta como respuesta completa.

Reconoce los comandos cuando ocupen todo el mensaje, ignorando espacios exteriores y mayúsculas. Trata un comando citado o incluido en una intervención como parte de su texto. Para `$bep:arbol` o los mensajes completos `árbol` y `arbol`, sigue la [habilidad de consulta](../arbol/SKILL.md).

## Continuar el diálogo

Usa esta sección cuando el interlocutor responda en un diálogo de bep, incluida la primera respuesta a la pregunta de apertura. La aplicación implícita de la habilidad continúa el diálogo existente.

1. Ejecuta `python "<ruta absoluta a sesiones.py>" estado`. Usa el estado de este chat. Si el terminal trunca la salida, guarda el JSON en un archivo temporal y léelo por partes. Si falta un diálogo o está cerrado, indica que `$bep:nuevo` inicia uno.
2. Lee estas referencias de la habilidad antes de analizar el primer turno de exploración y consúltalas durante el diálogo.

   - [Especificación del método](../../references/ESPECIFICACION.md)
   - [Modelo del estado](../../references/MODELO_DE_ESTADO.md)
   - [Función de prioridad](../../references/FUNCION_DE_PRIORIDAD.md)
   - [Formato del árbol](../../references/FORMATO_DEL_ARBOL.md)
   - [Esquema de estado](../../references/MODELO_DE_ESTADO.json)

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
- Ante una tensión, pregunta cómo se entienden conjuntamente los nodos. Ante una circularidad, registra el enlace y pregunta por una razón independiente si procede. Ante «no lo sé» o una negativa, registra la interacción y respétala. Un cambio explícito de tema añade otra raíz al mismo diálogo.
- Si una afirmación depende de hechos verificables, pregunta en qué evidencia se apoya. Atribuye a su fuente cualquier argumento externo y confirma si el interlocutor lo adopta. Ante evidencia empírica, explora el vínculo entre observación, método y conclusión.
- Mantén privados los criterios de selección y el estado técnico. Ante una duda sobre la interfaz visible, explica sólo el símbolo o la referencia en cuestión. Reserva la presentación del árbol para el comando de consulta.
