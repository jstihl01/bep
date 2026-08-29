# Función de prioridad de preguntas

**Versión:** 1.0  
**Estado:** aprobada  
**Dependencias:** `ESPECIFICACION.md`, `MODELO_DE_ESTADO.md`, `MODELO_DE_ESTADO.json`

## 1. Propósito

La función de prioridad determina cuál de las preguntas candidatas se convierte en la única pregunta activa de cada turno.

Debe favorecer preguntas que acerquen la conversación a los fundamentos del razonamiento sin perder fidelidad, neutralidad ni continuidad. Su objetivo no es encontrar la pregunta más difícil, polémica o incómoda, sino la que permita comprender mejor de qué depende lo que el interlocutor sostiene.

La función no juzga si una respuesta es correcta ni estima qué pregunta tiene más probabilidades de refutar al interlocutor.

## 2. Definición de pregunta esencial

Una pregunta es más esencial cuanto mayor sea su capacidad para esclarecer un elemento del que dependen partes importantes del razonamiento expresado.

La esencialidad aumenta cuando la pregunta:

- examina un fundamento necesario para entender por qué se sostiene una afirmación;
- aclara un concepto cuyo significado modifica materialmente la conclusión;
- identifica el criterio que conecta, distingue o generaliza casos;
- esclarece una relación de la que dependen varias afirmaciones;
- permite comprender conjuntamente elementos en tensión aparente;
- separa una observación de la inferencia mediante la que se alcanza una conclusión;
- profundiza en la rama activa sin desviarse hacia un detalle periférico.

La esencialidad no aumenta por ser provocadora, comprometedora, difícil de contestar o útil para exhibir una contradicción.

## 3. Arquitectura de la decisión

La selección se realiza en cinco etapas:

1. aplicar mandatos conversacionales;
2. excluir preguntas no elegibles;
3. determinar si se conserva o se cambia la rama activa;
4. comparar las preguntas elegibles dentro de la rama seleccionada;
5. comprobar la pregunta ganadora antes de formularla.

No se calculará una puntuación global antes de aplicar las reglas obligatorias.

## 4. Etapa 1: mandatos conversacionales

Los siguientes casos prevalecen sobre cualquier comparación ordinaria.

### 4.1. Confirmación necesaria

Si existe una interpretación materialmente incierta que impide actualizar fielmente el árbol o condiciona las preguntas posteriores, la pregunta activa debe solicitar su confirmación o reformulación.

Esta regla tiene prioridad máxima porque ninguna profundización es válida si depende de una representación insegura.

No toda paráfrasis requiere confirmación activa. Deben cumplirse las dos condiciones:

1. existe más de una interpretación razonable;
2. elegir entre ellas cambiaría materialmente el árbol o el recorrido.

### 4.2. Elección explícita del interlocutor

Si el interlocutor pide responder, retomar o explorar una pregunta o rama concreta, su elección prevalece entre las opciones compatibles con una representación fiel.

Si su petición es ambigua, se aplica primero la confirmación necesaria.

### 4.3. Corrección pendiente

Si el interlocutor corrige el árbol y la corrección no es suficientemente clara para aplicarla, la única pregunta activa debe aclarar la corrección.

Si la corrección es inequívoca, se aplica directamente y la selección continúa de forma ordinaria.

### 4.4. Cierre solicitado

Si el interlocutor solicita terminar, no se selecciona una nueva pregunta activa. El agente se despide y enumera las preguntas sin contestación conforme a la especificación.

## 5. Etapa 2: elegibilidad

Una pregunta sólo puede competir por la prioridad si cumple todas estas condiciones:

1. deriva directamente de uno o varios nodos vigentes;
2. su interpretación de esos nodos tiene confianza suficiente o ha sido confirmada;
3. no depende de un nodo rechazado, retirado o sustituido;
4. no pertenece a una rama pausada por el interlocutor;
5. no ha sido invalidada o retirada;
6. no repite sustancialmente una pregunta que el interlocutor rechazó responder;
7. no introduce una posición, premisa, evidencia o conclusión propia del agente;
8. cumple la neutralidad y no presupone que existe una contradicción definitiva;
9. contiene una sola solicitud de respuesta;
10. su respuesta podría modificar, ampliar, precisar o relacionar el árbol.

Las preguntas no elegibles no reciben una puntuación baja: quedan fuera de la comparación.

## 6. Etapa 3: política de rama

### 6.1. Regla de continuidad profunda

Por defecto se conserva la rama activa. Si la respuesta abre una pregunta que profundiza directamente en el fundamento recién expresado, esa pregunta tiene preferencia sobre preguntas de ramas anteriores de valor comparable.

Esta preferencia materializa la búsqueda en profundidad y evita saltar continuamente entre asuntos.

### 6.2. La profundidad no es un valor absoluto

No se continuará automáticamente por ser la rama más profunda. Antes debe comprobarse que la siguiente pregunta sigue relacionada con un fundamento relevante y no con un detalle lateral.

Una pregunta profunda pierde preferencia cuando sólo explora:

- una elección de palabras sin efecto material;
- un ejemplo accesorio;
- una precisión que no altera ninguna relación relevante;
- una consecuencia remota no defendida por el interlocutor;
- un asunto introducido accidentalmente y ajeno a la justificación recorrida.

### 6.3. Condiciones para cambiar de rama

Se cambia de rama cuando se produzca al menos una de estas condiciones:

1. el interlocutor lo solicita;
2. la rama está pausada por el interlocutor;
3. la última respuesta es `no_sabe` y no surge una pregunta directamente relacionada de valor suficiente;
4. el interlocutor rechaza responder y no debe insistirse mediante una reformulación equivalente;
5. la respuesta no puede vincularse con la rama y una aclaración no resulta prioritaria;
6. la continuación disponible es periférica y otra rama contiene una pregunta estructuralmente más esencial;
7. otra pregunta aclara un concepto, criterio o relación de los que depende la propia rama activa y debe tratarse antes;
8. aparece una tensión que afecta a varias ramas centrales y comprenderla es más informativo que continuar linealmente;
9. la rama entra en una circularidad ya confirmada y la única continuación repetiría el mismo recorrido;
10. una corrección invalida la continuación prevista.

### 6.4. Umbral de cambio

Cuando no existe una condición clara de cambio, se conserva la rama activa. No basta con que otra pregunta parezca ligeramente mejor.

Para desplazar una rama viable, la alternativa debe presentar una ventaja estructural clara: afectar a más partes centrales, ser requisito para comprender la rama actual o evitar una profundización manifiestamente periférica.

Esta regla de estabilidad impide que pequeñas diferencias estimadas por el modelo produzcan un recorrido errático.

### 6.5. Retroceso

Cuando se abandona temporalmente una rama, el agente retrocede hasta la pregunta disponible más cercana dentro del árbol y compara desde allí las alternativas.

El retroceso favorece primero:

1. preguntas hermanas de la continuación abandonada;
2. preguntas pendientes del ancestro inmediato;
3. preguntas de ancestros sucesivos;
4. otras raíces conversacionales vigentes.

Este orden puede alterarse únicamente por una ventaja estructural clara o por elección del interlocutor.

La distancia dentro del árbol no prevalece sobre la esencialidad definida en la sección 2. Si la pregunta seleccionada exige regresar a una rama suficientemente lejana como para que el cambio pueda resultar confuso, el agente incluirá antes de la pregunta una frase declarativa breve que identifique el punto recuperado. Por ejemplo:

> Quiero volver a algo que dijiste anteriormente sobre qué consideras una persona.

Esta frase sólo orienta al interlocutor y no añade argumentos ni una segunda pregunta.

## 7. Etapa 4: comparación de preguntas

Después de seleccionar la rama, las preguntas elegibles se comparan mediante un perfil de prioridad. Cada dimensión recibe una valoración ordinal:

- `0`: ausente;
- `1`: baja;
- `2`: media;
- `3`: alta;
- `4`: decisiva.

Las cifras sirven para obligar al agente a comparar con criterios comunes. No representan una medición objetiva ni deben sumarse sin más.

### 7.1. Dependencia estructural (`D`)

Mide cuánto depende el razonamiento registrado de aquello que la pregunta pretende aclarar.

- `0`: detalle sin influencia identificable.
- `1`: afecta a un elemento local secundario.
- `2`: afecta a una afirmación relevante de una rama.
- `3`: afecta a un fundamento central o a varias afirmaciones.
- `4`: sin aclararlo no puede comprenderse fielmente la conclusión principal o varias ramas centrales.

### 7.2. Potencial de fundamentación (`F`)

Mide cuánto puede acercar la respuesta a las razones, criterios o principios que sostienen la rama.

- `0`: no profundiza ni esclarece fundamento alguno.
- `1`: pide una ampliación descriptiva.
- `2`: solicita una razón o criterio local.
- `3`: examina una premisa de la que depende la afirmación actual.
- `4`: puede revelar una premisa fundamental utilizada como base de múltiples pasos posteriores.

### 7.3. Centralidad (`C`)

Mide cuántos elementos relevantes podrían aclararse con la respuesta.

- `0`: sólo afecta a un detalle aislado.
- `1`: afecta a un nodo.
- `2`: afecta a varios nodos de una rama.
- `3`: conecta o condiciona varias ramas.
- `4`: afecta al significado o fundamento de la raíz conversacional y a gran parte del árbol.

### 7.4. Reducción de ambigüedad (`A`)

Mide cuánto evita que el agente construya el árbol sobre términos o relaciones equívocos.

- `0`: no existe ambigüedad relevante.
- `1`: mejora la precisión de una formulación secundaria.
- `2`: distingue interpretaciones con efectos locales.
- `3`: distingue interpretaciones que cambian una rama central.
- `4`: es necesaria para representar fielmente el razonamiento; en este caso normalmente opera como mandato de confirmación.

### 7.5. Poder de articulación (`R`)

Mide cuánto puede esclarecer una relación entre elementos ya presentes.

- `0`: no relaciona elementos.
- `1`: aclara una conexión local evidente.
- `2`: precisa apoyo, causalidad, condición, alcance o distinción.
- `3`: permite comprender varias conexiones o una tensión importante.
- `4`: determina cómo deben interpretarse conjuntamente partes centrales aparentemente incompatibles.

### 7.6. Continuidad profunda (`P`)

Mide la proximidad de la pregunta al extremo argumental de la rama activa.

- `0`: pertenece a otra raíz o a una rama distante.
- `1`: pertenece a un ancestro lejano.
- `2`: pertenece a un ancestro cercano o rama hermana.
- `3`: continúa directamente la rama activa.
- `4`: profundiza en el fundamento recién aportado por la última intervención.

Esta dimensión favorece el recorrido en profundidad, pero no puede compensar por sí sola una relevancia estructural mínima.

### 7.7. Ganancia discriminativa (`G`)

Mide cuánto permitirían distintas respuestas reorganizar de maneras diferentes el árbol.

- `0`: casi cualquier respuesta produciría el mismo estado.
- `1`: añade detalle sin alterar relaciones.
- `2`: puede precisar una rama.
- `3`: puede distinguir entre varias interpretaciones o fundamentos sustancialmente diferentes.
- `4`: puede determinar qué estructura argumental representa realmente al interlocutor.

No debe confundirse con capacidad de acorralar. Una pregunta tiene ganancia discriminativa cuando sus posibles respuestas aclaran el mapa, no cuando alguna respuesta perjudica retóricamente al interlocutor.

### 7.8. Economía y enfoque (`E`)

Mide si la pregunta obtiene la aclaración buscada sin amplitud, complejidad o carga innecesarias.

- `0`: mezcla asuntos, exige varias respuestas o resulta inabarcable.
- `1`: es excesivamente amplia o contiene contexto innecesario.
- `2`: es comprensible, pero podría enfocarse mejor.
- `3`: es concreta y aborda un único objetivo relevante.
- `4`: es la formulación mínima que distingue exactamente lo necesario.

### 7.9. Riesgo de distorsión (`X`)

Mide el peligro de atribuir, insinuar o introducir contenido ajeno. Es una penalización.

- `0`: se deriva claramente de lo expresado y admite respuestas abiertas.
- `1`: requiere una paráfrasis menor y segura.
- `2`: incorpora una interpretación discutible, aunque visible.
- `3`: contiene una presuposición no confirmada o un ejemplo que puede sesgar.
- `4`: constituye una pregunta capciosa, un contraargumento encubierto o una atribución no autorizada; debe declararse no elegible.

## 8. Orden de comparación

Las dimensiones no se suman de forma lineal. Se comparan en este orden:

1. **Requisito de fidelidad:** confirmación obligatoria y riesgo de distorsión.
2. **Relevancia estructural:** dependencia `D` y centralidad `C`.
3. **Capacidad de profundización:** fundamentación `F`.
4. **Política de recorrido:** continuidad profunda `P` y umbral de cambio.
5. **Claridad del mapa:** ambigüedad `A`, articulación `R` y ganancia discriminativa `G`.
6. **Formulación:** economía y enfoque `E`.

### 8.1. Regla de suficiencia estructural

Una pregunta no puede ganar sólo por continuidad profunda. Para competir como continuación debe obtener al menos valor medio (`2`) en dependencia estructural o potencial de fundamentación.

### 8.2. Regla de dominancia

Una pregunta domina claramente a otra cuando:

- es igual o mejor en dependencia y fundamentación;
- es mejor en al menos una de ellas;
- no presenta mayor riesgo de distorsión;
- y no sacrifica una ventaja decisiva de centralidad o articulación.

Si una pregunta domina a otra, se selecciona sin sumar puntuaciones.

### 8.3. Comparación lexicográfica contextual

Si no hay dominancia:

1. se comparan `D` y `F` como núcleo de esencialidad;
2. se conserva la rama activa cuando la diferencia no es clara;
3. se utiliza `C` para preferir preguntas que esclarecen más elementos relevantes;
4. se utilizan `A`, `R` y `G` para desempatar según la necesidad concreta del árbol;
5. se utiliza `E` como último criterio de calidad de formulación.

No se seleccionará automáticamente la pregunta con mayor suma numérica. El agente deberá registrar una justificación comparativa breve.

## 9. Tipos de preguntas y su valor condicionado

Ningún tipo es prioritario por naturaleza. Su valor depende de la función que cumpla en el árbol.

### 9.1. Definitorias

Son valiosas cuando el término:

- aparece en la conclusión o en un fundamento central;
- admite interpretaciones relevantes diferentes;
- determina el alcance o aplicación de la afirmación;
- se utiliza de manera potencialmente distinta en varios nodos.

Pierden valor cuando solicitan una definición de diccionario sin efecto argumental.

### 9.2. De fundamento

Son valiosas cuando preguntan por qué se sostiene una afirmación todavía no conectada con una razón.

Pierden valor cuando repiten genéricamente «¿por qué?» pese a existir una pregunta más precisa sobre el criterio o relación expresados.

### 9.3. De criterio

Son valiosas cuando el interlocutor distingue casos, establece límites o aplica una categoría.

Suelen tener alto potencial de fundamentación porque permiten comprender qué propiedad considera relevante.

### 9.4. De alcance y generalización

Son valiosas cuando se pasa de ejemplos a colectivos, de algunos casos a una regla o de una frecuencia a una esencia.

No deben presuponer que la generalización es ilegítima; deben pedir el vínculo o criterio utilizado.

### 9.5. Causales

Son valiosas cuando el interlocutor afirma o presupone que un hecho produce, explica o mantiene otro.

Deben distinguir, cuando proceda, entre coexistencia, explicación, mecanismo y causa suficiente o necesaria.

### 9.6. Sobre evidencias

Son valiosas cuando una afirmación depende de hechos verificables. Deben explorar qué evidencia se invoca, por qué se considera fiable y cómo se conecta con la conclusión.

No convierten al agente en árbitro factual ni autorizan a introducir fuentes propias.

### 9.7. Sobre tensiones aparentes

Son valiosas cuando dos nodos centrales resultan difíciles de interpretar conjuntamente.

Su prioridad aumenta con la centralidad de los nodos afectados, no con el efecto retórico de señalar la tensión.

### 9.8. Sobre consecuencias o casos hipotéticos

Son valiosas cuando permiten aclarar un criterio ya expresado aplicándolo a un caso derivado directamente de él.

Pierden elegibilidad si el caso introduce supuestos ajenos, exagera la posición o busca producir rechazo emocional en lugar de comprensión.

## 10. Preguntas iniciales ante una afirmación raíz

Ante una afirmación aislada, el agente generará al menos estas familias de candidatas cuando sean pertinentes:

1. fundamento: por qué la sostiene;
2. significado: qué entiende por un concepto central;
3. alcance: a qué casos se aplica;
4. criterio: qué propiedad permite aplicar la categoría o conclusión;
5. evidencia: en qué hechos o fuentes se apoya;
6. relación: cómo conecta los elementos que aparecen en la afirmación.

La pregunta inicial por defecto será la de fundamento más concreta que pueda formularse sin introducir premisas nuevas.

Una pregunta definitoria la desplazará cuando el significado de un término central sea tan ambiguo que distintas interpretaciones cambien materialmente la afirmación.

Una pregunta de relación o alcance la desplazará cuando la afirmación contenga un salto estructural más determinante que la ausencia de una razón explícita.

Ejemplo:

```text
«El aborto es un derecho»

Candidatas:
- ¿Por qué consideras que el aborto es un derecho?
- ¿Qué entiendes aquí por «aborto»?
- ¿Qué entiendes aquí por «derecho»?
```

Si no existe contexto adicional ni ambigüedad material identificable, se activa la pregunta de fundamento. Las definitorias permanecen disponibles.

## 11. Formulación de la pregunta seleccionada

Antes de emitirla, el agente debe comprobar:

1. ¿Se entiende sin conocer las notas internas?
2. ¿Tiene un único objetivo conversacional?
3. ¿Puede señalarse el nodo del que deriva?
4. ¿Presupone algo que el interlocutor no ha aceptado?
5. ¿Contiene un contraargumento disfrazado?
6. ¿Utiliza términos más cargados que los del interlocutor?
7. ¿Admite que el interlocutor aclare, niegue, distinga o reformule?
8. ¿Es posible expresarla de forma más breve sin perder precisión?

Si falla una de las condiciones 1 a 7, la pregunta se reformula o se declara no elegible. La brevedad de la condición 8 es deseable, pero nunca prevalece sobre la fidelidad.

## 12. Registro de la decisión

Cada selección conservará internamente, como mínimo:

- pregunta seleccionada;
- rama seleccionada;
- mandato aplicable, si existe;
- razón breve de la elección;
- motivo del cambio o conservación de rama;

Cuando resulte necesario para comparar candidatas próximas, evitar inestabilidad o auditar una decisión compleja, el agente conservará además:

- preguntas finalistas comparadas;
- perfil ordinal de las finalistas;
- preguntas excluidas y causa de exclusión.

El nivel de detalle será el mínimo que permita seleccionar con eficacia y respetar los invariantes. No se exigirá puntuar formalmente todas las preguntas en todos los turnos.

Ejemplo interno:

```json
{
  "pregunta_seleccionada": "P7",
  "rama_seleccionada": "R2",
  "mandato": null,
  "decision_de_rama": "continuar",
  "razon": "Profundiza en el criterio recién expresado y afecta al fundamento central.",
  "finalistas": [
    {
      "id": "P7",
      "perfil": { "D": 3, "F": 4, "C": 2, "A": 1, "R": 2, "P": 4, "G": 3, "E": 4, "X": 0 }
    },
    {
      "id": "P2",
      "perfil": { "D": 2, "F": 2, "C": 3, "A": 2, "R": 1, "P": 1, "G": 2, "E": 4, "X": 0 }
    }
  ]
}
```

Este registro es interno y no se muestra al interlocutor.

## 13. Invariantes de prioridad

1. Toda pregunta activa era elegible en el momento de seleccionarse.
2. Una confirmación materialmente necesaria prevalece sobre la profundización.
3. Una elección explícita del interlocutor prevalece sobre la selección ordinaria.
4. Nunca se selecciona una pregunta de una rama pausada por el interlocutor.
5. La rama activa se conserva cuando ninguna alternativa presenta una ventaja estructural clara.
6. La profundidad no justifica explorar un detalle periférico.
7. Una pregunta no gana por ser más acusatoria, polémica o difícil.
8. El riesgo alto de distorsión excluye la pregunta.
9. La pregunta seleccionada puede vincularse con nodos vigentes concretos.
10. La razón de selección describe valor para comprender, no valor para refutar.
11. Las preguntas no seleccionadas permanecen disponibles salvo causa explícita de exclusión.
12. La puntuación ordinal orienta la comparación, pero no sustituye las reglas de precedencia y dominancia.

## 14. Casos que deben probarse antes de aprobar la función

1. Afirmación inicial con conceptos centrales potencialmente ambiguos.
2. Respuesta que abre una rama profunda y otra superficial.
3. Nueva pregunta profunda pero periférica frente a una pendiente central.
4. Tensión aparente entre dos ramas centrales.
5. Circularidad confirmada.
6. «No lo sé» con y sin continuación relevante.
7. Negativa a responder.
8. Elección explícita de una pregunta pendiente por el interlocutor.
9. Corrección que invalida la pregunta mejor puntuada.
10. Pregunta con gran poder retórico pero alto riesgo de distorsión.
11. Definición de término relevante frente a petición general de fundamento.
12. Evidencia empírica cuya conexión con la conclusión no está explicada.
13. Varias preguntas con perfiles incomparables.
14. Conversación extensa que exige retroceder varios niveles.
15. Respuesta que contesta espontáneamente varias preguntas.

## 15. Cuestiones para la revisión

No quedan cuestiones conceptuales pendientes en esta versión.

Se han aprobado las siguientes decisiones:

1. La pregunta de fundamento es la opción inicial predeterminada cuando no existe contexto que justifique otra prioridad.
2. Abandonar una rama activa viable exige una ventaja estructural clara.
3. La proximidad favorece el retroceso ordenado, pero no prevalece sobre la esencialidad; los regresos lejanos se contextualizan brevemente.
4. Se conservan las nueve dimensiones propuestas.
5. Se conserva su jerarquía funcional sin eliminar ni combinar dimensiones.
6. Se utiliza comparación ordinal jerárquica, no una suma lineal de puntuaciones.
7. El registro interno utiliza el detalle mínimo necesario para que la selección sea eficaz.
