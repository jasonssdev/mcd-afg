# Discusión: qué significan los resultados, hasta dónde valen y cuándo se podrían usar

| | |
|---|---|
| **Documento** | 28 — Discusión |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.0 |
| **Fecha** | 2026-12-31 |
| **Estado** | Vigente |
| **Base de trabajo** | [Avance 13](13-jss-conclusiones.md) (§2 a §7) y avances [18](18-jss-extension-modelos-de-pago.md) a [21](21-jss-brecha-del-extractor.md) |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial. Interpreta los hallazgos del montaje formal y de las extensiones posteriores por separado, los contrasta con la literatura, declara limitaciones, amenazas a la validez y factores de confusión, plantea las condiciones de aplicabilidad y las implicaciones éticas. | Decisión del jefe de proyecto del 2026-12-31: la discusión, las conclusiones y el trabajo futuro del informe final tienen cada una su avance, redactado antes del borrador del informe. La discusión es donde se interpreta; hasta ahora ese contenido estaba repartido entre los avances 13 y 18 a 21. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento no presenta resultados nuevos ni repite las tablas de resultados:
> interpreta los que ya constan en los avances [10](10-jss-confiabilidad-de-la-referencia.md),
> [11](11-jss-resultados-experimento-a.md), [12](12-jss-resultados-experimento-b.md) y
> [13](13-jss-conclusiones.md) (montaje formal) y en los avances [18](18-jss-extension-modelos-de-pago.md),
> [19](19-jss-sesgo-por-rol.md), [20](20-jss-sensibilidad-suficiencia.md) y
> [21](21-jss-brecha-del-extractor.md) (extensiones posteriores, descriptivas). Cada cifra se cita
> tal como allí figura y remite a su avance; ninguna se calcula aquí. Las series son de
> **evaluación**: solo se muestran cifras agregadas, nunca texto
> ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)). Las citas provienen
> exclusivamente de la [bibliografía](04-jss-bibliografia.md); la revisión crítica completa de la
> literatura está en el [avance 27](27-jss-estado-del-arte.md).

## En una página

- **Qué se encontró, leído en una frase.** Con un modelo local pequeño, buscar en el texto responde
  mejor que una base de decisiones construida por la máquina, y la causa más probable está en el
  paso de extraer, no en el de consultar.
- **Qué no se puede decir.** Que el resultado valga para cualquier modelo, que la base con decisiones
  humanas supere al texto (es una lectura descriptiva) o que las extensiones posteriores cambien el
  veredicto principal: ninguna demuestra una ventaja de la base automática.
- **Dónde está la incertidumbre.** En el modelo único del montaje formal, en el juez automático,
  en la referencia de un solo anotador en 7 de las 11 series y en una muestra pequeña (24 preguntas
  en el estrato principal).
- **Cuándo podría servir en una organización.** Solo si se cumplen condiciones que este estudio no
  probó: decisiones confirmadas por personas, un costo de construcción aceptable, confidencialidad
  resuelta y una vía para corregir lo que la base registra mal.
- **Qué pide la ética.** Vigilar quién desaparece del registro (el diseñador de interfaz queda
  subrepresentado), no presentar como respaldadas respuestas que no lo están y no tratar como hechos
  los errores que la máquina deja escritos.

## 1. Cómo se lee esta discusión

La cadena de razonamiento del estudio tiene seis eslabones y cada uno remite a un documento:
el **problema** ([avance 01](01-jss-problema.md)) se traduce en **objetivos** e hipótesis
([avance 03](03-jss-objetivos.md)); estos se miden con **métricas** y un criterio de éxito fijados
de antemano ([avance 08](08-jss-metricas-y-criterio-de-exito.md)); las métricas producen
**resultados** (avances 10 a 12 y 18 a 21); la **discusión** interpreta y delimita esos resultados
(este documento); y las **conclusiones** responden uno a uno a los objetivos y las hipótesis
([avance 29](29-jss-conclusiones.md)).

Hay una distinción que atraviesa todo el documento. El **montaje formal** es el conjunto de
corridas definido antes de ver los datos (un modelo local pequeño, `qwen3:8b`, una corrida por
experimento); sus veredictos son los que responden a las hipótesis. Las **extensiones posteriores**
(avances 18 a 21) se hicieron después de conocer esas cifras, con las mismas series de evaluación,
y por eso son descriptivas: orientan, pero no confirman ninguna hipótesis. Mezclarlas sería
atribuir al montaje formal una evidencia que no tiene.

## 2. Interpretación de los hallazgos principales

### 2.1 El eslabón débil es la extracción, aunque no el único

La base automática (C2) acierta menos que buscar en el texto (C1) en el tipo de pregunta principal:
la diferencia en E3 es de −0,38, con un intervalo de 95 % de −0,61 a −0,14, por completo por
debajo de 0 ([avance 13](13-jss-conclusiones.md), §3). La interpretación más directa es que lo
que se pierde, se pierde al construir la base: el sistema encuentra 0,308 de las decisiones de la
referencia, con precisión 0,149 ([avance 13](13-jss-conclusiones.md), §2.2), y la extracción es la
etapa más frecuente del fallo (21 de 43 respuestas incorrectas en hechos puntuales; recuperación y
síntesis, 11 cada una).

Esa interpretación tiene dos cautelas. Primero, que la extracción sea la causa más frecuente no
significa que sea la única: más de la mitad de los fallos nace en otras etapas. Segundo, el diseño de
la extracción y la capacidad del modelo local están **confundidos**: el experimento formal no puede
decir cuál de los dos explica el bajo recall ([avance 13](13-jss-conclusiones.md), §4).

### 2.2 Qué muestra, y qué no, el control con decisiones humanas

C3 comparte con C2 el código que consulta la base y cambia solo las decisiones y sus enlaces. Que la
corrección en E3 pase de 0,17 a 0,71 indica que, con buenas decisiones, el mismo mecanismo de consulta
responde mucho mejor. Eso localiza el problema en el contenido de la base y no en el modo de
consultarla. Pero C3 cambia a la vez las decisiones y las relaciones, de modo que no separa cuál de
las dos pesa más: la comparación de la brecha en relaciones frente a la de decisiones (H2) queda no
concluyente, con una diferencia de 0,25 y un intervalo de −0,04 a 0,54.

Tampoco conviene leer C3 como un techo ni como una victoria sobre el texto. Sus conceptos, eventos y
fuentes siguen siendo los de la extracción automática, y la comparación de C3 con C1 (0,80 y 0,72 en
el total) **no se preregistró**: es un dato descriptivo, no una conclusión. Además, el banco de
preguntas se elaboró a partir de la misma referencia que C3 recibe ([pre-informe 02](informes/02-jss-pre-informe.md),
§7.2), de modo que C3 describe un escenario de control y no un uso real.

### 2.3 El resultado negativo es un resultado

El [avance 03](03-jss-objetivos.md) declaró de antemano que un resultado contrario a lo esperado es
igualmente publicable, porque «el aporte es la medición, no el sistema». La dirección contraria de D16
cumple esa condición: acota el valor de compilar decisiones con un modelo local pequeño. No dice que
compilar nunca convenga; dice que, en este dominio y con este montaje, el RAG convencional no fue
superado.

### 2.4 Costo y latencia: la ventaja esperada no apareció

La idea de diseño era que construir la base cuesta una vez y que cada consulta posterior sale más
barata. En la medición, una consulta a C2 tarda 15,3 s frente a 5,7 s de C1 (2,7 veces), y construir la
base de las once series llevó 3 h 56 min 14 s, además de la extracción (11 h 48 min 42 s para las tres
repeticiones). Por eso el punto de equilibrio no existe en tiempo de pared ([avance 13](13-jss-conclusiones.md), §5).
La cifra mide un montaje concreto (un computador, modelos locales) y no incluye el costo de las
personas ni el de modelos en la nube.

## 3. Qué agregan las extensiones posteriores

| Pregunta | Montaje formal | Lectura posterior (descriptiva) | Qué no permite concluir |
|---|---|---|---|
| ¿Un extractor más capaz arregla el eslabón débil? | Recall 0,308 con `qwen3:8b` | Cuatro de seis modelos de pago mejoran el recall; el mejor llega a 0,71 ([avance 18](18-jss-extension-modelos-de-pago.md)) | Que mejorar la extracción mejore las respuestas |
| ¿Mejores respuestas de C2 frente a C1? | En E3, C1 0,54 y C2 0,17 | Con C1 en la infraestructura actual (0,43), las medias de C2 van de 0,17 a 0,38; solo un extractor queda bajo C1 con certeza y los demás intervalos incluyen el empate ([avance 18](18-jss-extension-modelos-de-pago.md), §7) | Que C2 alcance a C1 ni que no pueda hacerlo |
| ¿Cuánto tendría que mejorar la extracción? | — | Proyección lineal de 0,79 (de 0,52 a 0,96) ([avance 21](21-jss-brecha-del-extractor.md)); en cinco de siete extractores la corrección observada queda de 0,10 a 0,26 bajo la predicha | Una predicción: es un escenario optimista de dos puntos |
| ¿Importa el chequeo de suficiencia? | Activo | Apagarlo, según el juez, sube la corrección de C2 en 18,0 puntos y las respuestas sin respaldo en 34,7 ([avance 20](20-jss-sensibilidad-suficiencia.md)) | Un veredicto: es no concluyente por la verificación humana del juez |
| ¿El sistema amplifica la jerarquía? | — | El PM, 1,16 (1,02 a 1,30), frágil; el diseñador de interfaz, 0,43 (0,23 a 0,66), más firme ([avance 19](19-jss-sesgo-por-rol.md)) | Atribuir el sesgo a la máquina sin separar la fuente |

La lectura conjunta es coherente con el montaje formal: mejorar la extracción ayuda, pero por sí sola
todavía fue insuficiente para demostrar una ventaja de C2 sobre C1. Hay además un indicio sobre otra
etapa: C2 se abstiene entre el 53 % y el 72 % de las preguntas de E3 según el extractor, mientras que C1
no se abstiene ([avance 18](18-jss-extension-modelos-de-pago.md), §7), de modo que las etapas de
consulta también pueden estar limitando el resultado. El estudio no puso a prueba esa explicación.

## 4. Contraste con la literatura

- **RAG.** El salto de C0 a C1 (0,16 a 0,72 en el total) es el esperable según la premisa de la
  recuperación aumentada (Lewis et al., 2020). La lectura se acota porque el juez es más estricto con C0
  que las personas ([avance 13](13-jss-conclusiones.md), §7).
- **Índices estructurados.** Los trabajos sobre índices y grafos construidos con modelos de lenguaje comparan
  sistemas completos entre sí (Edge et al., 2024; Guo et al., 2025). Aquí la comparación de C2 con C3
  mantiene fijo el mecanismo de consulta, lo que aísla el efecto del contenido de la base. El estudio
  no replica esos sistemas: aporta una medición controlada sobre decisiones de reuniones.
- **Propagación de errores.** La caída de corrección de C2 a C3 es coherente con la advertencia de que un
  error de extracción se arrastra a lo que se calcula después (Cai y O'Connor, 2025, *preprint*), y la
  precisión de 0,149 es compatible con el riesgo de memoria contaminada descrito por Zhang y Li (2026,
  *preprint*). Ambas coherencias son compatibilidades, no pruebas del mecanismo; ambas fuentes son
  *preprints* sin revisión por pares.
- **Detección de decisiones.** El acuerdo de existencia de 0,783 y el de tipo de 0,554
  ([avance 13](13-jss-conclusiones.md), §2) corresponden a una guía de anotación y un procedimiento
  propios, que difieren de los de Fernández et al. (2008); no son comparables cifra a cifra.
- **Jueces automáticos.** El juez alcanza el umbral para la corrección (kappa 0,807) y no para la evidencia
  (0,438), y con las respuestas del chequeo apagado tampoco lo alcanza (0,500 y 0,353). Es lo que la
  literatura sobre sesgos de los modelos evaluadores sugiere vigilar (Zheng et al., 2023; Wang et al.,
  2024; Panickssery et al., 2024) y justifica la verificación humana.
- **Costo de registrar.** La pregunta de cuánto cuesta capturar frente a cuánto se gana es la de la
  racionalidad de diseño (Buckingham Shum y Hammond, 1994; Grudin, 1996). Este estudio la responde solo
  para el camino automático y no mide el esfuerzo humano de la alternativa.

## 5. Limitaciones, amenazas a la validez y factores de confusión

**Datos.**
- *Un corpus y un idioma.* Reuniones de un solo corpus (AMI), con la referencia comparada en inglés
  (traducción automática). La validez externa a otros equipos, dominios o idiomas no se ha puesto a prueba.
- *Muestra pequeña.* 99 preguntas (25 por estrato, 24 en E3): los intervalos son anchos y las cifras por
  estrato son descriptivas.
- *Referencia de un solo anotador.* 7 de las 11 series de evaluación; la confiabilidad se midió solo en
  cuatro series de control ([avance 10](10-jss-confiabilidad-de-la-referencia.md)). Un sesgo
  sistemático de ese anotador no se puede descartar con los datos disponibles.

**Sesgos y supuestos.**
- *Juez automático.* Las diferencias frente a C0 podrían estar sobreestimadas; la evidencia y las
  respuestas desactualizadas no se pueden evaluar con este juez, por lo que H4 queda sin respuesta.
- *Rol atribuido a una decisión.* El análisis de sesgo por rol atribuye cada decisión a un solo rol y mide
  la extracción, no las respuestas ([avance 19](19-jss-sesgo-por-rol.md), §4).
- *Proyección lineal.* La brecha del extractor supone una relación proporcional entre recall y
  corrección y trata a C3 como el extremo de recall perfecto ([avance 21](21-jss-brecha-del-extractor.md), §8).

**Factores de confusión.**
- *Diseño y modelo.* El diseño de la extracción de OpenKOS y la capacidad de `qwen3:8b` no se separan en
  el montaje formal; los modelos de pago ayudan a separarlos solo en parte, porque la extensión es descriptiva.
- *Infraestructura.* C1 acierta 0,43 en E3 con el servidor de modelos actual y 0,54 en la corrida formal;
  el intervalo de la diferencia llega justo a 0 (−0,24 a 0,00), así que no se puede afirmar ni descartar un efecto
  ([avance 20](20-jss-sensibilidad-suficiencia.md), §3.3). Por eso las comparaciones con la corrida formal
  mezclan el extractor con el cambio de servidor.
- *Efecto de la versión del programa.* No se demuestra: las diferencias son de −0,00 y sus intervalos cruzan 0
  ([avance 18](18-jss-extension-modelos-de-pago.md), §5).
- *Series ya conocidas.* Las extensiones usaron series de evaluación cuyas cifras el equipo ya había visto.

**Robustez.** Repetir la extracción da prácticamente lo mismo (la desviación entre repeticiones es de unas
milésimas), de modo que el resultado es una propiedad de la configuración y no un azar
([avance 13](13-jss-conclusiones.md), §2.2). Con otros umbrales de similitud, la línea base de la misma
versión da «mejora» en los seis modelos de pago, pero frente a la corrida formal dos de ellos pasan a
«sin diferencia demostrada» en algunos umbrales ([avance 18](18-jss-extension-modelos-de-pago.md), §3.2):
el veredicto depende en parte de la comparación elegida. La amplificación del PM no resiste los
análisis más exigentes ([avance 19](19-jss-sesgo-por-rol.md), §3.2) y la mejora de C3 con el chequeo
apagado está en el borde de la regla ([avance 20](20-jss-sensibilidad-suficiencia.md), §3.2).

## 6. Aplicabilidad: condiciones para usar el enfoque en una organización

Los resultados no respaldan reemplazar la búsqueda de texto por una base construida automáticamente
con un modelo local pequeño. Lo que sigue son **condiciones derivadas** de los hallazgos para
considerar el enfoque en una organización; no están probadas en este estudio.

1. **Calidad de lo capturado.** El control muestra que, con buenas decisiones, la base responde mucho
   mejor. Si una organización puede garantizar esa calidad (por ejemplo, con personas que confirmen las
   decisiones al registrarlas), el enfoque merece evaluarse; si depende solo de la extracción automática,
   estos resultados no lo avalan.
2. **Tipo de pregunta.** La base ayuda sobre todo cuando se pregunta cómo cambió una decisión; para
   hechos puntuales la lectura descriptiva no muestra ventaja de C3 sobre C1 (0,72 y 0,72 en E1). Una
   organización cuyas preguntas sean mayormente de ese segundo tipo ganaría poco.
3. **Costo y latencia.** En este montaje la base no es más barata por consulta que el texto ni se
   recupera la inversión en tiempo. El enfoque solo se justifica si la ganancia en corrección, o en
   trazabilidad, compensa un costo mayor. El costo de extraer con un modelo de pago varió mucho entre
   modelos (desde USD 1,07 hasta USD 32,77 por la corrida completa de las once series;
   [avance 18](18-jss-extension-modelos-de-pago.md)), pero esa vía plantea el punto siguiente.
4. **Confidencialidad.** La ejecución local es un requisito de diseño pensado para organizaciones con
   restricciones de confidencialidad. Usar modelos de pago implica enviar las transcripciones a
   terceros, algo que en este estudio solo fue aceptable porque el corpus es público
   ([avance 05](05-jss-aspectos-eticos.md)). Una organización tendría que revisar sus propias
   condiciones antes de hacerlo.
5. **Revisión humana y respaldo.** Dos hallazgos apuntan a mantener a una persona en el circuito: C2
   se abstiene mucho cuando le falta el dato (36 %, 51 % y 71 % en E1, E2 y E3) y, al relajar el
   chequeo, ganó respuestas pero también respuestas sin respaldo. Mantener la búsqueda de texto como
   respaldo cuando la base no tiene el dato es una hipótesis razonable, no un resultado.
6. **Gobierno de la base.** Una base se escribe una vez y se lee muchas, de modo que exige una vía para
   corregir lo que quedó mal registrado y para conservar la evidencia de cada decisión.

## 7. Implicaciones éticas

El marco está en el [avance 05](05-jss-aspectos-eticos.md); aquí se anclan sus tres principios a
hallazgos concretos.

- **Justicia y equidad.** El sistema hereda la jerarquía de las reuniones y la acentúa un poco a favor
  del PM (1,16, lectura frágil), pero lo más firme es que el diseñador de interfaz queda subrepresentado
  (0,43): lo que la extracción pierde no se pierde por igual entre roles
  ([avance 19](19-jss-sesgo-por-rol.md)). Usar el sistema como registro oficial podría hacer desaparecer
  aportes de quienes menos pesan en la fuente. Los resultados por rol se publican solo agregados.
- **Transparencia.** Una respuesta sin fuente cuenta como falla. Al apagar el chequeo de suficiencia,
  según el juez, la corrección de C2 sube pero también sus respuestas sin respaldo (51,4 % frente a 16,7 %;
  [avance 20](20-jss-sensibilidad-suficiencia.md)), una lectura no concluyente que advierte contra
  premiar la cantidad de respuestas sin mirar su respaldo.
- **Responsabilidad.** El error de extracción persiste y se lee en cada consulta; por eso la cifra
  principal de OE4 es su proporción (48,8 %). Un error no corregido deja de parecer un error.
- **Privacidad.** El corpus es público y sin datos personales sensibles. La extensión con modelos de
  pago envió por primera vez las transcripciones a terceros, bajo las condiciones declaradas, y no
  se puede trasladar sin revisión a datos confidenciales.

## 8. Qué se lleva a las conclusiones y al trabajo futuro

A las [conclusiones](29-jss-conclusiones.md) pasan los veredictos tal como están reportados, con sus
límites. Al [trabajo futuro](30-jss-trabajo-futuro.md) pasan las incertidumbres que esta discusión no
resuelve: el rol de la persona en el circuito, un juez capaz de evaluar la evidencia y las respuestas
desactualizadas, la doble anotación de las series de un solo anotador y un contraste de C3 frente a C1
preregistrado con el costo completo medido.

## Referencias

| Contenido | Fuente |
|---|---|
| Cifras del montaje formal | [Avance 13](13-jss-conclusiones.md) y [notebook 31](../../notebooks/31-jss-resultados-finales.ipynb) |
| Extensión con modelos de pago | [Avance 18](18-jss-extension-modelos-de-pago.md) y [notebook 33](../../notebooks/33-jss-extraccion-con-modelos-de-pago.ipynb) |
| Sesgo por rol | [Avance 19](19-jss-sesgo-por-rol.md) y [notebook 38](../../notebooks/38-jss-sesgo-por-rol.ipynb) |
| Sensibilidad al chequeo de suficiencia | [Avance 20](20-jss-sensibilidad-suficiencia.md) y [notebook 40](../../notebooks/40-jss-sensibilidad-suficiencia.ipynb) |
| Brecha del extractor | [Avance 21](21-jss-brecha-del-extractor.md) y [notebook 39](../../notebooks/39-jss-brecha-del-extractor.ipynb) |
| Literatura | [Avance 04](04-jss-bibliografia.md) (citas) y [avance 27](27-jss-estado-del-arte.md) (revisión crítica) |
| Ética | [Avance 05](05-jss-aspectos-eticos.md) |
