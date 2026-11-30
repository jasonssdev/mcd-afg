# Extensión con modelos de pago: seis modelos frente a la línea base local

| | |
|---|---|
| **Documento** | 18 — Extensión con modelos de pago |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 2.3 |
| **Fecha** | 2026-11-30 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-28 | Versión inicial. Resultado general de la extensión del Experimento A con seis modelos de pago (dos de OpenAI, dos de Anthropic y dos de Google): comparación lado a lado de calidad, veredicto, tiempo y costo, efecto de la versión del programa y límites declarados. | Las seis corridas terminaron y el análisis general quedó registrado en el notebook 33; ningún documento reunía el resultado del conjunto. |
| 2.0 | 2026-11-29 | Se agregan las respuestas de C2 con cada extractor frente a C1 (sección 7 y resumen): ningún extractor supera a C1 en E3 y uno queda bajo; el efecto de la infraestructura sobre C1 no se demuestra. Se actualizan el alcance, las secciones 8 y 10 y se renumeran las secciones siguientes. | Las siete corridas de respuestas (seis extractores de pago y la línea base 0.7.3; 297 de 297 respuestas cada una, sin errores y juzgadas) y su comparación con C1 (issue #342; notebook 33, sección 8). Cambia una cifra y una conclusión: la sección 7 de la versión 1.0 decía que esa medición estaba pendiente. |
| 2.1 | 2026-11-29 | Nota de remisión: las respuestas de C2 con cada extractor frente a C1 (sección 7) responden también a la tercera observación del profesor, cuya estimación está en el avance 21. No cambia ninguna cifra. | Retroalimentación del profesor sobre el preinforme 02; las respuestas viven en los avances 19 a 22. |
| 2.2 | 2026-11-30 | Se registra el costo total de la extensión: los seis pilotos de una serie (USD 2,58) más las seis corridas completas (USD 68,35) suman **USD 70,93** (resumen y sección 3). No cambia ninguna cifra existente. | Los costos de los pilotos ya estaban en los documentos 15 a 17 (Google USD 0,24 y 0,81; OpenAI USD 0,17 y 0,04; Anthropic USD 0,08 y 1,24); faltaba reunirlos con los de las corridas completas para dejar el gasto total registrado. |
| 2.3 | 2026-11-30 | Propuesta de precisiones sobre la comparación de respuestas y el costo calculado de la extensión. | Distinguir las medias observadas, los intervalos y la trazabilidad del costo al preparar la presentación final. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento cierra la extensión del Experimento A con modelos de pago
> ([ADR 0026](../decisions/0026-adr-extension-extractor-con-modelos-hosted.md)): junta los seis
> modelos y los compara entre sí. El detalle de cada laboratorio está en los documentos
> [15 (Google)](15-jss-extraccion-google.md), [16 (OpenAI)](16-jss-extraccion-openai.md) y
> [17 (Anthropic)](17-jss-extraccion-anthropic.md), y la línea base de la misma versión del programa,
> en el [documento 14](14-jss-linea-base-openkos-0-7-3.md). Desde la versión 2.0 incluye, en la sección 7, las respuestas del Experimento B solo de C2 con cada extractor
> (agregadas). Las
> series son de **evaluación**: se muestran identificadores y cifras agregadas, nunca frases de decisión
> ni contenido de transcripciones ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).
> Cada cifra remite al [notebook 33](../../notebooks/33-jss-extraccion-con-modelos-de-pago.ipynb), que
> es el análisis que la respalda, y se muestra con los dos decimales de ese notebook. Es un resultado
> **descriptivo**: las series de evaluación ya se usaron en la corrida formal, de modo que nada de lo que
> sigue confirma una hipótesis de la tesis.

## En una página

- **Qué se hizo.** La etapa que extrae las decisiones de las reuniones (el eslabón más débil de C2, que
  con el modelo local `qwen3:8b` encuentra menos de un tercio de las decisiones anotadas a mano) se repitió
  con seis modelos de pago, dos por laboratorio, sobre las mismas 11 series de evaluación y con 3
  repeticiones cada una (notebook 33, secciones 1 y 4).
- **Resultado.** **Cuatro de los seis modelos mejoran la extracción** según la regla fijada de antemano:
  `gpt-6-luna`, `claude-haiku-5-5`, `claude-sonnet-5-5` y `gemini-4-argon`. Los otros dos,
  `gpt-5-mini` y `gemini-3.8-flash`, no muestran diferencia demostrada. Ninguno empeora (sección 5 del
  notebook).
- **Calidad.** El mejor recall es el de `gemini-4-argon` (0,71, frente a 0,31 de la corrida formal); el
  mejor F1, también el suyo (0,42, frente a 0,20). `claude-sonnet-5-5` le sigue con 0,67 y 0,40.
- **Costo y tiempo.** Las seis corridas completas costaron **USD 68,35** en total; con los seis pilotos previos
  (USD 2,58), el gasto de la extensión es de **USD 70,93**. Las corridas completas van de
  USD 1,07 (`gpt-6-luna`) a USD 32,77 (`claude-sonnet-5-5`). Los seis modelos son más rápidos que el modelo
  local (mediana por reunión de 67 a 195 s, frente a 307 s). Más costo no significa más calidad (sección 6
  del notebook).
- **Efecto de la versión del programa.** Pasar de la versión 0.7.0 (corrida formal) a la 0.7.3 (la de los
  modelos de pago), con el mismo modelo local, **no muestra un efecto demostrado**: las diferencias son de
  -0,00 y sus intervalos cruzan el 0 (sección 3 del notebook).
- **Las respuestas (versión 2.0).** Se midió si C2 responde mejor que C1 con cada extractor, en el tipo de
  pregunta principal (E3, la evolución de una decisión). **Ningún extractor logra que C2 supere a C1.** Uno
  (`gpt-6-luna`) queda por debajo; los otros cinco y la línea base local no se distinguen de C1, con
  intervalos anchos (notebook 33, sección 8; sección 7 de este documento).
- **El efecto de la infraestructura no se demuestra.** C1 acertó menos en E3 con el servidor de modelos
  actual (0,43 frente a 0,54), pero el intervalo de esa diferencia llega justo a 0: no se puede afirmar que
  la caída sea real (notebook 33, sección 8).
- **Qué no dice.** La sección de respuestas es descriptiva y mide solo estos extractores en su fecha.
  Encontrar más decisiones no basta para responder mejor que C1.

> **Revisión posterior al preinforme 02.** Las respuestas de C2 con cada extractor (sección 7) alimentan la tercera observación del profesor: cuánto debería mejorar el extractor para que C2 alcance a C1. Esa estimación está en el [avance 21](21-jss-brecha-del-extractor.md) y el resumen de la retroalimentación en el [avance 22](22-jss-retroalimentacion-preinforme-02.md).

## 1. Qué pregunta responde

En C2, el sistema responde a partir de las decisiones que una etapa previa extrae de las reuniones. Si esa
etapa se pierde la mayoría de las decisiones, ninguna etapa posterior puede recuperarlas. La extensión
pregunta: **¿un modelo más capaz arregla ese eslabón?** Para responderlo se reemplazó el modelo local por
seis modelos de pago y se dejó todo lo demás igual: las mismas reuniones, la misma referencia anotada a
mano y la misma forma de medir.

## 2. Cómo se mide

- **Qué se compara.** Cada modelo se compara con la corrida formal, que es la comparación principal, y con
  `qwen3:8b` ejecutado sobre la misma versión del programa que usan los modelos de pago, para que la versión
  no explique las diferencias ([documento 14](14-jss-linea-base-openkos-0-7-3.md)).
- **Precisión, recall y F1.** La **precisión** responde a «¿cuánto de lo que dice el sistema es una decisión
  real?». El **recall** responde a «¿cuántas decisiones reales se encontraron?». El **F1** resume las dos
  en un número. Una decisión extraída cuenta como encontrada cuando su similitud con la de la referencia
  supera un umbral; 0,70 es el criterio principal.
- **La regla, fijada antes de ver datos.** Un modelo **mejora** la extracción solo si se cumplen dos
  condiciones: su recall es mayor que el de la línea base con certeza estadística (el intervalo de la
  diferencia queda entero por encima de cero) y su precisión no cae más de 0,05. Si el intervalo del recall
  incluye el cero, el veredicto es «sin diferencia demostrada».
- **Cómo se decide la certeza.** Se remuestrean las reuniones 10 000 veces para ver cuánto puede variar la
  diferencia por azar. Como se prueban seis modelos, los intervalos son más exigentes que el 95 % habitual
  (99,17 %).

## 3. Los seis modelos lado a lado

Con el criterio principal (umbral 0,70). La corrida formal tiene precisión 0,15, recall 0,31 y F1 0,20, con
una mediana de 307 s por reunión (notebook, sección 2).

| Modelo | Precisión | Recall | F1 | Veredicto frente a la corrida formal | Veredicto frente a la misma versión | Mediana por reunión | Costo de la corrida |
|---|---|---|---|---|---|---|---|
| `gpt-5-mini` (OpenAI) | 0,13 | 0,49 | 0,21 | sin diferencia demostrada | sin diferencia demostrada | 143 s | USD 4,84 |
| `gpt-6-luna` (OpenAI) | 0,24 | 0,61 | 0,35 | **mejora** | **mejora** | 70 s | USD 1,07 |
| `claude-haiku-5-5` (Anthropic) | 0,21 | 0,63 | 0,31 | **mejora** | **mejora** | 111 s | USD 2,17 |
| `claude-sonnet-5-5` (Anthropic) | 0,28 | 0,67 | 0,40 | **mejora** | **mejora** | 101 s | USD 32,77 |
| `gemini-3.8-flash` (Google) | 0,44 | 0,38 | 0,40 | sin diferencia demostrada | sin diferencia demostrada | 67 s | USD 6,28 |
| `gemini-4-argon` (Google) | 0,30 | 0,71 | 0,42 | **mejora** | **mejora** | 195 s | USD 21,22 |

Fuente: notebook 33, secciones 5 y 6. Los tiempos totales de cada corrida (de 2 h 31 min a 7 h 33 min,
frente a 11 h 48 min de la corrida formal) están en los documentos 15 a 17.

### 3.1 Por qué dos modelos no mejoran

- **`gpt-5-mini`.** Encuentra más decisiones (recall +0,18, con el intervalo entero sobre cero), pero la
  precisión baja: el extremo inferior de su intervalo es -0,06, fuera de la tolerancia de -0,05. Por eso la
  regla no lo declara mejora, aunque el recall suba.
- **`gemini-3.8-flash`.** Es el más preciso de los seis (0,44, el triple de la corrida formal), pero
  encuentra pocas decisiones más: su recall sube +0,07 con un intervalo que cruza el 0, de modo que no se
  puede afirmar una diferencia en lo que la regla busca, que es encontrar decisiones que antes se perdían.

### 3.2 Los veredictos con otros umbrales y con la otra línea base

Con el umbral principal los veredictos frente a la corrida formal y frente a la línea base de la misma
versión coinciden en los seis modelos. En las pruebas de sensibilidad (umbrales 0,75 y 0,80), la línea base
de la misma versión da «mejora» en los seis modelos, mientras que la corrida formal deja a `gpt-5-mini`
(con ambos umbrales) y a `gemini-3.8-flash` (con 0,75) sin diferencia demostrada. Cuando las dos
comparaciones difieren, la regla del ADR 0026 manda la de la misma versión; el criterio principal es el
umbral 0,70, donde no difieren.

## 4. Tiempo y costo, y qué se obtiene por cada dólar

- **Todos son más rápidos que el modelo local.** El tiempo por reunión de cada modelo equivale a entre 0,22
  y 0,66 veces el de la corrida formal, con intervalos enteros bajo 1 (notebook, sección 6). La comparación
  no es limpia: el modelo local corre en un computador del proyecto y los de pago, en los servidores de cada
  proveedor.
- **Costo calculado a partir del uso.** Se calcula con los tokens (las unidades en que cada proveedor cobra) que
  informó cada extracción y los precios de lista del 26 de noviembre de 2026. En conjunto suman USD 68,35.
  Antes de cada corrida completa se hizo un piloto de una serie con cada modelo, que sirvió para estimar el
  costo. Con los pilotos, el gasto total es de **USD 70,93**. No se contrastó con los cobros que muestra el
  panel de cada proveedor.

  | Modelo | Piloto | Corrida completa | Total |
  |---|---|---|---|
  | `gpt-5-mini` (OpenAI) | USD 0,17 | USD 4,84 | USD 5,01 |
  | `gpt-6-luna` (OpenAI) | USD 0,04 | USD 1,07 | USD 1,11 |
  | `claude-haiku-5-5` (Anthropic) | USD 0,08 | USD 2,17 | USD 2,25 |
  | `claude-sonnet-5-5` (Anthropic) | USD 1,24 | USD 32,77 | USD 34,01 |
  | `gemini-3.8-flash` (Google) | USD 0,24 | USD 6,28 | USD 6,52 |
  | `gemini-4-argon` (Google) | USD 0,81 | USD 21,22 | USD 22,03 |
  | **Total** | **USD 2,58** | **USD 68,35** | **USD 70,93** |

  Fuente: pilotos en los documentos 15 a 17; corridas completas en el notebook 33, sección 6.
- **El costo no ordena la calidad.**
  - `gpt-6-luna` logra F1 0,35 por USD 1,07 y `claude-haiku-5-5`, F1 0,31 por USD 2,17: la mayor parte de
    la ganancia por un costo bajo.
  - `gemini-4-argon` (F1 0,42, USD 21,22) y `claude-sonnet-5-5` (F1 0,40, USD 32,77) alcanzan la mayor
    calidad, y Sonnet cuesta unas 1,5 veces lo que Argon por un F1 algo menor.
  - `gpt-5-mini` (USD 4,84) y `gemini-3.8-flash` (USD 6,28) cuestan más que `gpt-6-luna` y
    `claude-haiku-5-5` y no demuestran mejora.
- **Qué extrae cada modelo.** Entre 5,4 (`gemini-3.8-flash`) y 23,1 (`gpt-5-mini`) decisiones por reunión.
  Los que extraen muchas pierden precisión; los que extraen pocas, como Flash, son precisos pero encuentran
  menos.

## 5. Efecto de la versión del programa

La corrida formal usó la versión 0.7.0 del programa y los modelos de pago, la 0.7.3. Para saber si la
versión por sí sola cambia algo, se corrió el mismo modelo local en la 0.7.3 sobre las mismas 11 series
(documento 14). La diferencia frente a la corrida formal es de -0,00 en precisión (de -0,02 a +0,01), en
recall (de -0,03 a +0,02) y en F1 (de -0,02 a +0,01): los tres intervalos cruzan el 0, de modo que **no se
demuestra un efecto de la versión** (notebook, sección 3). El resultado de los modelos de pago no se explica
por el cambio de versión.

Antes de esa corrida se hizo una comprobación puntual con la versión 0.7.2 sobre una sola serie. Salió
fuera del rango de las tres corridas formales de esa serie en precisión (0,21 frente a 0,19 a 0,20) y en F1
(0,27 frente a 0,24 a 0,26), y dentro en recall (0,35 frente a 0,32 a 0,35). Al ser una sola corrida, y
medir a la vez un cambio de la versión del programa y del servidor de modelos locales, se tomó como una
señal para agregar la línea base de la misma versión, no como un veredicto. Ese intento y una segunda
corrida incompleta en la 0.7.2 (16 de 33 pares) se conservan solo como evidencia y **no entran en ningún
veredicto**.

## 6. Límites declarados

Estos límites quedaron fijados antes de ver los datos (ADR 0026) y siguen vigentes:

- **Seis modelos, en esta fecha.** El resultado vale para estos seis modelos tal como se sirvieron en noviembre
  de 2026. Los modelos de pago pueden cambiar sin aviso detrás del mismo nombre.
- **Un solo ajuste de razonamiento.** Los seis se usaron con `reasoning_effort = "low"`, igual para todos
  para no favorecer a un laboratorio, pero no es el mejor ajuste de ninguno. Con otro ajuste el resultado
  podría ser distinto.
- **Carácter descriptivo.** Las series de evaluación ya se usaron en la corrida formal y el equipo ya vio sus
  cifras. Por eso ningún resultado de este documento confirma una hipótesis de la tesis: describe lo
  observado.
- **Sin control de azar del proveedor.** A los modelos de pago no se les puede fijar la semilla ni la
  temperatura; las tres repeticiones miden esa variabilidad y los intervalos la incluyen.

## 7. Las respuestas de C2 con cada extractor, frente a C1

La pregunta de fondo no es cuántas decisiones encuentra cada modelo, sino si el sistema **responde mejor**
con ellas. Para medirlo se repitió el Experimento B solo con C2, cambiando únicamente el extractor: las
mismas 99 preguntas, tres repeticiones, el mismo modelo local que responde (`qwen3:8b`) y el mismo juez.
Se hizo una corrida por cada uno de los seis modelos y otra con la línea base local de la misma versión del
programa; las siete respondieron las 297 preguntas sin errores.

**Con qué se compara.** C1 (búsqueda directa sobre el texto) se corrió de nuevo con el servidor de modelos
locales actual, porque el de la corrida formal era de otra versión. La comparación principal es la
diferencia de aciertos entre «C2 con ese extractor» y «C1 actual» en las preguntas de E3, que preguntan por
la evolución de una decisión. Como son seis modelos, el intervalo es más exigente (99,17 %). Es una
comparación descriptiva: las cifras de C1 y C2 de la corrida formal ya se conocían (notebook 33, sección 8).

| Extractor | Recall de la extracción | Aciertos de C2 en E3 | Diferencia con C1 actual en E3 | Veredicto |
|---|---|---|---|---|
| `gpt-5-mini` | 0,49 | 0,19 | -0,24 [-0,50; +0,04] | no se distingue de C1 |
| `gpt-6-luna` | 0,61 | 0,17 | -0,26 [-0,49; -0,03] | **queda bajo C1** |
| `claude-haiku-5-5` | 0,63 | 0,25 | -0,18 [-0,40; +0,04] | no se distingue de C1 |
| `claude-sonnet-5-5` | 0,67 | 0,19 | -0,24 [-0,47; +0,01] | no se distingue de C1 |
| `gemini-3.8-flash` | 0,38 | 0,25 | -0,18 [-0,43; +0,06] | no se distingue de C1 |
| `gemini-4-argon` | 0,71 | 0,38 | -0,06 [-0,33; +0,21] | no se distingue de C1 |
| Línea base local (versión 0.7.3) | 0,31 | 0,19 | -0,24 [-0,51; +0,04] | no se distingue de C1 |

C1 actual acierta 0,43 en E3. Fuente: notebook 33, sección 8; el recall es el de la sección 5 del mismo
notebook.

- **Ningún extractor demuestra que C2 supere a C1.** Las siete diferencias medias son negativas. Solo `gpt-6-luna`
  queda por debajo de C1 con certeza estadística; en los demás, el intervalo es tan ancho (24 preguntas)
  que incluye desde un empate hasta una caída fuerte, de modo que no se puede afirmar ni una cosa ni la
  otra.
- **Más decisiones extraídas no se traducen en más aciertos.** `gemini-4-argon` extrae más del doble que
  la línea base local (recall 0,71 frente a 0,31) y es el único que se acerca a C1 (-0,06), pero con un
  intervalo que sigue cruzando el 0. `claude-sonnet-5-5`, con recall 0,67, acierta 0,19 en E3, lo mismo que la
  línea base local con recall 0,31.
- **Solo `gemini-4-argon` mejora a C2 respecto de la corrida formal.** Frente a C2 formal sube +0,21
  [+0,06; +0,40] y frente a C2 de la línea base local, +0,18 [+0,06; +0,33]. Los otros cinco no se
  distinguen de ninguno de los dos.
- **Cómo responde C2.** En E3 se abstiene en entre el 53 % y el 72 % de las preguntas según el extractor,
  mientras que C1 no se abstiene. Esa abstención es la que limita sus aciertos. Sobre las 99 preguntas, C2
  acierta entre 0,50 (línea base local) y 0,63 (`claude-sonnet-5-5` y `gemini-4-argon`), frente a 0,70 de C1;
  cuatro extractores (`gpt-5-mini`, `gpt-6-luna`, `claude-haiku-5-5` y la línea base local) quedan bajo C1
  en el total y los otros tres no se distinguen.

### 7.1 El efecto del cambio de infraestructura no está demostrado

C1 acertó 0,43 en E3 con el servidor de modelos actual y 0,54 en la corrida formal: 11 puntos menos. Pero el
intervalo de esa diferencia (95 %) va de -0,24 a 0,00, de modo que su extremo superior es **exactamente 0**.
En una primera lectura, el cálculo arrojó un valor de -2×10⁻¹⁸ (ruido numérico) y se leyó como «queda bajo»;
al tratarlo como cero, el veredicto es **no se distingue de C1 formal**. La caída de 11 puntos queda en el
borde de lo demostrable: no se puede afirmar que sea un efecto real de la infraestructura ni descartarlo. En
las demás preguntas (E1 -0,01, E2 +0,04, E4 0,00 y el total -0,02) tampoco se ve un efecto. Por eso las
comparaciones contra la corrida formal (secundarias) se leen con esa cautela: mezclan el extractor con el
cambio de servidor.

### 7.2 Qué significa para la pregunta de la tesis

Con estos extractores, C2 no demuestra una ventaja frente a C1 en la pregunta principal.
La mejora de la extracción (secciones 3 a 5) todavía fue insuficiente para demostrar esa
ventaja en las respuestas. Los intervalos de la sección 7 delimitan la lectura de cada modelo. La estimación de
cuánto tendría que mejorar la extracción para alcanzarlo está en el [avance 21](21-jss-brecha-del-extractor.md).

## 8. Qué mide y qué no mide

Las secciones 1 a 6 miden **solo la extracción**: cuántas decisiones de la referencia encuentra cada modelo y
con qué precisión. La sección 7 mide las respuestas de C2, pero solo con estos extractores, con las
preguntas de evaluación que el equipo ya conocía y con `qwen3:8b` como modelo que responde. La sección 7
muestra que aumentar el recall de extracción todavía fue insuficiente para demostrar una ventaja
de C2 frente a C1 en la pregunta principal. La media del mejor extractor queda por debajo y su
intervalo de diferencia incluye el empate. Esa incertidumbre acompaña la lectura de estas cifras ([avance 21](21-jss-brecha-del-extractor.md)).

## 9. Datos enviados a terceros

Para esta extensión, las transcripciones de AMI (corpus público, licencia CC BY 4.0, sin datos personales
sensibles) se enviaron por primera vez en el proyecto a OpenAI, Anthropic y Google. Las condiciones y su
relación con el requisito de ejecución local están en el
[documento 05](05-jss-aspectos-eticos.md), versión 2.4.

## 10. Lo que sigue

- Decidir, con las respuestas de la sección 7, si algún modelo de pago justifica cambiar el extractor del
  sistema: con estas cifras, ninguno hace que C2 supere a C1.
- Estimar cuánto tendría que mejorar la extracción para que C2 alcance a C1 ([avance 21](21-jss-brecha-del-extractor.md)).
