# Retroalimentación del preinforme 02: qué se observó y cómo se respondió

| | |
|---|---|
| **Documento** | 22 — Retroalimentación del preinforme 02 |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 2.1 |
| **Fecha** | 2026-12-31 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-29 | Versión inicial. Registra la retroalimentación recibida sobre el preinforme 02, la relaciona con el trabajo que la responde y señala qué avance alimenta cada sección de un próximo preinforme. | El profesor devolvió cuatro observaciones y el trabajo que las responde quedó repartido en varios avances y notebooks; faltaba un lugar que los uniera. |
| 1.1 | 2026-11-30 | Se registra el resultado de la verificación humana del juez (issue #358): acuerdo por debajo del umbral, veredictos del avance 20 no concluyentes, issue #338 se cierra. No cambia ninguna otra cifra. | El avance 20 pasó a la versión 2.0 con el resultado de esa verificación. |
| 1.2 | 2026-11-30 | Propuesta de precisiones en los resúmenes del chequeo y la brecha, con un enlace a la propuesta complementaria para la presentación. | Acompañar los resultados agregados con sus supuestos e incertidumbre y someter las prioridades a revisión del equipo. |
| 2.0 | 2026-12-31 | Se registra la decisión sobre las prioridades de la AFG III: se priorizan las cuatro líneas ya completadas y se declaran cuatro pasos como trabajo futuro. La cuarta observación pasa de abierta a respondida. No cambia ninguna cifra. | Cierre del issue #341 el 2026-12-31: el jefe de proyecto aceptó la propuesta inicial tal como estaba. |
| 2.1 | 2026-12-31 | Los punteros al trabajo futuro y a las conclusiones pasan del avance 13 (sección 8) a los avances [30](30-jss-trabajo-futuro.md) y [29](29-jss-conclusiones.md). No cambia ninguna cifra ni ninguna decisión. | El avance 13 queda como «Conclusiones preliminares» (histórico); la discusión, las conclusiones finales y el trabajo futuro tienen ahora su propio avance (28, 29 y 30). |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento no calcula nada ni redacta ningún preinforme. Reúne la
> retroalimentación, indica dónde está cada respuesta y resume su cifra clave, tomada de los
> avances que la respaldan. Cada cifra remite al avance y al notebook donde se produce.

## En una página

- **Qué es.** El profesor revisó el preinforme 02 y dejó una valoración general y cuatro
  observaciones. Este documento las guarda tal como llegaron y muestra, una por una, qué se pidió,
  qué se hizo y dónde se puede leer.
- **Valoración general.** El problema está bien planteado, los objetivos corresponden uno a uno
  con los experimentos y las hipótesis se declararon desde el comienzo, lo que da valor al
  resultado contrario a lo esperado. No pide ninguna acción.
- **Cuatro observaciones respondidas.**
  - *Sesgo por rol:* el jefe de proyecto queda moderadamente amplificado (razón 1,16), pero la
    lectura es frágil; el diseñador de interfaz queda subrepresentado (0,43) y es lo más firme
    ([avance 19](19-jss-sesgo-por-rol.md)).
  - *Chequeo de suficiencia:* según las estimaciones del juez, en C2 apagarlo cambia abstenciones
    por respuestas sin respaldo y en C3 la mejora estimada está en el borde de la regla. Ambas
    lecturas son no concluyentes porque el
    juez no alcanzó el umbral en la verificación humana ([avance 20](20-jss-sensibilidad-suficiencia.md)).
  - *Brecha del extractor:* la proyección lineal sitúa el recall en 0,79, frente al 0,31 formal.
    El mejor modelo queda bajo esa estimación puntual y dentro de su intervalo. Con las
    respuestas observadas, ningún extractor demuestra una ventaja frente a C1 ([avance 21](21-jss-brecha-del-extractor.md)).
  - *Prioridades de la AFG III:* decididas el 2026-12-31 (issue #341). Se priorizan las cuatro
    líneas anteriores, ya completadas, y cuatro pasos quedan como trabajo futuro declarado
    (sección 3).
- **Qué falta.** Nada de lo pedido queda abierto. Las prioridades no agregan corridas nuevas: la
  presentación final y el informe cierran con la lista de lo priorizado y lo que queda fuera. La
  verificación humana del juez ya se hizo (issue #358): el juez no es confiable con esas
  respuestas y los veredictos sobre el chequeo de suficiencia quedan no concluyentes.

## 1. La retroalimentación

Texto recibido, sin cambios. Proviene del profesor del curso.

> El problema queda planteado con claridad y bien contextualizado, y los objetivos específicos se
> corresponden uno a uno con los experimentos que reportan. Las hipótesis quedaron declaradas desde
> el comienzo, lo que da valor al resultado contrario a lo esperado que encuentran.
>
> La caracterización de los datos es completa y la partición por serie está bien resuelta. Sobre el
> sesgo por rol, tienen las dos mitades: cuánto habla el jefe de proyecto en la fuente y cuánto de él
> recupera la máquina, pero no las juntan. Podrían incorporar un análisis que combine ambos factores
> para poder evaluar si el sistema amplifica la jerarquía o solo la hereda.
>
> El modelado está bien planteado y explicado. Sin embargo, el paso que verifica si el contexto
> alcanza antes de responder solo existe en C2 y C3, y entra como un supuesto de la metodología. Como
> este paso es el que produce las abstenciones, que cuentan como error, es importante que lo traten
> como un parámetro del experimento y reporten C2 también con ese paso relajado. De esta manera
> podrán hacer una comparación más justa y justificar esa decisión metodológica.
>
> Los resultados están bien reportados y analizados. Para futuros análisis, les recomiendo que
> evalúen el paso de extracción, que es el que parece limitar con mayor fuerza a C2. Lo que pueden
> hacer es estimar cuánto debería mejorar el extractor de C2 para que alcance el desempeño de C1.
>
> La estructura del documento es ordenada. Les recomendaría que, de la lista de pasos futuros para la
> AFG3, seleccionen cuáles son más prioritarios para poder enfocarse en eso. Si no, es posible que
> traten de abarcar muchos cambios para el tiempo que queda de la AFG.

## 2. Cómo se respondió: trazabilidad

| Observación | Qué se pidió | Qué se hizo | Dónde está | Estado | La respuesta en una línea |
|---|---|---|---|---|---|
| Valoración general (párrafo 1) | Nada: es un reconocimiento. | Se registra aquí. | Este documento | Registrada | El problema, los objetivos y las hipótesis declaradas desde el inicio se valoran bien. |
| 1. Sesgo por rol (párrafo 2) | Juntar la participación de cada rol en la fuente con la que recupera la máquina, para ver si el sistema amplifica la jerarquía o la hereda. | Se calculó la amplificación por rol con la regla fijada antes de los datos, sobre datos ya existentes. | [Avance 19](19-jss-sesgo-por-rol.md); [notebook 38](../../notebooks/38-jss-sesgo-por-rol.ipynb); issue #339 | Respondida | El jefe de proyecto queda amplificado en 1,16 (intervalo de 1,02 a 1,30), pero desaparece con los análisis más exigentes; el diseñador de interfaz queda subrepresentado en 0,43 y se mantiene con dos de tres. |
| 2. Chequeo de suficiencia (párrafo 3) | Tratar el paso como un parámetro y reportar C2 también con el paso relajado. | Se corrieron C2 y C3 con el paso activo y apagado, en las mismas condiciones, con una regla de lectura fijada antes. | [Avance 20](20-jss-sensibilidad-suficiencia.md); [notebook 40](../../notebooks/40-jss-sensibilidad-suficiencia.ipynb); [ADR 0027](../decisions/0027-adr-chequeo-de-suficiencia-como-parametro.md); issues #336, #337 y #338 | Corridas y verificación humana del juez hechas (issue #358): el juez no es confiable con estas respuestas, así que **los veredictos son no concluyentes**; el issue #338 se cierra | En C2, apagar el paso «cambia abstenciones por respuestas sin respaldo» (corrección +18,0 puntos, respuestas sin respaldo +34,7); en C3 hay «mejora», pero en el borde de la regla. |
| 3. Brecha del extractor (párrafo 4) | Estimar cuánto debería mejorar el extractor de C2 para alcanzar a C1. | Se estimó el recall de extracción necesario y se situó ahí a los seis modelos de pago y a la línea base local; además se midieron las respuestas reales de C2 con cada extractor. | [Avance 21](21-jss-brecha-del-extractor.md); [notebook 39](../../notebooks/39-jss-brecha-del-extractor.ipynb); [avance 18](18-jss-extension-modelos-de-pago.md); [notebook 33](../../notebooks/33-jss-extraccion-con-modelos-de-pago.ipynb); issues #340 y #342 | Respondida | La proyección lineal da 0,79 (intervalo de 0,52 a 0,96), frente al recall formal de 0,31. El mejor modelo llega a 0,71. Ningún extractor demuestra una ventaja de C2 frente a C1 en E3. |
| 4. Prioridades de la AFG3 (párrafo 5) | Elegir los pasos futuros más prioritarios para no abarcar demasiado. | Se aceptó la propuesta inicial tal como estaba (issue #341, cerrado el 2026-12-31). No se agregan corridas nuevas. | Issue #341; sección 3 de este documento; [avance 30](30-jss-trabajo-futuro.md) | Respondida | Se priorizan cuatro líneas, ya completadas, y cuatro pasos quedan como trabajo futuro declarado. |

## 3. Lo que está pendiente

- **Verificación humana del juez (issue #358): hecha.** El juez automático se comprobó contra
  personas con las respuestas de la corrida formal y, ahora, con las 60 respuestas que el
  chequeo apagado desbloqueó. El acuerdo quedó por debajo del umbral de 0,70 (corrección 0,500;
  respaldo de la evidencia 0,353), por lo que la lectura del
  [avance 20](20-jss-sensibilidad-suficiencia.md) **es no concluyente**. No se adjudicaron los
  desacuerdos.
- **Prioridades de la AFG III (issue #341): decididas.** El 2026-12-31 el jefe de proyecto
  aceptó la propuesta inicial tal como estaba:
  - *Se priorizan* (las cuatro ya están completadas): la extensión con modelos de pago
    ([avance 18](18-jss-extension-modelos-de-pago.md)), que cubre el primer paso del preinforme y
    separa el diseño de la extracción de la capacidad del modelo; el chequeo de suficiencia como
    parámetro ([avance 20](20-jss-sensibilidad-suficiencia.md)); el sesgo por rol combinado
    ([avance 19](19-jss-sesgo-por-rol.md)); y la brecha del extractor
    ([avance 21](21-jss-brecha-del-extractor.md)).
  - *Quedan como trabajo futuro, declarado:* la confirmación humana de las decisiones al
    capturarlas, un juez que permita evaluar H4 (y la evidencia), la doble anotación de las series
    con un solo anotador y el contraste preregistrado de C3 frente a C1.
  - *Por qué quedan fuera:* no se agregan corridas nuevas en la AFG III. Las cuatro líneas
    priorizadas ya tienen trabajo hecho y abarcar más pasos iría contra la recomendación del
    profesor de enfocarse. La presentación final y el informe cierran con esta lista, con la
    justificación de lo que queda fuera. El detalle del trabajo futuro está en el
    [avance 30](30-jss-trabajo-futuro.md).

  El [avance 23](23-gm-propuesta-presentacion-final.md) planteó una propuesta complementaria,
  centrada en recuperación, suficiencia y respuesta, con una evaluación confiable como soporte.
  Se consideró; en lo que coincide con la lista declarada (la evaluación confiable corresponde al
  juez para H4), queda como trabajo futuro, y no agrega pasos nuevos.

## 4. Para el próximo preinforme

Solo punteros: dónde buscar el contenido de cada parte. Ninguna parte está redactada aquí.

| Parte del preinforme | Avances y notebooks que la alimentan |
|---|---|
| Datos y análisis exploratorio | [02](02-jss-fuente-de-datos.md), [07](07-jss-analisis-exploratorio.md) y [10](10-jss-confiabilidad-de-la-referencia.md); la participación por rol en la fuente, también en el [avance 19](19-jss-sesgo-por-rol.md) |
| Metodología | [06](06-jss-metodologia.md); el chequeo de suficiencia como parámetro, en el [avance 20](20-jss-sensibilidad-suficiencia.md) y el [ADR 0027](../decisions/0027-adr-chequeo-de-suficiencia-como-parametro.md) |
| Resultados | [11](11-jss-resultados-experimento-a.md) y [12](12-jss-resultados-experimento-b.md), más sus ampliaciones: sesgo por rol ([19](19-jss-sesgo-por-rol.md)), sensibilidad al chequeo ([20](20-jss-sensibilidad-suficiencia.md)), brecha del extractor ([21](21-jss-brecha-del-extractor.md)) y modelos de pago ([14](14-jss-linea-base-openkos-0-7-3.md) a [18](18-jss-extension-modelos-de-pago.md)) |
| Discusión, conclusiones y trabajo futuro | [28](28-jss-discusion.md), [29](29-jss-conclusiones.md) y [30](30-jss-trabajo-futuro.md); las conclusiones preliminares quedan en el [13](13-jss-conclusiones.md), y la decisión sobre las prioridades de la AFG III, en la sección 3 de este documento |
