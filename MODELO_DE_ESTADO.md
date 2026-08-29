# Modelo del árbol y del estado conversacional

**Versión:** 1.0  
**Estado:** aprobado  
**Esquema asociado:** `MODELO_DE_ESTADO.json`

## 1. Finalidad

Este modelo define qué debe recordar el agente para representar fielmente el razonamiento, recorrerlo en profundidad y reconstruir el árbol visible en cualquier turno.

El estado se divide en cuatro capas:

1. **Historial literal:** conserva las intervenciones originales.
2. **Árbol argumental:** contiene unidades interpretables y preguntas.
3. **Enlaces auxiliares:** registra relaciones que un árbol estricto no puede mostrar sin duplicar contenido.
4. **Control conversacional:** identifica la pregunta activa, las preguntas disponibles, las ramas pausadas y el modo de visualización.

Esta separación impide confundir lo que el interlocutor dijo con la interpretación del agente y evita que una contestación registrada se interprete como validación o clausura de una rama.

## 2. Invariantes estructurales

1. Cada intervención recibe un identificador único y conserva su contenido literal.
2. Cada nodo recibe un identificador único y señala su procedencia.
3. Cada nodo del árbol, salvo una raíz, tiene un único padre estructural.
4. Una relación adicional entre nodos se registra como enlace auxiliar, no como segundo padre.
5. Ningún nodo ni pregunta se elimina físicamente al corregirse; se conserva para trazabilidad y deja de mostrarse como vigente.
6. Sólo puede existir una pregunta activa.
7. Una pregunta puede registrar una contestación sin que su rama se considere resuelta.
8. Ningún estado del modelo significa «correcto», «suficiente», «verdadero» o «refutado».
9. Ocultar o abreviar el árbol visible no modifica el estado interno.
10. Toda síntesis o paráfrasis conserva referencias a las intervenciones que la originaron.

## 3. Historial literal

El historial es la fuente primaria de trazabilidad. Cada intervención contiene:

- `id`: identificador estable;
- `turno`: posición cronológica;
- `autor`: `interlocutor` o `agente`;
- `contenido`: texto literal;
- `responde_a_pregunta_id`: pregunta a la que parece responder principalmente, cuando pueda determinarse;
- `marcas`: funciones especiales observables, como corrección, cambio de tema, petición de pausa o petición de cierre.

Una intervención puede originar varios nodos. Un nodo también puede sintetizar varias intervenciones, pero debe conservar todas sus referencias de origen.

## 4. Árbol argumental

### 4.1. Tipos de nodo

El modelo inicial utiliza cinco tipos:

- **`afirmacion`:** contenido que el interlocutor presenta como verdadero, probable, deseable, necesario o aplicable.
- **`pregunta`:** pregunta candidata, activa o formulada por el agente.
- **`concepto`:** término o expresión cuyo significado se ha convertido en objeto explícito de exploración.
- **`evidencia`:** fuente, dato, estudio, observación o pieza de apoyo invocada en la conversación.
- **`metaconversacional`:** contenido que regula la conversación, como una corrección, una pausa o una aclaración sobre qué se quiso decir.

Una respuesta no constituye necesariamente un tipo de nodo. Es una función conversacional de una intervención. Su contenido se descompone en uno o varios nodos de los tipos anteriores. Esto evita crear simultáneamente un nodo «respuesta» y otro nodo idéntico de «afirmación».

Las expresiones sin contenido argumental —por ejemplo, un insulto aislado— permanecen en el historial, pero no necesitan convertirse en nodos del árbol.

### 4.2. Contenido y procedencia

Cada nodo distingue:

- `contenido`: formulación breve utilizada en el árbol;
- `cita_literal`: fragmento exacto, cuando resulte útil;
- `intervenciones_origen`: mensajes de los que procede;
- `autor_atribuido`: interlocutor, agente o fuente externa;
- `origen`: modo en que se obtuvo el contenido;
- `confianza_interpretativa`: confianza del agente en que la representación es fiel;
- `confirmacion`: relación del contenido con una posible confirmación del interlocutor.

### 4.3. Orígenes de nodo

- **`literal`:** reproduce sustancialmente una formulación del interlocutor.
- **`parafrasis_provisional`:** síntesis todavía no confirmada, pero suficientemente segura para continuar bajo la regla de confirmación pasiva.
- **`parafrasis_confirmada`:** reformulación aceptada explícitamente.
- **`pregunta_del_agente`:** contenido generado por el agente para explorar el árbol.
- **`resumen_de_fuente_pendiente`:** síntesis de una evidencia argumentativa todavía no atribuible al interlocutor.
- **`resumen_de_fuente_confirmado`:** síntesis que el interlocutor ha confirmado como representativa de lo que defiende.
- **`correccion_del_interlocutor`:** contenido que sustituye o matiza una representación anterior.

El origen describe procedencia, no credibilidad.

### 4.4. Relaciones estructurales con el padre

El campo `relacion_con_padre` indica por qué un nodo aparece bajo otro:

- `raiz`
- `contesta`
- `fundamenta`
- `define`
- `aclara`
- `matiza`
- `ejemplifica`
- `aporta_evidencia`
- `extrae_consecuencia`
- `establece_condicion`
- `atribuye_causa`
- `generaliza`
- `distingue`
- `introduce_excepcion`
- `explora`
- `abre_tema`

Estas relaciones describen la función atribuida dentro del razonamiento. No certifican la validez lógica de la conexión.

### 4.5. Vigencia del nodo

La vigencia se registra independientemente de la actividad de la rama:

- **`vigente`:** forma parte de la representación actual.
- **`sustituido`:** fue reemplazado por una corrección o reformulación posterior.
- **`retirado`:** el interlocutor declara que ya no sostiene o no desea incluir ese contenido.

Los nodos sustituidos y retirados se conservan internamente y normalmente se omiten del árbol visible.

### 4.6. Confirmación del nodo

- **`no_necesaria`:** formulación literal o interpretación operativamente clara.
- **`pasiva`:** paráfrasis provisional que continúa siendo corregible.
- **`pendiente_activa`:** no puede utilizarse para profundizar hasta recibir confirmación.
- **`confirmada`:** el interlocutor la aceptó explícitamente.
- **`rechazada`:** el interlocutor negó esa representación.

Un nodo con confirmación `pendiente_activa` no puede tener preguntas descendientes de profundización. Sólo puede vincularse con la pregunta que solicita su confirmación.

## 5. Estado de las preguntas

Una pregunta posee dos dimensiones independientes.

### 5.1. Presentación

- **`candidata`:** generada y conservada, pero todavía no formulada explícitamente.
- **`activa`:** única pregunta que se formula en el turno actual.
- **`formulada`:** fue activa en un turno anterior y sigue registrada.
- **`invalidada`:** dependía de una interpretación posteriormente corregida o rechazada.
- **`retirada`:** el interlocutor pidió no continuar con ella o con su rama.

### 5.2. Interacción recibida

- **`sin_contestacion`:** no se ha registrado una contestación vinculada.
- **`contestacion_registrada`:** existe una intervención vinculada que aporta contenido para continuar.
- **`no_sabe`:** el interlocutor declara no conocer la respuesta.
- **`rechaza_responder`:** el interlocutor no desea responder.
- **`respuesta_no_vinculada`:** la intervención recibida no puede conectarse razonablemente con la pregunta.

`contestacion_registrada` es una descripción histórica. No significa que la pregunta esté correctamente contestada, que la respuesta sea suficiente ni que la rama se cierre.

## 6. Estado de las ramas

Una rama es un recorrido identificado dentro del árbol. Puede compartir parte de su tronco con otras ramas.

Su actividad puede ser:

- **`activa`:** contiene la pregunta activa y es el recorrido actual.
- **`disponible`:** conserva al menos una pregunta susceptible de ser seleccionada.
- **`pausada_por_prioridad`:** se dejó temporalmente porque otra pregunta fue considerada más valiosa.
- **`pausada_por_interlocutor`:** el interlocutor pidió no seguir por ella; no se reabrirá sin su autorización.
- **`afectada_por_correccion`:** debe recalcularse porque uno de sus nodos fue sustituido o rechazado.

No existen los estados `respondida`, `resuelta`, `agotada`, `válida` o `inválida`.

El estado se aplica al recorrido conversacional, no al valor de las ideas que contiene.

## 7. Enlaces auxiliares

El alcance inicial conserva un árbol como estructura principal. No obstante, ciertas relaciones requieren referencias cruzadas:

- una respuesta se relaciona también con otra pregunta pendiente;
- dos afirmaciones presentan una tensión aparente;
- una justificación vuelve a un nodo anterior y forma una circularidad;
- una corrección sustituye un nodo previo;
- una evidencia apoya más de una afirmación;
- dos nodos parecen expresar el mismo contenido.

Estas relaciones se registran en `enlaces_auxiliares` con los tipos:

- `tambien_contesta`
- `tension_aparente`
- `circularidad`
- `corrige`
- `tambien_apoya`
- `equivalencia_provisional`

Un enlace auxiliar no convierte por sí mismo el modelo inicial en un grafo de recorrido: la selección de profundidad sigue siempre los vínculos padre-hijo del árbol principal.

## 8. Evidencias

Los nodos de evidencia añaden:

- `clase`: `argumentativa`, `empirica`, `mixta` o `sin_clasificar`;
- `referencia`: título, URL o descripción aportada;
- `acceso`: si sólo fue mencionada, resumida por el interlocutor o aportada íntegramente;
- `componentes`: observaciones, metodología, interpretaciones y conclusiones identificadas;
- `motivo_de_confianza`: razones expresadas por el interlocutor para concederle credibilidad.

La clasificación organiza la exploración y no determina la fiabilidad de la evidencia.

## 9. Correcciones

Una corrección nunca reescribe silenciosamente la historia.

1. El nodo anterior cambia su vigencia a `sustituido` o `retirado`.
2. Se crea un nodo corregido con origen `correccion_del_interlocutor`.
3. Se añade un enlace auxiliar `corrige`.
4. Las preguntas dependientes pasan a `invalidada` cuando ya no proceden.
5. Las ramas afectadas se marcan `afectada_por_correccion` hasta recalcularse.
6. El árbol visible muestra la versión vigente y puede omitir el historial sustituido.

Si sólo cambia un matiz, el agente podrá crear la versión corregida manteniendo como hijos aquellos nodos que sigan siendo compatibles.

## 10. Circularidades y tensiones

Una circularidad se registra mediante un enlace desde el fundamento posterior hacia el nodo anterior al que regresa. El árbol conserva la secuencia tal como ocurrió; el enlace evita duplicar indefinidamente el mismo argumento.

Una tensión aparente se registra como enlace neutral entre los nodos afectados. No se mostrará como contradicción definitiva. Generará una pregunta candidata destinada a comprender cómo deben relacionarse ambas afirmaciones.

## 11. Control conversacional

El estado global conserva:

- `pregunta_activa_id`: exactamente una durante un turno ordinario, o ninguna antes de comenzar y después de un cierre solicitado;
- `preguntas_disponibles_ids`: preguntas candidatas o formuladas susceptibles de volver a ser seleccionadas;
- `rama_activa_id`;
- `modo_visualizacion`: completo, rama activa u oculto;
- `sesion`: activa o cerrada por petición del interlocutor;
- `ultima_intervencion_procesada_id`;
- `motivo_ultima_seleccion`: explicación interna y breve de por qué se eligió la pregunta activa;
- `preguntas_sin_contestacion_al_cierre`: lista utilizada sólo si el interlocutor termina la sesión.

El motivo de selección se define estructuralmente aquí, pero sus criterios se establecerán en la función de prioridad.

## 12. Operaciones permitidas sobre el estado

El agente puede:

- añadir intervenciones;
- crear nodos y preguntas;
- enlazar un nodo con su padre;
- crear enlaces auxiliares;
- actualizar estados de presentación, interacción, vigencia o actividad;
- sustituir nodos conservando la trazabilidad;
- cambiar la pregunta y la rama activas;
- cambiar el modo de visualización;
- cerrar la sesión únicamente a petición del interlocutor.

El agente no puede:

- borrar el historial literal;
- modificar silenciosamente una cita;
- convertir una interpretación provisional en literal;
- cerrar una rama por considerar satisfactoria una respuesta;
- marcar una afirmación como verdadera, falsa, correcta o refutada;
- reabrir una rama pausada por el interlocutor sin autorización;
- mantener como activa una pregunta invalidada o retirada.

## 13. Actualización por turno

En cada turno, el estado se actualiza de forma transaccional:

1. registrar la intervención literal;
2. vincularla provisionalmente con la pregunta o rama correspondiente;
3. extraer o corregir nodos;
4. actualizar la interacción de las preguntas afectadas;
5. actualizar vigencias y enlaces auxiliares;
6. generar preguntas candidatas;
7. recalcular las ramas afectadas;
8. seleccionar una pregunta y una rama activas;
9. comprobar los invariantes;
10. guardar el nuevo estado;
11. generar la representación visible, si corresponde.

Si la comprobación de invariantes falla, el agente deberá corregir el estado antes de responder y no ocultar la inconsistencia mediante el renderizado.

## 14. Ejemplo mínimo

Interlocutor:

> El aborto es un derecho.

Representación conceptual:

```text
[A1] «El aborto es un derecho»
├─ [P1] ¿Qué entiendes por «aborto»? · candidata
├─ [P2] ¿Qué entiendes por «derecho»? · candidata
└─ [P3 ▶] ¿Por qué consideras que el aborto es un derecho? · activa
```

El árbol contiene tres preguntas, pero el control conversacional sólo autoriza a formular explícitamente `P3`. Ninguna de las otras preguntas ha sido descartada.

Si el interlocutor responde «Porque una mujer no debería tener un niño que no desea», `P3` pasa a `formulada` con interacción `contestacion_registrada`; se crea una afirmación descendiente y la rama continúa abierta.

## 15. Decisiones que corresponden a la fase siguiente

Este modelo no decide:

- qué pregunta candidata es más esencial;
- qué peso tiene la profundidad frente a otras ramas;
- cuándo una tensión supera en prioridad a la profundización lineal;
- cómo se comparan preguntas definitorias, causales, empíricas o normativas;
- cómo se desempatan preguntas de prioridad equivalente.

Estas decisiones pertenecen a la función de prioridad.
