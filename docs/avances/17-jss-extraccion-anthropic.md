# Extracción con modelos de Anthropic

| | |
|---|---|
| **Documento** | 17 — Extracción con modelos de Anthropic |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.0 |
| **Fecha** | 2026-11-28 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-28 | Versión inicial. Resultado de las corridas de los dos modelos de Anthropic (`claude-haiku-5-5` y `claude-sonnet-5-5`) como extractor de C2, frente a la corrida formal y a la línea base de OpenKOS 0.7.3. | Las corridas completas de Anthropic terminaron y ningún documento registraba su resultado. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento reporta solo la parte de Anthropic de la extensión del Experimento A
> con modelos de pago ([ADR 0026](../decisions/0026-adr-extension-extractor-con-modelos-hosted.md)).
> Los resultados de los otros laboratorios tienen su propio documento, y uno general cierra la
> extensión. No presenta cifras del Experimento B. Las series son de **evaluación**: se muestran
> identificadores y cifras agregadas, nunca frases de decisión ni contenido de transcripciones
> ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)). Cada cifra remite al
> [notebook 37](../../notebooks/37-jss-extraccion-anthropic.ipynb), que es el análisis que la
> respalda. Es un resultado **descriptivo**: las series de evaluación ya se usaron en la corrida
> formal, de modo que nada de lo que sigue confirma una hipótesis de la tesis.

## En una página

- **Qué se hizo.** Se reemplazó el modelo pequeño que extrae las decisiones (`qwen3:8b`, que corre
  en el computador del proyecto) por dos modelos de pago de Anthropic, y se repitió la extracción
  sobre las mismas 11 series de evaluación, 3 veces cada una. El modelo pequeño de Anthropic es
  `claude-haiku-5-5` y el grande, `claude-sonnet-5-5`.
- **Resultado del modelo grande.** Encuentra el **67,3 %** de las decisiones de la referencia, frente
  al 30,8 % de la corrida formal (recall 0,673 frente a 0,308), y además es más preciso: el 28,5 % de
  lo que extrae coincide con la referencia (precisión 0,285, frente a 0,149). Por la regla fijada de
  antemano, **mejora** la extracción.
- **Resultado del modelo pequeño.** Encuentra el **63,1 %** de las decisiones de la referencia (recall
  0,631, frente a 0,308) y su precisión también sube (0,208, frente a 0,149), sin riesgo de caída
  mayor que la tolerada. Por la regla, el veredicto es **mejora**. Anthropic es el único laboratorio
  en que los dos modelos cumplen la regla.
- **Costo y tiempo.** El modelo pequeño costó **USD 2,17** y tardó 3 h 56 min en las 33 corridas; el
  grande costó **USD 32,77** y tardó 3 h 33 min. La corrida formal, local, tardó 11 h 48 min y no
  tiene costo de uso. El modelo grande agrega precisión y F1 sobre el pequeño, pero cuesta unas 15
  veces más.
- **Qué significa para la tesis.** Un extractor más fuerte de Anthropic **sí encuentra muchas más
  decisiones**, incluso el modelo pequeño y barato, lo que refuerza que el extractor era el eslabón
  débil. Pero este documento mide solo la extracción, no si las respuestas de C2 mejoran con ella:
  eso se mide aparte.

## 1. Qué pregunta responde y por qué importa

En C2, el sistema responde a partir de las decisiones que una etapa previa extrae de las reuniones.
Esa etapa es el **eslabón más débil**: con el modelo local pequeño de la corrida formal, encuentra
menos de un tercio de las decisiones que el equipo anotó a mano. Si el extractor se pierde la
mayoría de las decisiones, ninguna etapa posterior puede recuperarlas.

La extensión del Experimento A (ADR 0026) pregunta: **¿un extractor más capaz arregla ese
eslabón?** Para responderlo se prueban seis modelos de pago, dos de cada uno de tres laboratorios
(OpenAI, Anthropic y Google). Este documento cubre los dos de Anthropic, el tercer y último laboratorio
en terminar.

## 2. Cómo se mide

- **Qué se compara.** Cada modelo de Anthropic se compara con la corrida formal (la comparación
  principal) y con `qwen3:8b` ejecutado sobre la misma versión del programa que usan los modelos de
  pago, para que la versión no explique las diferencias ([documento 14](14-jss-linea-base-openkos-0-7-3.md)).
  Los dos resultados coinciden en los veredictos.
- **Precisión, recall y F1.** La **precisión** es la parte de lo extraído que está en la
  referencia: responde a «¿cuánto de lo que dice el sistema es una decisión real?». El **recall** es
  la parte de la referencia que el sistema encontró: responde a «¿cuántas decisiones reales se
  perdieron?». El **F1** resume las dos en un número. Una decisión extraída cuenta como encontrada
  cuando su similitud con la de la referencia supera un umbral (0,70 es el criterio; 0,75 y 0,80 son
  pruebas de sensibilidad).
- **La regla, fijada antes de ver datos.** Un modelo **mejora** la extracción solo si se cumplen
  dos condiciones a la vez: (1) su recall es mayor que el de la línea base **con certeza
  estadística**, es decir, el intervalo de la diferencia queda entero por encima de cero, y (2) su
  precisión no cae más de 0,05 respecto de la línea base. Si el intervalo del recall incluye el
  cero, el veredicto es «sin diferencia demostrada», aunque otras cifras suban. Por eso la regla
  pide una ganancia **demostrada de recall**: lo que busca la extensión es encontrar decisiones que
  antes se perdían.
- **Cómo se decide la certeza.** Para cada reunión se compara cuántas decisiones encuentra cada
  sistema y se remuestrea 10 000 veces para ver cuánto puede variar la diferencia por azar. Como se
  prueban seis modelos, los intervalos son más exigentes que el 95 % habitual (99,17 %).

## 3. Resultados

### 3.1 Las corridas terminaron completas

Los dos modelos terminaron las 33 repeticiones (11 series por 3), sobre 44 reuniones: 132 de 132
extracciones completas en cada uno y ninguna reunión con marca de fallo de la extracción. Antes se
hizo un piloto de una serie con cada modelo (USD 0,08 el pequeño y USD 1,24 el grande), que salió
bien y sirvió para estimar el costo.

### 3.2 Calidad de la extracción

Con el criterio principal (umbral 0,70), cada cifra y su diferencia con la corrida formal:

| Medida | Corrida formal | Claude Haiku 5.5 | Diferencia (Haiku) | Claude Sonnet 5.5 | Diferencia (Sonnet) |
|---|---|---|---|---|---|
| Precisión | 0,149 | 0,208 | +0,059 (de +0,021 a +0,096) | 0,285 | +0,136 (de +0,095 a +0,179) |
| Recall | 0,308 | 0,631 | +0,323 (de +0,224 a +0,427) | 0,673 | +0,365 (de +0,261 a +0,467) |
| F1 | 0,201 | 0,313 | +0,112 (de +0,058 a +0,166) | 0,400 | +0,200 (de +0,142 a +0,257) |
| Veredicto | | | **mejora** | | **mejora** |

- **Claude Sonnet 5.5.** Su recall sube 0,365 con un intervalo entero por encima de cero, y su
  precisión también sube con un intervalo entero por encima de cero, de modo que cumple las dos
  condiciones. El veredicto es **mejora** con los tres umbrales (0,70, 0,75 y 0,80).
- **Claude Haiku 5.5.** Su recall sube 0,323 y el intervalo queda entero por encima de cero. A
  diferencia de lo que ocurre en otros laboratorios, su precisión no cae: sube 0,059, y el extremo
  inferior de su intervalo (+0,021) queda muy por encima del límite de −0,05 que la regla tolera.
  Cumple las dos condiciones y el veredicto es **mejora**, también con los tres umbrales.
- **Lo mismo contra la línea base de la misma versión.** Con los tres umbrales los veredictos de
  los dos modelos coinciden con los de la corrida formal, y las diferencias son casi iguales (por
  ejemplo, el recall de Sonnet sube +0,367).

### 3.3 Cuántas decisiones extrae cada modelo

En promedio, la referencia tiene **6,3** decisiones por reunión. `qwen3:8b` extrae 13,1; Claude Haiku
5.5, **19,2**; Claude Sonnet 5.5, **14,9**. Esto explica el patrón: Haiku extrae unas tres veces las
decisiones de la referencia y encuentra mucho más de ella, aunque parte de lo que extrae queda fuera
de la referencia, de modo que su precisión sube poco. Sonnet extrae menos que Haiku y acierta más:
encuentra algo más de la referencia y su precisión sube bastante más. Parte de lo que los dos extraen
de más puede ser válido aunque nadie lo anotó, algo que esta medición no distingue.

### 3.4 Tiempo y costo

| | Mediana por reunión | Tiempo total de la corrida | Costo de la corrida | Costo mediano por reunión |
|---|---|---|---|---|
| `qwen3:8b` (corrida formal, local) | 307 s | 11 h 48 min | sin costo de uso | — |
| Claude Haiku 5.5 | 111 s | 3 h 56 min | USD 2,17 | USD 0,017 |
| Claude Sonnet 5.5 | 101 s | 3 h 33 min | USD 32,77 | USD 0,25 |

Los dos modelos son más rápidos que el local con intervalos claros (Haiku tarda poco más de un
tercio; Sonnet, algo menos de un tercio). Los costos son **exactos**: todas las llamadas (2 218 y
2 216) informaron cuántos tokens usaron, y los tokens son las unidades en que el proveedor cobra. Se
usaron los precios de lista leídos el 26 de noviembre de 2026 (USD 0,10 de entrada y 0,50 de salida
por millón de tokens para Haiku; USD 2,00 y 10,00 para Sonnet), sin promociones con fecha de término.
Para Haiku, la tarifa de lista corresponde a consultas de hasta 100 000 tokens; sobre ese tamaño sube,
algo que el cálculo no distingue. Los tokens usados fueron 11,41 millones con Haiku y 10,34 millones
con Sonnet; la diferencia de costo viene sobre todo del precio por token, 20 veces mayor en
Sonnet. Una advertencia: el tiempo no es una comparación limpia, porque el modelo local corre en un
computador del proyecto y los de pago en los servidores del proveedor.

## 4. Qué significa para la tesis

La pregunta de la tesis es si **un extractor más fuerte arregla el eslabón más débil**.

- **Lo que sí muestra esta medición.** Los dos modelos **encuentran mucho más** de la referencia:
  Haiku pasa de encontrar 3 de cada 10 decisiones a encontrar 6 de cada 10, y Sonnet algo más, ambos
  con evidencia estadística y con precisión que también sube. El extractor no era un techo fijo del
  sistema.
- **El equilibrio.** Aquí sí hay una elección entre calidad y costo. Haiku logra la mayor parte de la
  ganancia de recall por unos USD 2; Sonnet agrega precisión y F1 (0,285 y 0,400, frente a 0,208 y
  0,313) a un costo unas 15 veces mayor. Los dos son más rápidos que el modelo local.
- **En el conjunto de los seis modelos.** Como contexto, y sin comparar aún: el grande de Google
  (recall 0,705, F1 0,419, USD 21,22) y el grande de OpenAI (recall 0,608, F1 0,349, USD 1,07) también
  cumplen la regla, mientras que los pequeños de Google (USD 6,28) y de OpenAI (USD 4,84) no muestran
  diferencia demostrada. Con los dos de Anthropic, 4 de los 6 modelos de pago mejoran. La comparación
  general se hace en un documento aparte.
- **Lo que no se puede decir todavía.** Que las **respuestas** de C2 mejoren. Encontrar más
  decisiones es una condición necesaria, no suficiente: la medición de si C2 responde mejor con
  cada extractor, frente a C1, se hace aparte con el Experimento B de C2 (ADR 0026, tercera
  enmienda).
- **Límites.** Dos modelos de un solo laboratorio, 11 series, una configuración de razonamiento
  fija en `low` para todos y modelos que el proveedor puede cambiar sin aviso detrás del mismo
  nombre. Las series de evaluación ya se usaron en la corrida formal, por lo que estas cifras
  describen, no confirman una hipótesis.
- **Lo que sigue.** Un documento general que compare los seis modelos, con los de Google (documento
  15) y OpenAI (documento 16), y el Experimento B de C2.
