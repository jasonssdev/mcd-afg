# Brecha del extractor: ¿cuánto debería mejorar la extracción para que C2 alcance a C1?

| | |
|---|---|
| **Documento** | 21 — Brecha del extractor |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.3 |
| **Fecha** | 2026-11-30 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-29 | Versión inicial. Estima qué recall de extracción necesitaría C2 para igualar la corrección de C1, sitúa ahí a los seis modelos de pago y la línea base local, y lo contrasta con las respuestas reales de C2 con cada extractor. | Tercera observación del profesor sobre el preinforme 02 (issue #340): C2 responde peor que C1 y faltaba decir cuánto tendría que mejorar la extracción para cerrar esa distancia. |
| 1.1 | 2026-11-29 | Se enlaza el avance 22, que reúne la retroalimentación del preinforme 02. No cambia ninguna cifra. | Retroalimentación del profesor sobre el preinforme 02; las respuestas viven en los avances 19 a 22. |
| 1.2 | 2026-11-30 | En la lectura del umbral relajado se aclara que el veredicto de C2 con el chequeo apagado es no concluyente. No cambia ninguna cifra. | El avance 20 pasó a la versión 2.0: el juez no alcanzó el acuerdo mínimo con la verificación humana (issue #358), y la regla prerregistrada marca esos veredictos como no concluyentes. |
| 1.3 | 2026-11-30 | Propuesta de precisiones sobre el supuesto lineal, la comparación con C1 y el alcance no concluyente del chequeo relajado. | Separar la proyección exploratoria de las respuestas observadas y de la inferencia estadística al presentar el análisis. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento usa solo resultados que ya existían: la corrida formal del
> Experimento B, las corridas de C2 y C3 con el chequeo de suficiencia
> ([avance 20](20-jss-sensibilidad-suficiencia.md)), la extracción de los seis modelos de pago
> ([avance 18](18-jss-extension-modelos-de-pago.md)) y las respuestas de C2 con cada extractor.
> No hace corridas nuevas. Las series son de **evaluación**: se muestran identificadores y cifras
> agregadas, nunca frases de decisión ni contenido de transcripciones
> ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)). Cada cifra remite al
> [notebook 39](../../notebooks/39-jss-brecha-del-extractor.ipynb), que es el análisis que la
> respalda. Es un resultado **descriptivo y no prerregistrado**: el método se fijó después de
> conocer los resultados formales, de modo que da un orden de magnitud con su incertidumbre y no
> contrasta ninguna hipótesis.

> **Revisión posterior al preinforme 02.** Esta es la respuesta a la tercera observación; el conjunto está en el [avance 22](22-jss-retroalimentacion-preinforme-02.md).

## En una página

- **La pregunta.** En el Experimento B, C2 (el sistema que responde con las decisiones que extrae
  de las reuniones) responde peor que C1 (búsqueda directa sobre el texto). El profesor preguntó
  cuánto tendría que mejorar la extracción para que C2 alcanzara a C1.
- **La proyección lineal.** En el tipo de pregunta principal (E3, la evolución de una decisión),
  la recta entre C2 y C3 formales estima un recall de **0,79**, con un intervalo de 0,52 a
  0,96, frente al **0,31** formal (notebook 39, sección 3). La estimación depende de ese
  supuesto y orienta el orden de magnitud de una mejora. Leyendo juntas las preguntas de E1 a E3 el valor sube a 0,84 (de 0,66 a 0,98;
  sección 4 del notebook).
- **Es un escenario optimista.** C3 aporta conjuntamente decisiones correctas y sus enlaces
  de referencia. Tratarlo como el extremo de recall 1 simplifica esa intervención. La recta
  de dos puntos y el recall global fijo permiten una proyección exploratoria, con
  incertidumbre condicionada a esos supuestos.
- **Frente a la estimación puntual.** El mejor recall es 0,71 (`gemini-4-argon`), por debajo de
  0,79. Cuatro de los siete extractores (seis modelos y la línea base local) caen dentro del
  intervalo, que es ancho: con estos datos no se puede descartar que alcancen, pero tampoco
  se puede afirmar (notebook 39, sección 6).
- **Qué muestran las respuestas reales.** Ningún extractor demuestra una ventaja frente a C1.
  Las medias de C2 van de 0,17 a 0,38 en E3, frente a 0,43 de C1 en la misma infraestructura.
  Solo un extractor queda estadísticamente por debajo y los demás intervalos incluyen el empate.
  En cinco de los siete la corrección queda de 0,10 a 0,26 por debajo de lo que predice la recta:
  subir el recall rinde menos de lo que supone la estimación (notebook 39, sección 8).
- **Con el chequeo de suficiencia.** Las estimaciones del juez con el paso apagado sitúan E3
  como ya alcanzado y E1 a E3 en 0,53 (notebook 39, sección 7). Esa lectura permanece
  **no concluyente** por la verificación humana del avance 20. El aumento de respuestas
  es parte de la intervención evaluada.

## 1. Qué pregunta responde y por qué importa

El Experimento B comparó tres condiciones de respuesta: C1 busca directamente en el texto de las
reuniones, C2 responde con las decisiones que extrae un sistema automático y C3 responde con las
decisiones de la referencia, anotadas a mano. C2 quedó por debajo de C1. El
[avance 18](18-jss-extension-modelos-de-pago.md) muestra que la extracción es el eslabón más débil
de C2: encuentra menos de un tercio de las decisiones de la referencia.

La tercera observación del profesor pide dar una cifra a esa idea: ¿cuánto más tendría que
encontrar la extracción para que C2 respondiera tan bien como C1? Sin esa cifra, «la extracción
es débil» no dice si el problema se arregla con un modelo algo mejor o si exige otra cosa.

## 2. Cómo se estima

- **Dos puntos conocidos.** C2 formal tiene un recall de extracción de 0,308 y una corrección
  medida. La proyección asigna recall 1 a C3, que incorpora las decisiones y relaciones humanas,
  y usa su corrección medida como segundo punto.
  La corrección es la proporción de preguntas que el juez da por correctas, promediada sobre las
  tres repeticiones (notebook 39, sección 2).
- **Una recta entre ambos.** Se supone que la corrección sube de forma proporcional al recall y se
  busca el recall en que la recta alcanza la corrección de C1. Si C3 no supera a C1, el umbral
  es inalcanzable incluso con extracción perfecta; si C2 ya iguala a C1, ya está alcanzado.
- **La incertidumbre.** Se remuestrean las mismas preguntas 10 000 veces y se recalcula el umbral en
  cada una, con un intervalo del 95 %. Se informa aparte el porcentaje de remuestreos en que el
  umbral es inalcanzable. El recall de la extracción se trata como un valor fijo.
- **Dónde.** El estrato principal es E3 (24 preguntas). La lectura agrupada es E1 a E3 (74
  preguntas); E4, las preguntas sin respuesta, queda fuera como en el análisis del Experimento B.

## 3. Resultado principal

| Estrato | Preguntas | C1 | C2 (recall 0,308) | C3 (recall 1) | Recall necesario | Intervalo del 95 % | Umbral inalcanzable en los remuestreos |
|---|---|---|---|---|---|---|---|
| E3 (principal) | 24 | 0,542 | 0,167 | 0,708 | **0,787** | de 0,52 a 0,96 | 2,0 % |
| E1 a E3 | 74 | 0,635 | 0,315 | 0,730 | **0,842** | de 0,66 a 0,98 | 6,3 % |

Fuente: notebook 39, secciones 2 a 4. Las correcciones son las de la corrida formal, con la
infraestructura de entonces.

- **Lectura.** Para igualar a C1, C2 tendría que encontrar casi 8 de cada 10 decisiones de la
  referencia en E3, y 8,4 de cada 10 al mirar los tres estratos juntos. Hoy encuentra 3 de cada 10.
- **El intervalo es ancho** (24 preguntas en E3). Su extremo inferior, 0,52, es ya una mejora grande de
  la extracción; el superior, 0,96, está cerca de la perfección.
- **Casi nunca es inalcanzable.** En el 2,0 % de los remuestreos de E3 (el 6,3 % en E1 a E3), C3 no
  supera a C1, y entonces ninguna extracción alcanzaría a C1. El intervalo resume los remuestreos en
  que el umbral existe.

## 4. Variación entre series

El mismo cálculo por serie, con el recall de la extracción de esa serie, da cifras solo descriptivas
porque cada serie tiene pocas preguntas (notebook 39, sección 5).

- **E3.** Cuatro de las nueve series tienen umbral definido, y va de 0,51 a 0,84 (mediana 0,78).
- **E1 a E3.** Cinco de las once series tienen umbral definido, y va de 0,61 a 0,87 (mediana 0,76).
- **Las demás series** no tienen umbral: en unas C3 no supera a C1 (inalcanzable) y en otras C2 ya
  iguala a C1.

La conclusión no depende de una serie: donde el umbral existe, queda siempre por encima de 0,5.

## 5. Dónde quedan los modelos de pago

Se sitúa el recall de extracción de cada extractor (el criterio principal, similitud de 0,70) frente al
intervalo de E3.

| Extractor | Recall | Frente al intervalo de E3 (0,52 a 0,96) | Frente a la estimación puntual (0,787) |
|---|---|---|---|
| `gpt-5-mini` | 0,49 | por debajo | por debajo |
| `gpt-6-luna` | 0,61 | dentro | por debajo |
| `claude-haiku-5-5` | 0,63 | dentro | por debajo |
| `claude-sonnet-5-5` | 0,67 | dentro | por debajo |
| `gemini-3.8-flash` | 0,38 | por debajo | por debajo |
| `gemini-4-argon` | 0,71 | dentro | por debajo |
| Línea base local (versión 0.7.3) | 0,31 | por debajo | por debajo |

Fuente: notebook 39, sección 6.

- **Ninguno supera la estimación puntual.** El más alto, `gemini-4-argon`, queda en 0,71 frente a
  0,79.
- **«Dentro» no significa que alcance.** Cuatro extractores caen en el intervalo de E3, que es ancho. Con
  estos datos no se puede descartar que alcancen a C1, y tampoco afirmarlo.
- **Leyendo E1 a E3,** solo `claude-sonnet-5-5` y `gemini-4-argon` caen dentro del intervalo (de 0,66 a
  0,98); los demás quedan por debajo.

## 6. Qué muestran las respuestas reales

Las estimaciones anteriores son una recta. Después se corrió C2 de verdad con cada extractor
([avance 18](18-jss-extension-modelos-de-pago.md), sección 7), y se pueden contrastar con lo que la
recta predice (notebook 39, sección 8). La referencia es C1 con la infraestructura actual, que acierta
0,431 en E3.

| Extractor | Recall | Corrección predicha por la recta | Corrección observada | Observada menos predicha | Observada menos C1 actual |
|---|---|---|---|---|---|
| `gpt-5-mini` | 0,492 | 0,310 | 0,194 | -0,116 | -0,236 |
| `gpt-6-luna` | 0,608 | 0,401 | 0,167 | -0,235 | -0,264 |
| `claude-haiku-5-5` | 0,631 | 0,419 | 0,250 | -0,169 | -0,181 |
| `claude-sonnet-5-5` | 0,673 | 0,452 | 0,194 | -0,258 | -0,236 |
| `gemini-3.8-flash` | 0,375 | 0,219 | 0,250 | +0,031 | -0,181 |
| `gemini-4-argon` | 0,705 | 0,477 | 0,375 | -0,102 | -0,056 |
| Línea base local (versión 0.7.3) | 0,306 | 0,165 | 0,194 | +0,030 | -0,236 |

- **Ningún extractor demuestra una ventaja frente a C1.** Las medias observadas van de
  0,17 a 0,38, por debajo de 0,43.
  Solo `gpt-6-luna` queda bajo C1 con certeza estadística; en los demás, el intervalo es tan ancho que
  incluye el empate (avance 18, sección 7).
- **La recta es optimista.** En cinco de los siete extractores, la corrección real queda de 0,10 a
  0,26 por debajo de la predicha. En los otros dos (`gemini-3.8-flash` y la línea base local) queda
  apenas por encima (+0,03).
- **El mejor caso.** `gemini-4-argon` tiene un recall (0,71) por encima del umbral que da la
  infraestructura actual con el chequeo activo (0,635, sección 7 de este documento), pero su
  corrección real (0,38) sigue bajo la de C1 (0,43). Haber superado el umbral estimado no bastó.

## 7. Con el chequeo de suficiencia relajado y estricto

El [avance 20](20-jss-sensibilidad-suficiencia.md) trata el chequeo de suficiencia como un parámetro.
Repetir la estimación con C1 de la infraestructura actual y con las corridas de C2 y C3 con el chequeo
activo (estricto) y apagado (relajado) da (notebook 39, sección 7):

| Chequeo | Estrato | C1 | C2 | C3 | Recall necesario | Intervalo del 95 % |
|---|---|---|---|---|---|---|
| Estricto | E3 | 0,431 | 0,194 | 0,694 | 0,635 | de 0,39 a 0,86 |
| Estricto | E1 a E3 | 0,608 | 0,329 | 0,757 | 0,760 | de 0,60 a 0,93 |
| Relajado | E3 | 0,431 | 0,472 | 0,750 | ya alcanzado | de 0,31 a 0,69 |
| Relajado | E1 a E3 | 0,608 | 0,509 | 0,820 | 0,529 | de 0,34 a 0,76 |

- **Estricto.** La estimación se parece a la de la corrida formal: 0,635 en E3 y 0,760 en E1 a E3.
- **Relajado.** El umbral de E3 queda ya alcanzado y el de E1 a E3 baja a 0,53. No equivale a una mejor
  extracción: C2 acierta más porque responde más, a costa de más respuestas sin respaldo, y ese
  veredicto es no concluyente porque el juez no pasó la verificación humana (avance 20, versión 2.0).
- **La infraestructura.** C1 acierta menos en E3 con la infraestructura actual (0,431 frente a 0,542),
  pero esa caída **no está demostrada**: su intervalo del 95 % llega a 0 (avance 20, sección 3.3). Por eso
  no se puede decir cuánto del umbral relajado se debe al cambio de infraestructura.

## 8. Qué significa y sus límites

- **Respuesta a la pregunta del profesor.** Bajo el supuesto lineal, el recall proyectado para
  igualar a C1 formal en E3 es 0,79 (de 0,52 a 0,96). El mejor recall observado, 0,71,
  queda bajo la estimación puntual y dentro del intervalo. En la comparación de respuestas
  con C1 de la infraestructura actual, ningún extractor demuestra una ventaja.
- **Relación entre recall y respuestas.** La extracción mejora con modelos más capaces
  (avance 18). Con el mejor de ellos, la diferencia media de C2 frente a C1 es -0,06 y su
  intervalo incluye el empate. El diagnóstico podría considerar también las etapas posteriores, porque se abstiene entre el 53 % y el 72 % de las preguntas de E3
  según el extractor, mientras que C1 no se abstiene (notebook 33, sección 8).
- **Límites.**
  - **No prerregistrado.** El método se fijó después de conocer los resultados formales.
  - **Escenario optimista.** La proyección asigna recall y precisión perfectos a C3 y usa
    sus enlaces humanos. Este extremo mejora varias propiedades a la vez. El valor
    proyectado depende del supuesto lineal y requiere contraste con respuestas observadas.
  - **Recta de dos puntos.** Supone una relación proporcional entre recall y corrección que solo se puede
    contrastar con las respuestas reales, y estas la contradicen en cinco de siete extractores.
  - **Recall fijo y pocas preguntas.** El recall se trata sin incertidumbre; E3 tiene 24 preguntas y
    las cifras por serie son indicativas.
  - **Descriptivo.** Las series de evaluación ya se habían usado: nada de esto confirma una hipótesis.
  - **Solo se publican agregados.**
- **Lo que sigue.** Incorporar la proyección y su contraste con las respuestas al informe.
  Las pruebas realizadas todavía no demuestran una ventaja de C2 frente a C1 en E3.
