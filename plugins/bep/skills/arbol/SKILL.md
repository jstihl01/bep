---
name: arbol
description: 'Muestra el árbol Markdown del diálogo actual de bep al invocar $bep:arbol o al enviar «árbol» o «arbol» como mensaje completo en un chat con bep.'
---

# Consultar el árbol

Ejecuta `python "<ruta absoluta a sesiones.py>" arbol` desde la raíz del proyecto donde se inició el diálogo. El script está en `../../scripts/sesiones.py`, relativo al directorio de este `SKILL.md`, y localiza el diálogo más reciente del chat mediante `CODEX_THREAD_ID`.

Reproduce la salida completa del comando, incluido el enlace al Markdown. La consulta mantiene la selección actual, tanto durante la exploración como después del cierre. Si todavía no hay un diálogo en el chat, muestra el mensaje del script para iniciarlo con `$bep:nuevo`.
