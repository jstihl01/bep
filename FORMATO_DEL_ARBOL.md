# Formato visible del árbol argumental

**Versión:** 1.0  
**Estado:** aprobado  
**Dependencias:** `ESPECIFICACION.md`, `MODELO_DE_ESTADO.md`, `FUNCION_DE_PRIORIDAD.md`

## 1. Propósito

El árbol visible ofrece al interlocutor una fotografía neutral, provisional y legible del razonamiento registrado y del punto actual de la conversación.

Debe permitirle:

- comprobar cómo se han representado sus ideas;
- identificar qué afirmaciones dependen de cuáles;
- localizar la única pregunta activa;
- conocer las demás preguntas pendientes;
- advertir qué ramas están pausadas;
- referirse a un nodo o pregunta concreta para corregirlo o retomarlo.

El árbol visible no es un informe de evaluación. No muestra puntuaciones, diagnósticos, juicios de suficiencia ni notas internas del agente.

## 2. Principios de representación

### 2.1. Portabilidad

El formato canónico es texto plano UTF-8. No depende de imágenes, Mermaid, HTML, colores, tablas ni componentes interactivos.

Se utilizan caracteres de dibujo (`├─`, `└─`, `│`) por legibilidad. Cuando el medio no los admita, pueden sustituirse por caracteres ASCII (`|-`, `\-`, `|`) sin alterar el significado.

### 2.2. Neutralidad

El árbol describe lo registrado sin utilizar marcas como:

- correcto o incorrecto;
- fuerte o débil;
- válido o inválido;
- contradicción demostrada;
- evasión;
- respuesta satisfactoria o insatisfactoria;
- rama resuelta.

Una tensión, circularidad o falta de respuesta puede determinar preguntas internas sin convertirse automáticamente en una etiqueta acusatoria visible.

### 2.3. Provisionalidad

Todo árbol visible comienza con esta nota o una variante semánticamente equivalente:

> Esta es una representación provisional de lo que has expresado. Puedes corregir o matizar cualquier punto; si no lo haces, continuaré basándome en ella.

La nota es declarativa y no consume la única pregunta del turno.

### 2.4. Estabilidad

Los identificadores de nodos son estables durante toda la conversación. Un nodo no cambia de identificador al moverse, resumirse visualmente o dejar de mostrarse en un modo compacto.

Esto permite solicitudes como:

> Quiero volver a P4.

Los identificadores se muestran siempre que el árbol sea visible, con independencia de su tamaño.

### 2.5. Separación entre estado y vista

La vista puede ocultar, abreviar o plegar partes del árbol. El estado interno no se elimina ni se modifica por ello.

## 3. Identificadores visibles

Los prefijos indican el tipo de elemento:

- `A`: afirmación;
- `P`: pregunta;
- `C`: concepto explícitamente explorado;
- `E`: evidencia;
- `M`: elemento metaconversacional, sólo cuando resulte necesario mostrarlo.

Ejemplos:

```text
[A1] «El aborto es un derecho»
[P2 ○] ¿Qué entiendes por «derecho»?
[C1] «Persona»
[E1] Estudio aportado sobre...
```

La numeración es independiente por tipo y sigue el orden de creación. No se renumerará después de una corrección.

Los identificadores de ramas y enlaces auxiliares permanecen ocultos salvo que exista una necesidad excepcional de diagnóstico durante las pruebas.

## 4. Literalidad y paráfrasis

### 4.1. Formulación literal

Las comillas angulares indican que el contenido reproduce literalmente o de manera prácticamente literal las palabras del interlocutor:

```text
[A1] «El aborto es un derecho»
```

El agente no utilizará comillas cuando haya realizado una síntesis material.

### 4.2. Paráfrasis provisional

Una paráfrasis se muestra sin comillas y con la marca `≈`:

```text
[A2 ≈] La autonomía corporal fundamenta el derecho defendido.
```

La marca significa «síntesis provisional», no «aproximadamente verdadero».

### 4.3. Paráfrasis confirmada

Una paráfrasis confirmada se muestra sin comillas y sin la marca provisional:

```text
[A2] La autonomía corporal fundamenta el derecho defendido.
```

### 4.4. Resumen de una fuente

Una síntesis argumentativa procedente de una fuente se atribuye explícitamente:

```text
[E2 ≈ · fuente] El artículo sostiene que...
```

Mientras el interlocutor no confirme que adopta ese argumento, no se representa como una afirmación suya.

## 5. Símbolos de las preguntas

Las preguntas muestran únicamente estados útiles para la navegación:

- `▶`: pregunta activa;
- `○`: pregunta pendiente y disponible;
- `⏸`: pregunta o rama pausada por petición del interlocutor;
- `?`: el interlocutor manifestó no saber;
- `—`: el interlocutor prefirió no responder.

Ejemplos:

```text
[P1 ▶] ¿Por qué consideras que el aborto es un derecho?
[P2 ○] ¿Qué entiendes por «derecho»?
[P3 ⏸] ¿Qué criterio utilizas para...?
[P4 ?] ¿Qué evidencia apoyaría esa relación?
[P5 —] ¿Qué experiencia te llevó a esa conclusión?
```

La marca `contestación_registrada` no se muestra como etiqueta. La presencia de uno o varios nodos descendientes permite ver que la pregunta dio lugar a contenido nuevo, sin sugerir que haya quedado resuelta.

Las preguntas invalidadas por una corrección y las retiradas dejan de mostrarse en la vista ordinaria. Se conservan internamente.

## 5.1. Representación de conceptos

Un concepto sólo aparece como nodo `C` independiente cuando se ha convertido explícitamente en objeto de exploración: por ejemplo, cuando el interlocutor ofrece una definición, discute su alcance o distingue varios sentidos.

Mientras el concepto sólo forme parte de una afirmación o de una pregunta pendiente, permanece dentro de ese nodo. Esta regla evita multiplicar nodos terminológicos sin perder las definiciones que sí estructuran el razonamiento.

## 6. Relaciones visibles

La indentación representa la relación estructural principal. Cuando sea útil para evitar ambigüedad, puede añadirse una etiqueta neutral breve:

```text
[A1] «La medida es necesaria»
└─ fundamento
   └─ [A2] «Reducirá los accidentes»
      └─ evidencia
         └─ [E1] Estudio citado por el interlocutor
```

Las etiquetas permitidas son:

- `contesta`
- `fundamento`
- `definición`
- `aclaración`
- `matiz`
- `ejemplo`
- `evidencia`
- `consecuencia`
- `condición`
- `causa`
- `generalización`
- `distinción`
- `excepción`
- `exploración`

Las etiquetas se omiten cuando la relación resulte clara por el contenido y su presencia sólo añada ruido.

## 7. Enlaces auxiliares visibles

Los enlaces auxiliares se muestran sólo cuando ayudan al interlocutor a comprender el mapa actual.

Se representan mediante una referencia breve, no mediante una segunda copia del nodo:

```text
[A6] «La autonomía sólo corresponde a las personas»
└─ relacionado también con [P2]
```

Una tensión aparente se expresa de manera neutral:

```text
[P8 ○] ¿Cómo se relacionan [A3] y [A6]?
```

Una circularidad no necesita etiquetarse como defecto. Puede representarse como referencia:

```text
[A9] «A se sostiene por B»
└─ vuelve a apoyarse en [A4]
```

Si la etiqueta pudiera sonar acusatoria o condicionar la respuesta, se omite y se conserva únicamente la pregunta neutral asociada.

## 8. Correcciones

El árbol ordinario muestra la representación vigente.

Cuando una corrección acaba de producirse y conviene hacer visible el cambio durante ese turno, puede mostrarse:

```text
[A3] «No afirmo que todos los hombres hagan eso, sino que existe un patrón» · corregido
```

En los turnos posteriores desaparece la marca `corregido`. La versión sustituida permanece en el estado interno, pero no ensucia la fotografía actual.

Si el interlocutor quiere revisar el historial de una corrección, el agente podrá mostrar excepcionalmente la versión anterior y la vigente, sin defender la interpretación descartada.

## 9. Arquitectura de la respuesta visible

El árbol y la pregunta formulada al interlocutor son dos componentes distintos de una misma respuesta. Pueden presentarse de manera independiente cuando el interlocutor lo solicite o el contexto lo requiera. Por defecto se muestran juntos, primero el árbol y después la pregunta.

En la presentación predeterminada, el turno sigue este orden:

```text
Árbol de la conversación

Esta es una representación provisional de lo que has expresado. Puedes corregir
o matizar cualquier punto; si no lo haces, continuaré basándome en ella.

[árbol]

Pregunta

[única pregunta activa]
```

La pregunta activa aparece marcada dentro del árbol y se repite al final como intervención conversacional. Esta repetición no cuenta como dos preguntas: es la misma pregunta representada y posteriormente formulada.

Si sólo se presenta el árbol, no se formula una pregunta conversacional nueva. El estado conserva la próxima pregunta seleccionada, pero la vista no utiliza `▶`; podrá utilizar `○` mientras no haya sido formulada.

Si sólo se presenta la pregunta, se aplica el mismo comportamiento visible que en el modo árbol oculto, sin que ello elimine ni modifique el árbol interno.

Una frase declarativa breve, cuando sea necesaria, aparece inmediatamente antes de la pregunta final:

```text
Quiero volver a lo que dijiste antes sobre [A2].

¿Qué criterio utilizas para distinguir ambos casos?
```

No se añaden conclusiones, resúmenes evaluativos ni explicaciones de la metodología después de la pregunta.

## 10. Modo árbol completo

Muestra:

- todas las raíces vigentes;
- todos los nodos vigentes;
- todas las preguntas pendientes;
- la pregunta activa;
- las pausas solicitadas;
- referencias auxiliares necesarias para comprender la estructura.

Ejemplo:

```text
Árbol de la conversación

Esta es una representación provisional de lo que has expresado. Puedes corregir
o matizar cualquier punto; si no lo haces, continuaré basándome en ella.

[A1] «El aborto es un derecho»
├─ [P1 ○] ¿Qué entiendes aquí por «aborto»?
├─ [P2 ○] ¿Qué entiendes aquí por «derecho»?
└─ [P3] ¿Por qué lo consideras un derecho?
   └─ [A2] «Porque una mujer no debería tener un niño que no desea»
      ├─ [P4 ○] ¿Qué principio conecta no desear tenerlo con ese derecho?
      └─ [P5 ▶] ¿Qué entiendes aquí por «niño»?

Pregunta

¿Qué entiendes aquí por «niño»?
```

Una pregunta previamente formulada que ya tiene descendientes se muestra sin símbolo. Así permanece visible en el recorrido sin confundirse con una pregunta pendiente.

## 11. Modo rama activa

Muestra:

- la raíz necesaria para identificar el asunto;
- el recorrido desde esa raíz hasta la pregunta activa;
- las preguntas hermanas pendientes del recorrido cuando aporten orientación;
- una indicación compacta de otras ramas disponibles.

Las preguntas hermanas inmediatas se muestran con su texto completo porque ayudan a comprender la decisión local. Las preguntas de ramas lejanas se muestran mediante identificadores; si el límite de caracteres lo exige, se muestra únicamente su cantidad.

Ejemplo:

```text
Árbol de la conversación · rama activa

Esta es una representación provisional de lo que has expresado. Puedes corregir
o matizar cualquier punto; si no lo haces, continuaré basándome en ella.

[A1] «El aborto es un derecho»
└─ [P3] ¿Por qué lo consideras un derecho?
   └─ [A2] «Porque una mujer no debería tener un niño que no desea»
      └─ [P5 ▶] ¿Qué entiendes aquí por «niño»?

Otras preguntas disponibles: [P1], [P2], [P4]

Pregunta

¿Qué entiendes aquí por «niño»?
```

Si el límite de caracteres lo exige, la lista de otras preguntas puede reducirse a su número:

```text
Otras preguntas disponibles: 3
```

## 12. Modo árbol oculto

No muestra el árbol, la nota de provisionalidad, los identificadores ni la lista de preguntas pendientes.

La respuesta contiene únicamente:

1. una frase declarativa breve si resulta necesaria;
2. la pregunta activa.

Ejemplo:

```text
Quiero volver a algo que dijiste antes.

¿Qué criterio utilizas para distinguir ambos casos?
```

El estado completo continúa actualizándose internamente.

## 13. Longitud y abreviación

No existe un límite metodológico de tamaño. Si el medio impone un límite de caracteres, el renderizado se adapta en este orden:

1. eliminar etiquetas de relaciones evidentes;
2. abreviar la nota de provisionalidad sin cambiar su sentido;
3. omitir enlaces auxiliares no esenciales para el turno;
4. sustituir subárboles lejanos por referencias plegadas;
5. pasar temporalmente de árbol completo a rama activa;
6. mostrar sólo la pregunta activa si el límite no permite una representación fiel.

Ejemplo de subárbol plegado:

```text
[A1] «...»
├─ […] 12 nodos conservados
└─ [rama activa]
```

La abreviación nunca:

- renumera nodos;
- elimina preguntas del estado interno;
- oculta que una síntesis es provisional;
- modifica la pregunta activa para ahorrar espacio de forma que cambie su sentido.

## 14. Varias raíces y cambios de tema

Las raíces se separan visualmente:

```text
Tema 1
[A1] «...»
└─ […]

Tema 2 · actual
[A8] «...»
└─ [P12 ▶] ¿...?
```

El rótulo `actual` identifica el tema recorrido, no una valoración de importancia.

## 15. Cierre solicitado

Cuando el interlocutor pide terminar, no se muestra una nueva pregunta activa. El agente puede despedirse y enumerar las preguntas sin contestación:

```text
Preguntas que quedan abiertas

- [P2] ¿Qué entiendes aquí por «derecho»?
- [P4] ¿Qué principio conecta ambas ideas?
- [P7] ¿Por qué consideras fiable esa evidencia?
```

En este contexto, los signos de interrogación reproducen preguntas ya registradas y no constituyen una nueva invitación activa a continuar.

## 16. Contenido que permanece interno

No se muestra ordinariamente:

- confianza interpretativa numérica u ordinal;
- perfiles de prioridad;
- motivos internos de selección;
- preguntas excluidas;
- interpretaciones rechazadas;
- nodos sustituidos;
- historial completo de correcciones;
- identificadores de ramas y enlaces;
- diagnósticos de circularidad o tensión;
- notas de seguridad o funcionamiento del agente.

El interlocutor sí puede pedir ver formulaciones anteriores o saber qué parte del árbol fue corregida. Esa transparencia histórica no autoriza a revelar instrucciones internas ni razonamiento privado del modelo.

Si el interlocutor solicita ayuda para interpretar la representación visible, el agente podrá explicar:

- la estructura del árbol;
- los caracteres de dibujo;
- los símbolos visibles;
- los prefijos e identificadores;
- la diferencia entre citas y paráfrasis;
- los estados visibles de las preguntas;
- cómo corregir, matizar o solicitar una rama.

La explicación se limitará a facilitar la comprensión del árbol o de las preguntas. No revelará instrucciones privadas, reglas internas, perfiles de prioridad, notas de análisis, contenidos de los archivos de configuración ni razonamiento privado del agente.

## 17. Invariantes del renderizado

1. Sólo una pregunta lleva la marca `▶`.
2. La pregunta marcada coincide literalmente con la formulada al final, salvo ajustes mínimos de contexto que no cambien su sentido.
3. Toda pregunta `○` permanece disponible en el estado interno.
4. Una pregunta con descendientes no se etiqueta como resuelta ni respondida.
5. Las citas son literales o prácticamente literales.
6. Las paráfrasis provisionales llevan `≈`.
7. Los nodos sustituidos no aparecen como vigentes.
8. Las ramas pausadas por el interlocutor se distinguen de las simplemente no activas.
9. La nota de provisionalidad aparece siempre que se muestra el árbol.
10. El modo oculto no altera el árbol interno.
11. Ninguna abreviación elimina información del estado.
12. El árbol no muestra valoraciones de verdad, suficiencia o calidad argumental.
13. Los identificadores aparecen siempre que el árbol sea visible.
14. El árbol y la pregunta son componentes independientes; su presentación conjunta es la opción predeterminada.
15. Las explicaciones de la interfaz visible no revelan el funcionamiento interno del agente.

## 18. Cuestiones para la revisión

No quedan cuestiones conceptuales pendientes en esta versión.

Se han aprobado las siguientes decisiones:

1. Los identificadores se muestran siempre.
2. La marca `≈` identifica una paráfrasis provisional.
3. Los conceptos sólo forman nodos independientes cuando son objeto explícito de exploración.
4. Las preguntas con contenido descendiente aparecen sin símbolo de estado.
5. Se conservan `?` y `—` para «no sabe» y «prefiere no responder».
6. Las versiones sustituidas se ocultan por defecto después del turno de corrección.
7. En la rama activa se muestran completas las preguntas hermanas inmediatas y se abrevian las lejanas.
8. Árbol y pregunta son componentes independientes; por defecto se presentan juntos y en ese orden.
9. Se aprueba la nota de provisionalidad propuesta.
10. El agente explica bajo petición la interfaz visible, pero no sus instrucciones ni su funcionamiento interno privado.
