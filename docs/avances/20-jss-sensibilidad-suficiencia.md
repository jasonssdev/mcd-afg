# Sensibilidad al chequeo de suficiencia: ¿cambia el resultado si se relaja ese paso?

| | |
|---|---|
| **Documento** | 20 — Sensibilidad al chequeo de suficiencia |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 2.1 |
| **Fecha** | 2026-11-30 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-29 | Versión inicial. Compara las respuestas de C2 y C3 con el chequeo de suficiencia activo y apagado, en las mismas condiciones. La verificación humana del juez queda pendiente. | Segunda observación del profesor sobre el preinforme 02 (issue #338; [ADR 0027](../decisions/0027-adr-chequeo-de-suficiencia-como-parametro.md)): el chequeo entró en la metodología como un supuesto y debía tratarse como un parámetro. |
| 1.1 | 2026-11-29 | Se aclara la lectura del efecto de la infraestructura: la caída de C1 en E3 (0,431 frente a 0,542) deja de presentarse como un efecto y pasa a «no demostrada», porque su intervalo del 95 % llega a 0. No cambia ninguna cifra. | El intervalo de esa diferencia, [-0,24; 0,00], tiene el extremo superior exactamente en 0 una vez tratado el ruido numérico del borde (notebook 33, sección 8); la versión 1.0 la leía como un efecto de las condiciones. |
| 1.2 | 2026-11-29 | Se enlaza el avance 22, que reúne la retroalimentación del preinforme 02. No cambia ninguna cifra. | Retroalimentación del profesor sobre el preinforme 02; las respuestas viven en los avances 19 a 22. |
| 2.0 | 2026-11-30 | Los veredictos de la sección 3 pasan a **no concluyentes**: la verificación humana del juez (60 respuestas etiquetadas a ciegas, issue #358, PR #361) dio un acuerdo por debajo del umbral prerregistrado de kappa 0,70 (corrección 0,500; respaldo de la evidencia 0,353; respuestas desactualizadas 0,000). Ninguna cifra de la sección 3 cambia. | Aplicación de la regla del ADR 0027 (punto 6): si el juez no es confiable con estas respuestas, los veredictos se informan igual pero marcados como no concluyentes. Los desacuerdos no se adjudicaron; las etiquetas humanas se mantienen. |
| 2.1 | 2026-11-30 | Se explicita desde el resumen que los cambios principales son estimaciones del juez sobre E1 a E3 y conservan una lectura no concluyente. | Facilitar su traslado al guion y al bloque ético con la misma cautela de la verificación humana. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento usa respuestas de las series de **evaluación** ya generadas en
> las corridas de esta semana. No muestra frases de decisión, preguntas ni respuestas, solo
> cifras agregadas
> ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)). Cada cifra remite al
> [notebook 40](../../notebooks/40-jss-sensibilidad-suficiencia.ipynb), que es el análisis que
> la respalda.

> **Revisión posterior al preinforme 02.** Esta es la respuesta a la segunda observación; el conjunto está en el [avance 22](22-jss-retroalimentacion-preinforme-02.md).

## En una página

- **La pregunta.** Antes de responder, el sistema revisa si el material recuperado alcanza
  para contestar. Si no alcanza, se abstiene. Ese chequeo se había dado por bueno sin medirlo.
  La pregunta es qué pasa con las respuestas de C2 (memoria construida por extracción
  automática) y C3 (memoria con las decisiones de la referencia) cuando se apaga.
- **Qué se hizo.** Se corrieron C2 y C3 con el chequeo activo («estricto») y apagado
  («relajado»), sobre la misma extracción, la misma infraestructura y las mismas 99 preguntas,
  con tres repeticiones cada una (notebook 40, sección 2).
- **Resultado en C2, no concluyente.** En las 74 preguntas de E1 a E3, según el juez,
  apagar el chequeo sube la proporción de respuestas correctas en 18,0
  puntos (intervalo de +9,0 a +27,9), pero también sube en 34,7 puntos las respuestas sin
  respaldo (de +23,9 a +46,4). El veredicto de la regla fijada de antemano es: **cambia
  abstenciones por respuestas sin respaldo** (notebook 40, sección 3).
- **Resultado en C3, no concluyente.** En el mismo conjunto y según el juez,
  la corrección sube 6,3 puntos (de +1,4 a +12,6) y las respuestas sin
  respaldo suben 7,7 puntos (de 0,0 a +16,7). El veredicto es **mejora**, pero es
  **frágil**: el límite inferior de las respuestas sin respaldo cae exactamente en 0, que es
  el borde de la regla (notebook 40, sección 3).
- **Efecto de la infraestructura.** C1 con la infraestructura actual acierta 11,1 puntos menos
  en E3 que en la corrida formal (0,431 frente a 0,542), pero esa caída **no está demostrada**:
  el intervalo del 95 % de la diferencia va de -0,236 a 0,000 y llega justo al borde de cero
  (notebook 33, sección 8). No depende del chequeo (notebook 40, sección 3).
- **Verificación humana del juez.** Un integrante del equipo etiquetó a ciegas 60 respuestas
  que el chequeo apagado desbloqueó. El acuerdo con el juez automático **no alcanza el umbral
  de 0,70** fijado de antemano: 0,500 en corrección y 0,353 en respaldo de la evidencia. Por la
  regla prerregistrada, los veredictos de arriba se informan sin cambios pero quedan
  **no concluyentes** (sección 4).
- **Qué falta.** Nada de esta verificación: queda cerrada. Los veredictos siguen siendo
  descriptivos y no concluyentes; la medición de referencia sigue siendo la corrida formal con
  el chequeo activo.

## 1. Qué pregunta responde y por qué importa

El profesor observó que el chequeo de suficiencia entró en la metodología como un supuesto.
Si el chequeo es demasiado exigente, C2 y C3 se abstienen de preguntas que sí podrían
contestar, y eso las castiga frente a C1. Si apagarlo solo cambia abstenciones por
respuestas sin respaldo, el chequeo está cumpliendo su función y los resultados formales no
dependen de un artefacto.

Por eso el ADR 0027 fijó, antes de ver ninguna respuesta con el chequeo apagado, una regla
de lectura con cuatro veredictos posibles:

| Veredicto | Cuándo |
|---|---|
| **mejora** | la corrección sube de forma demostrada y no queda demostrado que suban las respuestas sin respaldo |
| **cambia abstenciones por respuestas sin respaldo** | la corrección sube de forma demostrada y las respuestas sin respaldo también suben de forma demostrada |
| **empeora** | la corrección baja de forma demostrada |
| **sin diferencia demostrada** | cualquier otro caso |

## 2. Qué se hizo

- **Mismas condiciones.** Las cuatro corridas (C2 y C3, con el chequeo activo y apagado) usan
  la misma extracción formal, la misma infraestructura y el mismo banco de preguntas. Las 297
  respuestas de cada una están completas y sin errores, y todas pasaron por el juez
  automático (notebook 40, sección 2).
- **Tres repeticiones.** Cada pregunta se responde tres veces; se usa el promedio por
  pregunta.
- **La medida.** Se comparan las preguntas de los estratos E1, E2 y E3 juntas (74 preguntas).
  E4, donde abstenerse es lo correcto, se mira aparte. La diferencia se calcula pregunta a
  pregunta y su incertidumbre se estima con 10.000 remuestreos, con un intervalo del 97,5 %
  (el 95 % habitual, corregido por comparar dos condiciones a la vez).
- **Una corrida más de C1.** Se corrió C1 con la infraestructura actual para tener una
  referencia en las mismas condiciones.

## 3. Resultados

Las cifras de esta sección son estimaciones del juez automático. Sus veredictos tienen
carácter **no concluyente** por la verificación humana de la sección 4. La comparación
principal reúne 74 preguntas de E1 a E3, promediadas sobre tres repeticiones.

### 3.1 Resultado principal: apagado menos activo, en E1 a E3

| Condición | Diferencia en corrección | Diferencia en respuestas sin respaldo | Veredicto |
|---|---|---|---|
| C2 | +0,180 (de +0,090 a +0,279) | +0,347 (de +0,239 a +0,464) | cambia abstenciones por respuestas sin respaldo |
| C3 | +0,063 (de +0,014 a +0,126) | +0,077 (de 0,000 a +0,167) | mejora, con una cautela |

Fuente: notebook 40, sección 3.

En números absolutos (notebook 40, sección 4, E1 a E3):

- **C2.** Con el chequeo activo acierta el 32,9 % y se abstiene en el 52,3 % de las
  preguntas. Apagado acierta el 50,9 % y deja de abstenerse, pero el 51,4 % de sus
  respuestas queda sin respaldo (frente al 16,7 %).
- **C3.** Con el chequeo activo acierta el 75,7 % y se abstiene en el 15,3 %. Apagado acierta
  el 82,0 % y no se abstiene, con el 26,6 % de respuestas sin respaldo (frente al 18,9 %).
- **E4 (preguntas sin respuesta).** Con el chequeo activo, C2 y C3 aciertan siempre porque se
  abstienen. Apagado, bajan a 81,3 % y 78,7 %: responden preguntas que no tienen respuesta
  (notebook 40, sección 4).

### 3.2 La cautela sobre C3

En C3 el límite inferior de la diferencia de respuestas sin respaldo es **exactamente 0**.
Se verificó recalculándolo con números enteros. La primera suma con decimales dio un valor
minúsculo mayor que cero (7,5 × 10⁻¹⁹), un residuo de redondeo, y con él la regla habría
leído «cambia abstenciones por respuestas sin respaldo». Se corrigió el cálculo para tratar
como cero los valores indistinguibles de cero.

Con esa corrección la regla da «mejora», pero la regla pide un límite inferior menor o igual
que cero y el de C3 cae justo en ese borde. **La mejora de C3 es una lectura frágil, no un
hallazgo firme**: una sola pregunta más con una respuesta sin respaldo bastaría para cambiar
el veredicto. C2 no está en ese borde (notebook 40, sección 3).

### 3.3 El efecto de la infraestructura

- **C1.** En la infraestructura actual, C1 acierta 0,431 en E3 frente a 0,542 de la corrida
  formal: **11,1 puntos menos**. En E1 (−1,3 puntos) y E2 (+4,0) la diferencia es pequeña, y
  en E4 es nula (notebook 40, sección 3). El intervalo del 95 % de la diferencia en E3 es de
  −0,236 a 0,000: su extremo superior es exactamente 0, de modo que la comparación da «no se
  distingue de C1 formal» y la caída **no queda demostrada**. Está en el borde de lo
  demostrable (notebook 33, sección 8).
- **C2 y C3 con el chequeo activo.** Frente a sus pares de la corrida formal, el efecto en
  E1 a E3 es pequeño y no se demuestra: +1,4 puntos en C2 (de −3,2 a +5,9) y +2,7 en C3
  (de −0,5 a +6,8) (notebook 40, sección 5).

Esto importa para leer los resultados con cautela: una parte de las diferencias entre C1 y las
demás condiciones en E3 podría deberse a que C1 bajó con la infraestructura nueva, pero los datos
no permiten afirmarlo ni descartarlo. Por eso las comparaciones se hacen, siempre que se puede,
con C1 de la misma infraestructura.

### 3.4 Frente a C1, en las mismas condiciones

Con el chequeo apagado y la infraestructura actual (notebook 40, sección 5, E1 a E3):

- **C2** no se distingue de C1 en corrección (−0,099, de −0,225 a +0,027).
- **C3** supera a C1 en corrección (+0,212, de +0,099 a +0,320) y tiene menos respuestas sin
  respaldo (−0,243, de −0,374 a −0,108).

### 3.5 Una cifra del ADR que se reprodujo

El ADR 0027 afirma que el juez marca como «con respaldo» 102 de las 149 abstenciones de C2 y
C3 fuera de E4. Se recalculó sobre la corrida formal y coincide (68,5 %). Por eso las
respuestas con respaldo sobre el total no se usan en la regla: bajan por construcción al
apagar el chequeo (notebook 40, sección 6).

## 4. Verificación humana del juez: resultado

El juez automático decide qué respuestas son correctas y cuáles tienen respaldo. Las
respuestas que el chequeo apagado desbloqueó son justo las que el juez no había visto en
las corridas formales, así que había que comprobar que siguiera siendo confiable con ellas.

Un integrante del equipo etiquetó a ciegas una muestra de **60 respuestas**, estratificada por
estrato, sin ver qué decidió el juez ni de qué condición venía cada una (issue #358; datos
incorporados en el PR #361). Se midió el acuerdo con el método del ADR 0012 y el umbral
fijado de antemano es un kappa de **0,70** (notebook 40, sección 7):

| Medida | Coinciden | Acuerdo | «Sí» del juez | «Sí» humano | Kappa | Umbral 0,70 |
|---|---|---|---|---|---|---|
| Corrección | 51 de 60 | 85 % | 75 % | 90 % | 0,500 | no se alcanza |
| Respaldo de la evidencia | 49 de 60 | 81,7 % | 75 % | 93,3 % | 0,353 | no se alcanza |
| Respuestas desactualizadas (5 respuestas de E3) | 4 de 5 | 80 % | 0 % | 20 % | 0,000 | no se alcanza |

**Consecuencia, por la regla prerregistrada (ADR 0027, punto 6).** El juez no es confiable
con estas respuestas, de modo que los veredictos de la sección 3 se mantienen **sin ningún
cambio de cifra, pero marcados como no concluyentes**: el de C2 («cambia abstenciones por
respuestas sin respaldo») y el de C3 («mejora», ya frágil). El equipo decidió **no adjudicar**
los desacuerdos: las etiquetas humanas se mantienen, como prescribe la metodología.

**Nota descriptiva sobre dónde están los desacuerdos.** Los 9 desacuerdos en corrección están
todos en E4 (5 de C2 y 4 de C3): el juez marcó la respuesta como incorrecta y la persona como
correcta, un patrón propio de las abstenciones. En las 10 respuestas de E1 a E3, que son el
conjunto de la lectura principal, el juez y la persona coinciden en las 10. Esto es solo una
descripción: no sustituye la regla ni permite levantar la marca de no concluyente, y con tan
pocas respuestas por estrato no basta para decir que el juez sea confiable en E1 a E3. Como la
mayoría de las respuestas son «sí», unos pocos desacuerdos pesan mucho en el kappa.

**Contraste con la corrida formal.** En la corrida formal (issue #292) el juez sí alcanzó el
umbral en corrección. Con las respuestas que el chequeo apagado desbloqueó, no.

## 5. Qué significa y sus límites

- **Para la tesis.** Las estimaciones del juez sugieren un intercambio entre
  abstención y respuestas sin respaldo al apagar el chequeo en C2. En C3 el efecto estimado
  es menor y su lectura es frágil. Ambas lecturas quedan **no concluyentes** por la
  verificación humana del juez. Los resultados formales con el chequeo activo
  siguen siendo la medición de referencia.
- **Límites.**
  - **Posterior al preinforme.** Las series de evaluación ya se habían usado, así que estas
    cifras describen el efecto del paso y no confirman una hipótesis de la tesis.
  - **Misma extracción.** Nada se vuelve a extraer: se mide solo la sensibilidad al chequeo.
  - **Veredictos no concluyentes.** El juez no alcanzó el umbral de 0,70 con estas respuestas
    (sección 4), así que ninguno de los veredictos de la sección 3 es concluyente.
  - **Tiempos.** Apagar el paso ahorra una llamada a un modelo, así que la baja en
    segundos por respuesta no es una mejora del sistema.
  - **Pocas preguntas por estrato.** Los intervalos por estrato son anchos; decide la
    lectura de E1 a E3 juntos.
  - **Solo se publican agregados.**
- **Lo que sigue.** Cierra la tarea del issue #338. Cualquier nueva lectura del efecto del
  chequeo requeriría otro juez o una evaluación humana de más respuestas. La estimación de la brecha del extractor con
  el chequeo apagado está en el [notebook 39](../../notebooks/39-jss-brecha-del-extractor.ipynb)
  (sección 7).
