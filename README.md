# Búsqueda en Profundidad

Plugin local para Codex que explora el razonamiento del interlocutor mediante preguntas neutrales. Conserva las afirmaciones, los fundamentos y las preguntas pendientes en un árbol argumental revisable.

## Instalar en Codex

Abre este repositorio como proyecto en Codex. En el directorio de plugins, selecciona el catálogo local **Búsqueda en Profundidad** e instala el plugin del mismo nombre. Si acabas de añadir el catálogo, reinicia la aplicación para cargarlo.

También puedes instalarlo desde este repositorio con la CLI de Codex.

```powershell
codex plugin marketplace add .
codex plugin add bep@bep-local
```

El plugin usa Python 3.8 o posterior, disponible como `python` en el terminal local.

## Usar el plugin

Selecciona **Búsqueda en Profundidad** en el chat donde vas a explorar una idea. Envía los comandos como mensaje completo.

| Comando | Resultado |
| --- | --- |
| `nuevo` | Crea un diálogo en este chat y formula la pregunta de apertura. |
| `árbol` o `arbol` | Muestra el árbol del diálogo actual y enlaza su archivo Markdown. |

Responde a la pregunta en el mismo chat para continuar. Cada turno actualiza el árbol y muestra únicamente la pregunta seleccionada. Puedes pedir una corrección o retomar un nodo por su identificador, por ejemplo, «Quiero volver a P4».

## Archivos de los diálogos

Los árboles se guardan en `arboles/arbol-<sesión>.md` dentro del proyecto. Cada archivo incluye el identificador de su diálogo y el del chat de Codex, además de las ramas y preguntas vigentes. `nuevo` crea otro archivo y conserva los anteriores. Los chats mantienen sus diálogos por separado.

La base local `arboles/.bep.sqlite3` conserva el historial y el estado que el plugin usa para actualizar el Markdown. Las correcciones se aplican desde el diálogo. Git ignora el directorio `arboles/`.

## Referencias del método

- [Especificación](plugins/bep/skills/bep/references/ESPECIFICACION.md)
- [Modelo de estado](plugins/bep/skills/bep/references/MODELO_DE_ESTADO.md) y [esquema JSON](plugins/bep/skills/bep/references/MODELO_DE_ESTADO.json)
- [Función de prioridad](plugins/bep/skills/bep/references/FUNCION_DE_PRIORIDAD.md)
- [Formato del árbol](plugins/bep/skills/bep/references/FORMATO_DEL_ARBOL.md)

## Licencia

Todos los derechos reservados.
