# Conclusiones: qué se logró y qué respalda cada afirmación

| | |
|---|---|
| **Documento** | 29 — Conclusiones |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.0 |
| **Fecha** | 2026-12-31 |
| **Estado** | Vigente |
| **Base de trabajo** | [Avance 03](03-jss-objetivos.md) (objetivos e hipótesis), [avance 13](13-jss-conclusiones.md) y [avance 28](28-jss-discusion.md) |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial. Responde uno a uno a los cuatro objetivos específicos y a las hipótesis (D16 y H1 a H4) con su evidencia y su veredicto tal como ya constan, integra las extensiones posteriores con sus límites y resume el aporte del estudio. | Decisión del jefe de proyecto del 2026-12-31: las conclusiones finales del informe tienen su propio avance. Reemplaza como texto de cierre a las conclusiones preliminares del [avance 13](13-jss-conclusiones.md), que se conservan como historia. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento **no presenta resultados ni material nuevos**: contrasta lo ya
> reportado con los objetivos y las hipótesis del [avance 03](03-jss-objetivos.md). Cada cifra y cada
> veredicto se toman, sin cambios, de los avances [10](10-jss-confiabilidad-de-la-referencia.md),
> [11](11-jss-resultados-experimento-a.md), [12](12-jss-resultados-experimento-b.md) y
> [13](13-jss-conclusiones.md) (montaje formal) y de los avances [18](18-jss-extension-modelos-de-pago.md) a
> [21](21-jss-brecha-del-extractor.md) (extensiones posteriores, descriptivas). La interpretación y los
> límites se desarrollan en la [discusión](28-jss-discusion.md). Las series son de **evaluación**: solo
> cifras agregadas ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

## En una página

- **Pregunta.** ¿Conviene construir una base de decisiones a partir de las transcripciones, en lugar de
  buscar fragmentos del texto cada vez que alguien pregunta?
- **Respuesta.** Con el modelo local pequeño usado, **todavía no**: la base automática responde peor que
  buscar en el texto (corrección total de 0,49 frente a 0,72). Con las decisiones y relaciones de la
  referencia humana, el mismo sistema llega a 0,80, lo que localiza el problema en la calidad de lo que
  se captura.
- **Hipótesis.** El criterio principal (D16) no se respalda y su dirección es la contraria a la esperada;
  H2 y H3 quedan no concluyentes y H4 no se puede evaluar con el juez disponible.
- **Aporte.** Una referencia con enlaces tipados entre decisiones, un diseño de tres condiciones que
  separa el valor de la estructura del costo de construirla con una máquina y una medición de en qué
  etapa nace cada error.
- **Alcance.** Un modelo local pequeño en el montaje formal, un corpus, una corrida por experimento. Las
  extensiones posteriores no cambian ningún veredicto.

## 1. Respuesta al objetivo general

El objetivo general pide cuantificar por separado tres cosas
([avance 03](03-jss-objetivos.md)). Esto es lo que se pudo responder de cada una:

| Qué se pidió cuantificar | Respuesta | Evidencia |
|---|---|---|
| El valor del sistema compilado frente a un RAG convencional | No respaldado con este modelo: C2 − C1 en E3 de −0,38 (intervalo de 95 % de −0,61 a −0,14, es decir, C1 supera a C2) | [Avance 12](12-jss-resultados-experimento-b.md); [avance 13](13-jss-conclusiones.md), §3 |
| El costo de los errores de la extracción automática | Pérdida de corrección de C2 frente a C3: 0,54 en E3 y de 0,49 a 0,80 en el total; la extracción es la etapa más frecuente del fallo (48,8 %) | [Avance 13](13-jss-conclusiones.md), §2.3 y §2.4 |
| Las condiciones en que el resultado neto supera al RAG | **No se establecieron.** Se plantea como hipótesis, no como resultado, que personas confirmen las decisiones al capturarlas | [Avance 13](13-jss-conclusiones.md), §6 |

## 2. Conclusiones por objetivo específico

### OE1: construir una referencia humana confiable

- **Qué se logró.** Una referencia de 14 series, 358 decisiones y 46 relaciones.
- **Evidencia.** Dos personas coinciden bien en si hay una relación (kappa 0,783) y moderadamente en su
  tipo (0,554); la dirección no tiene kappa por falta de variación (acuerdo del 100 %).
  [Avance 10](10-jss-confiabilidad-de-la-referencia.md); [notebook 29](../../notebooks/29-jss-anotacion-f3-referencia.ipynb).
- **Alcance de la conclusión.** La referencia es sólida donde se midió. 7 de las 11 series de evaluación
  las anotó una sola persona y no tienen medida de acuerdo.

### OE2: medir cuánto de la referencia encuentra la máquina

- **Qué se logró.** La extracción automática se midió contra la referencia sobre las 11 series de evaluación.
- **Evidencia.** Precisión 0,149, recall 0,308 y F1 0,201 (intervalo de 95 %: 0,161 a 0,240). De las
  relaciones, encuentra 11 de 111 de extremo a extremo y 11 de 24 cuando ya halló sus dos decisiones. La
  regla que decide cuándo dos decisiones son «la misma» alcanzó una concordancia de 0,825 con la
  verificación humana. [Avance 11](11-jss-resultados-experimento-a.md); [notebook 28](../../notebooks/28-jss-experimento-a.ipynb).
- **Alcance de la conclusión.** La extracción automática es el eslabón débil de la configuración formal.
  El diseño de la extracción y la capacidad del modelo local están confundidos.

### OE3: comparar la base con el texto

- **Qué se logró.** Las cuatro condiciones se evaluaron sobre el mismo banco de preguntas.
- **Evidencia.** Corrección total: C0 0,16, C1 0,72, C2 0,49 y C3 0,80. En E3: C1 0,54, C2 0,17 y C3 0,71.
  [Avance 12](12-jss-resultados-experimento-b.md); [notebook 30](../../notebooks/30-jss-experimento-b.ipynb);
  [notebook 31](../../notebooks/31-jss-resultados-finales.ipynb).
- **Alcance de la conclusión.** La búsqueda de texto supera a la base automática en todos los estratos con
  respuesta. C3 frente a C1 es una lectura descriptiva, no preregistrada. Cada consulta a la base tarda
  unas 2,7 veces lo que una de texto (15,3 s frente a 5,7 s), por lo que no existe punto de equilibrio.

### OE4: atribuir el error a su etapa de origen

- **Qué se logró.** Cada respuesta incorrecta de C2 en hechos puntuales quedó atribuida a una etapa.
- **Evidencia.** De 43 respuestas incorrectas: extracción 21 (48,8 %), recuperación 11 (25,6 %) y
  síntesis 11 (25,6 %). [Avance 12](12-jss-resultados-experimento-b.md), §5; [notebook 31](../../notebooks/31-jss-resultados-finales.ipynb), §2.4.
- **Alcance de la conclusión.** El dato se pierde sobre todo al extraer, pero no solo allí. La regla
  de síntesis es léxica: sus 3 casos comparan palabras, no significados.

## 3. Conclusiones por hipótesis

| Hipótesis | Veredicto | Evidencia |
|---|---|---|
| **D16** (criterio principal) | **No respaldada**, con dirección contraria: C2 − C1 en E3 de −0,38 (de −0,61 a −0,14) | [Avance 13](13-jss-conclusiones.md), §3 |
| **H1** | **No respaldada para C2**: también queda por debajo en E1 (−0,29). C3 frente a C1 no tiene contraste preregistrado | [Avance 13](13-jss-conclusiones.md), §3 |
| **H2** | **No concluyente**: diferencia de 0,25 entre las brechas, intervalo de −0,04 a 0,54 | [Avance 12](12-jss-resultados-experimento-b.md) |
| **H3** | **No concluyente**: 0 de 11 enlaces con la dirección equivocada (cota superior 0,259) y 5 con el tipo equivocado; solo se midió una escala de modelo | [Avance 11](11-jss-resultados-experimento-a.md); [avance 13](13-jss-conclusiones.md), §3 |
| **H4** | **No evaluable** con este juez: ni el juez ni las personas marcaron respuestas desactualizadas | [Avance 12](12-jss-resultados-experimento-b.md); [avance 13](13-jss-conclusiones.md), §3 |

El [avance 03](03-jss-objetivos.md) declaró que un resultado negativo es igualmente publicable:
«ninguna conclusión del proyecto depende de que el sistema compilado gane; el aporte es la medición,
no el sistema».

## 4. Lo que agregan las extensiones, con sus límites

Las extensiones se hicieron después de conocer las cifras formales. **Describen, no confirman**, y no
cambian ninguno de los veredictos anteriores.

- **Modelos de pago** ([avance 18](18-jss-extension-modelos-de-pago.md)). Cuatro de seis modelos mejoran
  la extracción y el mejor llega a un recall de 0,71. Aun así, ningún extractor demuestra que C2 supere
  a C1 en E3 (medias de 0,17 a 0,38 frente a 0,43 de C1 en la misma infraestructura), y la caída de C1
  respecto de la corrida formal (0,54 a 0,43) no está demostrada.
- **Sesgo por rol** ([avance 19](19-jss-sesgo-por-rol.md)). El PM queda moderadamente amplificado (1,16),
  lectura frágil; el diseñador de interfaz queda subrepresentado (0,43), lectura más firme.
- **Chequeo de suficiencia** ([avance 20](20-jss-sensibilidad-suficiencia.md)). Las estimaciones del juez
  indican un intercambio entre abstenciones y respuestas sin respaldo, pero los veredictos son **no
  concluyentes** porque el juez no alcanzó el umbral en la verificación humana.
- **Brecha del extractor** ([avance 21](21-jss-brecha-del-extractor.md)). Una proyección lineal sitúa el
  recall necesario en 0,79 (de 0,52 a 0,96), frente a 0,31 formal; es un escenario optimista que las
  respuestas observadas no confirman.

Mejorar la extracción todavía fue insuficiente para demostrar una ventaja de la base automática sobre el
texto.

## 5. Contribución del estudio

El [avance 03](03-jss-objetivos.md) propuso cuatro aportes. Su estado al cierre:

1. **Referencia con enlaces tipados entre decisiones** de reuniones sucesivas, sobre un corpus real:
   construida (14 series, 358 decisiones, 46 relaciones), con la confiabilidad declarada y sus límites.
2. **Diseño de tres condiciones** que separa el valor de la estructura (C1, C3) del costo de construirla con
   una máquina (C2 frente a C3): aplicado.
3. **Atribución determinista del error** por etapa: aplicada (OE4).
4. **Punto de equilibrio** como métrica de decisión: medida; en este montaje no existe.

El aporte que se sostiene es una medición controlada, con sus limitaciones declaradas, de algo que
antes aparecía mezclado. No se afirma novedad absoluta ([avance 27](27-jss-estado-del-arte.md)).

## 6. Síntesis

La búsqueda de texto sigue siendo la opción más sólida frente a una base compilada con un modelo local
pequeño. La distancia que separa a ambas se concentra en la calidad de las decisiones capturadas: con
decisiones de referencia, la base responde mucho mejor. Esa lectura orienta el trabajo siguiente, que se
detalla en el [avance 30](30-jss-trabajo-futuro.md).

## Referencias

| Contenido | Fuente |
|---|---|
| Objetivos e hipótesis | [Avance 03](03-jss-objetivos.md); [avance 08](08-jss-metricas-y-criterio-de-exito.md) |
| Cifras formales | [Notebook 31](../../notebooks/31-jss-resultados-finales.ipynb) y [avance 13](13-jss-conclusiones.md) |
| Extensiones | [Avances 18](18-jss-extension-modelos-de-pago.md) a [21](21-jss-brecha-del-extractor.md) |
| Interpretación y límites | [Avance 28](28-jss-discusion.md) |
