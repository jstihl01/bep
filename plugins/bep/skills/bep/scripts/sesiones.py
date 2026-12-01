"""Guarda los diálogos de BEP y publica sus árboles Markdown en el proyecto."""

import argparse
from collections import defaultdict
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import sys
from tempfile import NamedTemporaryFile
from unicodedata import normalize
from uuid import UUID, uuid4


PREGUNTA_INICIAL = "¿Qué idea o afirmación quieres explorar?"
MENSAJE_CIERRE = "Diálogo cerrado."
SIN_DIALOGO = "Escribe «nuevo» para iniciar un diálogo en este chat."
NOTA = (
    "Esta es una representación provisional de lo que has expresado. "
    "Puedes corregir o matizar cualquier punto. "
    "Mientras tanto, continuaré basándome en ella."
)
REFERENCIAS_VISIBLES = {
    "tambien_contesta": "también contesta a",
    "tambien_apoya": "también apoya a",
    "circularidad": "vuelve a apoyarse en",
}


class ErrorSesion(ValueError):
    """Error que puede explicar el plugin al interlocutor."""


def intervencion_agente(turno, contenido):
    return {
        "id": f"I{turno}",
        "turno": turno,
        "autor": "agente",
        "contenido": contenido,
        "marcas": [],
    }


def nuevo_estado():
    return {
        "version_modelo": "1.1",
        "sesion": {"id": str(uuid4()), "estado": "activa"},
        "intervenciones": [intervencion_agente(1, PREGUNTA_INICIAL)],
        "arbol": {"raices_ids": [], "nodos": []},
        "enlaces_auxiliares": [],
        "ramas": [],
        "control": {
            "pregunta_activa_id": None,
            "preguntas_disponibles_ids": [],
            "rama_activa_id": None,
            "ultima_intervencion_procesada_id": None,
            "motivo_ultima_seleccion": None,
            "preguntas_sin_contestacion_al_cierre": [],
        },
    }


def registrar_turno(estado_anterior, estado):
    sesion = estado["sesion"]
    if (
        sesion["id"] != estado_anterior["sesion"]["id"]
        or estado["version_modelo"] != estado_anterior["version_modelo"]
    ):
        raise ErrorSesion("La actualización pertenece a otro diálogo o modelo de estado.")
    if estado_anterior["sesion"]["estado"] != "activa":
        raise ErrorSesion(SIN_DIALOGO)

    historial = estado_anterior["intervenciones"]
    intervenciones = estado["intervenciones"]
    if len(intervenciones) != len(historial) + 1 or intervenciones[:-1] != historial:
        raise ErrorSesion("Cada turno conserva el historial y añade una intervención del interlocutor.")
    intervencion = intervenciones[-1]
    control = estado["control"]
    if (
        intervencion["autor"] != "interlocutor"
        or intervencion["turno"] != len(intervenciones)
        or intervencion["id"] != f"I{len(intervenciones)}"
        or control["ultima_intervencion_procesada_id"] != intervencion["id"]
    ):
        raise ErrorSesion("Revisa la identificación de la intervención actual.")

    nodos = estado["arbol"]["nodos"]
    ids = {nodo["id"] for nodo in nodos}
    if any(nodo["id"] not in ids for nodo in estado_anterior["arbol"]["nodos"]):
        raise ErrorSesion("Conserva los nodos anteriores para mantener su trazabilidad.")
    activas = [
        nodo for nodo in nodos
        if (nodo.get("estado_pregunta") or {}).get("presentacion") == "activa"
    ]
    activa_id = control["pregunta_activa_id"]
    if sesion["estado"] == "cerrada_por_interlocutor" and activa_id is None and not activas:
        respuesta = MENSAJE_CIERRE
    elif sesion["estado"] == "activa" and not nodos and activa_id is None:
        respuesta = PREGUNTA_INICIAL
    elif sesion["estado"] == "activa" and len(activas) == 1:
        activa = activas[0]
        respuesta = activa["contenido"]
        if (
            activa["id"] != activa_id or activa["tipo"] != "pregunta"
            or activa["vigencia"] != "vigente" or activa["origen"] != "pregunta_del_agente"
            or activa.get("cita_literal")
            or not respuesta.startswith("¿") or not respuesta.endswith("?")
            or respuesta.splitlines() != [respuesta]
        ):
            raise ErrorSesion("La pregunta activa debe ser una pregunta vigente en una sola línea.")
    else:
        raise ErrorSesion("Revisa la selección de la pregunta activa.")

    intervenciones.append(intervencion_agente(len(intervenciones) + 1, respuesta))
    return respuesta


def proyectar_nodos(estado):
    arbol = estado["arbol"]
    nodos = {nodo["id"]: nodo for nodo in arbol["nodos"]}
    hijos = defaultdict(list)
    for nodo in nodos.values():
        hijos[nodo["padre_id"]].append(nodo["id"])
    raices = arbol["raices_ids"]
    if (
        len(nodos) != len(arbol["nodos"]) or len(set(raices)) != len(raices)
        or set(raices) != set(hijos[None])
    ):
        raise ErrorSesion("Revisa los identificadores y las raíces del árbol.")

    pausas = {
        rama["punta_id"] for rama in estado["ramas"]
        if rama["actividad"] == "pausada_por_interlocutor"
    }
    vigentes = set()
    pausados = set()
    visibles = defaultdict(list)
    pendientes = [(raiz, None, False) for raiz in reversed(raices)]
    visitados = 0
    while pendientes:
        nodo_id, padre_visible, pausado = pendientes.pop()
        nodo = nodos[nodo_id]
        pregunta = nodo.get("estado_pregunta") or {}
        pausado = pausado or nodo_id in pausas
        if nodo["vigencia"] == "vigente" and pregunta.get("presentacion") not in {"invalidada", "retirada"}:
            if pausado:
                pausados.add(nodo_id)
            vigentes.add(nodo_id)
            visibles[padre_visible].append(nodo_id)
            padre_visible = nodo_id
        pendientes.extend((hijo, padre_visible, pausado) for hijo in reversed(hijos[nodo_id]))
        visitados += 1
    if visitados != len(nodos):
        raise ErrorSesion("Cada nodo debe tener un recorrido válido desde una raíz.")
    return nodos, visibles, vigentes, pausados


def etiqueta(nodo, tiene_hijos, pausado):
    marcas = [nodo["id"]]
    pregunta = nodo.get("estado_pregunta") or {}
    if pregunta.get("presentacion") == "activa":
        marcas.append("▶")
    elif pausado:
        marcas.append("⏸")
    elif pregunta.get("interaccion") == "no_sabe":
        marcas.append("?")
    elif pregunta.get("interaccion") == "rechaza_responder":
        marcas.append("—")
    elif not tiene_hijos and pregunta.get("interaccion") == "sin_contestacion":
        marcas.append("○")

    origen = nodo["origen"]
    cita = nodo.get("cita_literal") or (nodo["contenido"] if origen == "literal" else None)
    if cita:
        contenido = f"«{' '.join(cita.splitlines())}»"
    else:
        contenido = " ".join(nodo["contenido"].splitlines())
    if origen == "parafrasis_provisional":
        marcas.append("≈")
    elif origen.startswith("resumen_de_fuente_"):
        if origen == "resumen_de_fuente_pendiente":
            marcas.append("≈")
        marcas.append("· fuente")
    return f"[{' '.join(marcas)}] {contenido}"


def lineas_arbol(estado):
    nodos, hijos, vigentes, pausados = proyectar_nodos(estado)
    enlaces = defaultdict(list)
    for enlace in estado["enlaces_auxiliares"]:
        texto = REFERENCIAS_VISIBLES.get(enlace["tipo"])
        origen, destino = enlace["origen_id"], enlace["destino_id"]
        if texto and enlace["vigencia"] == "vigente" and origen in vigentes and destino in vigentes:
            enlaces[origen].append(f"{texto} [{destino}]")

    lineas = []
    for raiz in hijos[None]:
        if lineas:
            lineas.append("")
        pendientes = [(raiz, "", "", "")]
        while pendientes:
            nodo_id, prefijo, conector, prefijo_hijos = pendientes.pop()
            texto = etiqueta(nodos[nodo_id], bool(hijos[nodo_id]), nodo_id in pausados)
            if enlaces[nodo_id]:
                texto += " · " + " · ".join(enlaces[nodo_id])
            lineas.append(f"{prefijo}{conector}{texto}")
            descendientes = hijos[nodo_id]
            for indice, hijo in reversed(list(enumerate(descendientes))):
                ultimo = indice == len(descendientes) - 1
                rama = "└─ " if ultimo else "├─ "
                extension = "   " if ultimo else "│  "
                pendientes.append((hijo, prefijo_hijos, rama, prefijo_hijos + extension))
    return lineas


def markdown(estado, chat_id):
    sesion_id = estado["sesion"]["id"]
    encabezado = (
        "# Árbol de la conversación\n\n"
        f"Sesión `{sesion_id}`  \nChat de Codex `{chat_id}`\n\n"
        f"> {NOTA}\n\n"
    )
    lineas = lineas_arbol(estado)
    if not lineas:
        return encabezado + "El diálogo aún no tiene afirmaciones registradas.\n"
    return encabezado + "```text\n" + "\n".join(lineas) + "\n```\n"


def actualizar_archivo(ruta, contenido):
    if ruta.is_file() and ruta.read_bytes() == contenido.encode("utf-8"):
        return
    temporal = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=ruta.parent,
            prefix=".arbol-", suffix=".tmp", delete=False,
        ) as archivo:
            temporal = Path(archivo.name)
            archivo.write(contenido)
        temporal.replace(ruta)
    finally:
        if temporal is not None:
            temporal.unlink(missing_ok=True)


def guardar_estado(conexion, chat_id, estado, revision):
    sesion_id = estado["sesion"]["id"]
    conexion.execute(
        """INSERT INTO dialogos (id, chat_id, revision, estado) VALUES (?, ?, ?, ?)
           ON CONFLICT(id) DO UPDATE SET revision = excluded.revision, estado = excluded.estado""",
        (sesion_id, chat_id, revision, json.dumps(estado, ensure_ascii=False)),
    )


def ejecutar(accion, propuesta):
    try:
        chat_id = str(UUID(os.environ["CODEX_THREAD_ID"]))
    except (KeyError, ValueError) as error:
        raise ErrorSesion("Ejecuta BEP desde un chat local de Codex.") from error

    directorio = Path.cwd() / "arboles"
    base = directorio / ".bep.sqlite3"
    if accion == "nuevo":
        directorio.mkdir(exist_ok=True)
    elif not base.is_file():
        raise ErrorSesion(SIN_DIALOGO)

    with closing(sqlite3.connect(base, timeout=15)) as conexion, conexion:
        conexion.execute("BEGIN IMMEDIATE")
        conexion.execute(
            """CREATE TABLE IF NOT EXISTS dialogos (
                   id TEXT PRIMARY KEY NOT NULL,
                   chat_id TEXT NOT NULL,
                   revision INTEGER NOT NULL,
                   estado TEXT NOT NULL
               )"""
        )
        if accion == "nuevo":
            estado, revision = nuevo_estado(), 0
            salida = PREGUNTA_INICIAL
            guardar_estado(conexion, chat_id, estado, revision)
        else:
            actual = conexion.execute(
                "SELECT revision, estado FROM dialogos WHERE chat_id = ? ORDER BY rowid DESC LIMIT 1",
                (chat_id,),
            ).fetchone()
            if actual is None:
                raise ErrorSesion(SIN_DIALOGO)
            revision, datos = actual
            estado = json.loads(datos)
            if accion == "guardar":
                cambios = json.loads(propuesta.read_text(encoding="utf-8-sig"))
                if cambios["revision"] != revision:
                    raise ErrorSesion("El diálogo ha cambiado. Consulta su estado antes de guardar.")
                salida = registrar_turno(estado, cambios["estado"])
                estado, revision = cambios["estado"], revision + 1
                guardar_estado(conexion, chat_id, estado, revision)

        ruta = directorio / f"arbol-{estado['sesion']['id']}.md"
        documento = markdown(estado, chat_id)
        actualizar_archivo(ruta, documento)
        if accion == "arbol":
            return f"{documento}\n[Abrir archivo Markdown](<{ruta.as_posix()}>)"
        if accion == "estado":
            return json.dumps({"revision": revision, "estado": estado}, ensure_ascii=False, indent=2)
        return salida


def comando(texto):
    texto = normalize("NFC", texto.strip()).casefold()
    return "arbol" if texto == "árbol" else texto


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", type=comando, choices=("nuevo", "arbol", "estado", "guardar"))
    parser.add_argument("propuesta", type=Path, nargs="?")
    args = parser.parse_args()
    if (args.accion == "guardar") != (args.propuesta is not None):
        parser.error("Indica el archivo JSON sólo al guardar un turno.")
    try:
        print(ejecutar(args.accion, args.propuesta))
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
