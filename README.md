# bep

bep es un plugin local para Codex que toma sus siglas del método de Búsqueda en Profundidad. Te ayuda a examinar cómo se sostiene una idea y organiza tus afirmaciones, fundamentos, conceptos y evidencias en un árbol argumental revisable.

bep explora el árbol mediante preguntas neutrales. Profundiza en la rama activa mientras sus preguntas ayuden a entender la idea y conserva las preguntas de las otras ramas para retomarlas después. Si una interpretación puede cambiar el rumbo del diálogo, primero te pide que la aclares.

## Instalación

### Requisitos

- Codex con acceso a un proyecto local.
- Git para que Codex pueda descargar el catálogo desde GitHub.
- Python 3.8 o posterior, disponible como `python`. El script de guardado usa la biblioteca estándar de Python.

### Desde el chat de Codex

Abre un chat local en Codex y envía este mensaje.

> Instala en mi perfil de Codex el plugin bep del repositorio jstihl01/bep en GitHub. Registra el catálogo de la rama main, instala bep@bep-local y comprueba que queda habilitado.

Cuando Codex confirme la instalación, abre un chat nuevo en el proyecto donde quieras guardar los diálogos.

### Desde el terminal

1. Registra desde el terminal el catálogo `bep-local`, que apunta a la rama `main` de este repositorio.

   ```sh
   codex plugin marketplace add https://github.com/jstihl01/bep.git --ref main
   ```

2. Instala `bep` en tu perfil de Codex.

   ```sh
   codex plugin add bep@bep-local
   ```

3. Ejecuta `codex plugin list` y comprueba que `bep@bep-local` aparece como `installed, enabled`.

## Uso

### Iniciar y consultar un diálogo

Usa los comandos de `bep` en el chat del proyecto local donde quieras guardar los diálogos. Selecciónalos al escribir `$` y envía cada comando como mensaje completo.

| Comando | Resultado |
| --- | --- |
| `$bep:nuevo` | Inicia un diálogo en el chat y te pregunta qué idea quieres explorar. |
| `$bep:arbol` | Muestra el árbol del diálogo actual y enlaza su Markdown. La pregunta activa se conserva. |

En un chat con `bep` también puedes enviar `nuevo`, `árbol` o `arbol` como mensajes completos.

Responde en el mismo chat para continuar. Cada turno de exploración actualiza el archivo y muestra en el chat únicamente la pregunta seleccionada. Si quieres explorar otro tema dentro del mismo diálogo, indícalo en el chat y `bep` añadirá una raíz al árbol.

### Ejemplo de diálogo

| Tú | bep |
| --- | --- |
| `$bep:nuevo` | ¿Qué idea o afirmación quieres explorar? |
| La biblioteca municipal debería abrir los domingos. | ¿Por qué consideras que la biblioteca municipal debería abrir los domingos? |
| Porque muchas personas trabajan de lunes a sábado. | ¿Qué relación ves entre esos horarios de trabajo y la posibilidad de usar la biblioteca? |

En ese punto, `$bep:arbol` podría mostrar un fragmento como este.

```text
[A1] «La biblioteca municipal debería abrir los domingos.»
├─ [P1] ¿Por qué consideras que la biblioteca municipal debería abrir los domingos?
│  └─ [A2] «Porque muchas personas trabajan de lunes a sábado.»
│     └─ [P3 ▶] ¿Qué relación ves entre esos horarios de trabajo y la posibilidad de usar la biblioteca?
└─ [P2 ○] ¿Para quiénes debería estar disponible la biblioteca los domingos?
```

### Leer y corregir el árbol

La indentación muestra cómo se relacionan los nodos. En el ejemplo, la afirmación `A2` responde a `P1` y da pie a `P3`. Los prefijos `A`, `P`, `C` y `E` identifican afirmaciones, preguntas, conceptos y evidencias. Los identificadores se conservan durante el diálogo.

| Marca | Significado |
| --- | --- |
| `▶` | Pregunta activa. |
| `○` | Pregunta pendiente y disponible. |
| `⏸` | Rama pausada a petición tuya. |
| `?` | Indicaste que desconoces la respuesta. |
| `—` | Preferiste dejar la pregunta sin responder. |
| `«…»` | Cita literal o prácticamente literal. |
| `≈` | Paráfrasis provisional que puedes matizar. |

Puedes escribir «En A2 me refería a quienes trabajan los sábados» para corregir una afirmación o «Quiero volver a P2» para retomar esa pregunta. También puedes pedir que se pause una rama y volver a ella más adelante.

Pide cerrar el diálogo cuando quieras terminar. `bep` confirma el cierre y deja el árbol disponible para consultarlo con `$bep:arbol`.

## Archivos de los diálogos

Todos los árboles del proyecto se guardan en la carpeta `arboles/`, en la raíz del proyecto. Cada vez que usas `$bep:nuevo`, `bep` crea un archivo Markdown y conserva los de los diálogos anteriores.

| Archivo | Contenido |
| --- | --- |
| `arboles/arbol-<sesión>.md` | Identificadores del diálogo y del chat de Codex, nota de provisionalidad y árbol con las ramas vigentes. Puedes abrirlo en cualquier editor de texto. |
| `arboles/.bep.sqlite3` | Historial de intervenciones y estado de cada diálogo. `bep` los usa para retomar la pregunta activa, conservar las ramas y actualizar el Markdown. |

El comando `$bep:arbol` consulta el diálogo más reciente del chat en el que lo ejecutas. Para revisar un diálogo anterior, abre su Markdown directamente. En este repositorio, `.gitignore` excluye `arboles/` del seguimiento de Git.

## Referencias del método

- La especificación explica la neutralidad de las preguntas y cómo se tratan la ambigüedad, las correcciones y las evidencias. [Especificación](plugins/bep/references/ESPECIFICACION.md)
- El modelo de estado describe qué guarda `bep` sobre las intervenciones, las ramas y sus relaciones. El esquema JSON define los campos y valores del estado. [Modelo de estado](plugins/bep/references/MODELO_DE_ESTADO.md) · [Esquema JSON](plugins/bep/references/MODELO_DE_ESTADO.json)
- La función de prioridad explica cómo se elige la siguiente pregunta entre las candidatas y cuándo conviene cambiar de rama. [Función de prioridad](plugins/bep/references/FUNCION_DE_PRIORIDAD.md)
- El formato del árbol reúne las convenciones del Markdown, los símbolos y la representación de citas, paráfrasis y referencias entre ramas. [Formato del árbol](plugins/bep/references/FORMATO_DEL_ARBOL.md)

## Licencia

Todos los derechos sobre el código del plugin y la documentación del método están reservados.
