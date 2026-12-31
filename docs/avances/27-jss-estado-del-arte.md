# Estado del arte: qué se sabe sobre recordar decisiones y qué falta

| | |
|---|---|
| **Documento** | 27 — Estado del arte |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.0 |
| **Fecha** | 2026-12-31 |
| **Estado** | Vigente |
| **Base de trabajo** | [Avance 04](04-jss-bibliografia.md) y [pre-informe 02](informes/02-jss-pre-informe.md) (§2.2 y §7.1) |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial. Revisión crítica y comparada de las familias de trabajos previos, con sus supuestos, fortalezas y límites, una tabla comparativa y el argumento de por qué este estudio es necesario. | El informe final de AFG III pide un estado del arte crítico, no una lista: hasta ahora el proyecto tenía la bibliografía anotada (avance 04) y un solo párrafo en el pre-informe 02. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento sintetiza y compara lo que ya consta en el
> [avance 04](04-jss-bibliografia.md). No agrega referencias nuevas: toda cita proviene de esa
> bibliografía, con su marca de *preprint* cuando corresponde. No presenta resultados nuevos; las
> pocas cifras del proyecto que se mencionan para conectar la literatura con el diseño remiten al
> [avance 13](13-jss-conclusiones.md). Las series de evaluación no se citan en el texto
> ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

## En una página

- **El problema no es nuevo.** Desde los años setenta se intenta registrar qué decidió una
  organización y por qué; la dificultad histórica es el costo de escribirlo.
- **Lo más cercano ya se intentó.** Varios equipos detectaron decisiones en las mismas reuniones
  que usa este proyecto, hace más de quince años. Reconocían decisiones sueltas; ninguno las
  seguía de una reunión a otra.
- **La técnica de moda busca texto, no decisiones.** La recuperación aumentada (RAG) encuentra
  fragmentos parecidos a la pregunta. Funciona cuando la respuesta cabe en un pasaje, pero no
  cuando depende de cómo una decisión cambió entre reuniones.
- **Construir un índice ayuda, pero está mal medido.** Los sistemas que organizan el contenido
  antes de consultarlo se comparan entre sí como sistemas completos, así que no se sabe cuánto
  aporta la estructura y cuánto quien la construye.
- **La idea de compilar tiene origen y formato, pero no evaluación.** El patrón «LLM Wiki»
  (Karpathy, 2026) propone que un modelo mantenga una base de páginas enlazadas en lugar de
  buscar en las fuentes cada vez, y OKF (Google Cloud, 2026) la lleva a un formato portable; son
  una propuesta de practicante y un borrador, sin medición publicada de si compilar conviene.
- **Los errores de extracción son un riesgo conocido.** Un error escrito una vez en una base se lee
  en cada consulta; la literatura lo advierte, pero casi no lo mide en este dominio.
- **Lo que falta.** Una medición controlada que separe el valor de la estructura, el costo de
  construirla con una máquina y el aporte de registrar la evolución en el tiempo. Este estudio
  la aborda, sin pretender ser el primero en ocuparse de ninguna de las piezas por separado.

## 1. Cómo se organiza esta revisión

La revisión sigue las preguntas que el proyecto necesita responder, no el orden cronológico. Cada
familia de trabajos se examina con el mismo esquema: qué propone, qué supone, dónde es fuerte, dónde
se queda corta y cómo se relaciona con este proyecto. Los términos técnicos se definen la primera
vez que aparecen. La relación con el diseño se resume en las condiciones del experimento: **C1** es
un RAG convencional sobre las transcripciones, **C2** es una base de decisiones construida
automáticamente por un modelo de lenguaje y **C3** es la misma base construida desde la anotación
humana de referencia ([avance 03](03-jss-objetivos.md), OE3).

## 2. Detección de decisiones en reuniones

**Qué propone.** Hsueh y Moore (2007a, 2007b), Fernández et al. (2008) y Bui et al. (2009)
intentaron reconocer automáticamente, en las transcripciones del corpus AMI (una colección pública
de reuniones reales grabadas y anotadas; Carletta et al., 2006), los fragmentos en que se toma una
decisión. Trabajaron sobre los actos de diálogo, es decir, sobre cada intervención
etiquetada según su función en la conversación; Bui et al. (2009) lo hicieron con modelos gráficos dirigidos.

**Supuestos.** Que una decisión es una propiedad local de un tramo de conversación, que es posible
acordar qué cuenta como decisión y que reconocerla es el paso difícil.

**Fortalezas.** Mostraron que la tarea es tratable y dejaron una primera descripción de cómo se
habla cuando se decide. Fernández et al. (2008) modelan además la decisión como algo repartido en
varias intervenciones y no como una frase única.

**Límites.** El criterio de qué es una decisión no era compartido: según el análisis del
[avance 01](01-jss-problema.md), al comparar las marcas de ambos equipos sobre las mismas reuniones
el acuerdo fue peor que el azar (kappa negativo). Por otra parte, estos trabajos reconocen decisiones
dentro de una reunión; no enlazan una decisión con su revisión en una reunión posterior.

**Relación con este proyecto.** Se toma la lección metodológica: una etiqueta no se da por buena
solo porque la escribió una persona, así que el acuerdo entre anotadores se mide (OE1). Se
abandona el supuesto local: la unidad de análisis es la serie completa de reuniones, y el aporte
buscado es el enlace tipado entre decisiones sucesivas.

## 3. Seguimiento de decisiones entre reuniones

**Qué propone.** Murray et al. (2009) plantean una tarea de auditoría de decisiones: personas
reconstruyen la historia de una decisión leyendo una serie completa de reuniones. La tarea sirve
para evaluar resúmenes por su utilidad (evaluación extrínseca).

**Supuestos.** Que la calidad de un resumen se juzga por lo que permite hacer a una persona, y que
la historia de una decisión se reconstruye leyendo la serie.

**Fortalezas.** Es el antecedente más cercano en el planteamiento: demuestra que la tarea es real y
que depende de varias reuniones.

**Límites.** Es una evaluación con personas. No dejó un conjunto de datos
reutilizable con las decisiones y sus relaciones, así que no permite medir sistemas automáticos de
forma repetible. Los resúmenes automáticos de reuniones (Zhong et al., 2021; Rennard et al., 2023)
tampoco lo resuelven: condensan lo dicho, pero no registran qué decisión sustituye a cuál.

**Relación con este proyecto.** Se confirma que la serie completa es la unidad natural. Se
reemplaza la auditoría con personas por un conjunto de referencia reutilizable y, sobre él, se mide
si una máquina puede hacer el seguimiento y a qué costo.

## 4. Recuperación aumentada (RAG)

**Qué propone.** Lewis et al. (2020) combinan un modelo de lenguaje con una búsqueda de pasajes: ante
una pregunta se recuperan los fragmentos más parecidos y el modelo redacta la respuesta con ellos.
Es hoy la práctica habitual para consultar documentos.

**Supuestos.** Que la respuesta está contenida en uno o pocos fragmentos y que la similitud con la
pregunta basta para encontrarlos.

**Fortalezas.** No exige preparar los documentos, incorpora contenido nuevo de inmediato y, en la
medida en que cita el pasaje usado, permite verificar la respuesta. Se dispone además de marcos para
evaluarlo: RAGAs (Es et al., 2024) y ARES (Saad-Falcon et al., 2024) miden, entre otras cosas, si la
respuesta se apoya en lo recuperado.

**Límites.** Cada consulta empieza de cero, de modo que nada de lo concluido se conserva. La
relación entre dos pasajes lejanos (que uno revierta al otro) no es propiedad de ninguno de los dos
fragmentos y la similitud no la detecta. Y la unidad es el fragmento, no la decisión
([avance 01](01-jss-problema.md), §2).

**Relación con este proyecto.** RAG es la condición C1: la práctica actual contra la que se compara
todo. Esa decisión de diseño es deliberada: se mide si una base compilada conviene frente a lo que
las organizaciones ya usan, no frente a una línea base debilitada.

## 5. Índices estructurados y grafos de conocimiento construidos con modelos de lenguaje

**Qué propone.** GraphRAG (Edge et al., 2024, *preprint*) y LightRAG (Guo et al., 2025) construyen
primero una estructura, un grafo de entidades y relaciones extraídas por un modelo de lenguaje, y
consultan después esa estructura. La idea es responder preguntas que exigen reunir información
dispersa, que la búsqueda de fragmentos no alcanza.

**Supuestos.** Que el modelo extrae entidades y relaciones con fidelidad suficiente, que la
estructura conserva lo relevante para las preguntas futuras y que el costo de construirla se
compensa al consultar.

**Fortalezas.** Atacan el límite central de RAG: permiten agregar información que no está en un solo
pasaje. LightRAG, además, busca reducir el costo de construcción y de actualización.

**Límites.** Las evaluaciones comparan sistemas completos entre sí. Si el sistema con índice responde
mejor, no se sabe cuánto de la mejora viene de tener la estructura y cuánto de la calidad del modelo
que la construyó; es como comparar dos restaurantes sin saber si la diferencia está en la receta o en
el cocinero. Además, sus grafos modelan entidades y relaciones generales, no decisiones con fecha,
evidencia y estado vigente, y GraphRAG es un *preprint* sin revisión por pares, por lo que se usa
como antecedente y no como evidencia concluyente.

**El patrón «LLM Wiki» y OKF.** La idea de compilar antes de consultar tiene también un origen
fuera de la literatura académica. Karpathy (2026) publicó el patrón «LLM Wiki»: en lugar de buscar en
los documentos originales en cada consulta, como hace RAG, un modelo de lenguaje construye y mantiene
de forma incremental una base de páginas enlazadas entre el usuario y sus fuentes, de modo que el
conocimiento se elabora una vez y se mantiene al día. OKF (Google Cloud, 2026), en su borrador v0.1,
lo formaliza como un formato portable, y es el que usa el instrumento OpenKOS para su representación
persistente. Ambos suponen que mantener la base cuesta poco y que la estructura añadida rinde más de
lo que cuesta producirla y vigilarla. Su fortaleza es plantear con claridad la alternativa a RAG y
un formato para registrar el origen de cada afirmación; su límite es que uno es una propuesta de un
practicante, sin revisión por pares, y el otro un borrador, y que ninguno publica una evaluación
empírica de si compilar conviene frente a recuperar.

**Relación con este proyecto.** Es la familia más cercana a C2. El diseño de tres condiciones
descompone la comparación: C2 frente a C3 aísla el efecto de que la base la construya una máquina
que se equivoca, porque ambas comparten el mismo código de consulta y solo cambian las decisiones y
sus enlaces. C3 frente a C1 es una lectura descriptiva, no preregistrada
([avance 13](13-jss-conclusiones.md), §4). Con ello no se elimina la confusión entre el diseño de
la extracción y la capacidad del modelo, y así se declara. El patrón «LLM Wiki» y OKF explican de
dónde viene la pregunta y por qué el instrumento tiene la forma que tiene; este estudio no los
evalúa como propuestas ni trata de OpenKOS, sino que lo usa como instrumento para medir, bajo
condiciones controladas, si compilar rinde frente a recuperar.

## 6. Extracción de información con modelos de lenguaje y propagación de errores

**Qué propone.** Esta literatura estudia cuán bien extraen información estructurada los modelos de
lenguaje (Dagdelen et al., 2024; Wadhwa et al., 2023; Xu et al., 2024), cómo se construyen grafos de
conocimiento con ellos y cómo se mide el resultado (Mihindukulasooriya et al., 2023; Zhu et al.,
2024). Jarnac et al. (2025) revisan el manejo de la incertidumbre en esa construcción.

**Supuestos.** Que existe un esquema fijo de lo que se quiere extraer, y que la calidad se evalúa
sobre la extracción misma, con textos acotados y entidades bien definidas, como artículos
científicos o relaciones simples.

**Fortalezas.** Muestran que la extracción con modelos de lenguaje es viable y ofrecen bancos de
prueba y taxonomías de error.

**Límites.** Rara vez evalúan una tarea cuya definición es discutida entre personas, como la de
«decisión», ni miden el efecto de la extracción sobre las respuestas finales. Cai y O'Connor (2025,
*preprint*) sí estudian cómo un error de extracción se propaga a todo lo que se calcula después
sobre el grafo, pero en un caso de grafos de afiliación. Zhang y Li (2026, *preprint*) nombran la
«contaminación de memoria» en agentes conversacionales y proponen controlar la admisión de hechos
aislados, no el enlace entre decisiones de reuniones distintas.

**Relación con este proyecto.** Aporta el riesgo que justifica el diseño: un error de extracción se
escribe una vez y se lee en cada consulta. De ahí que el proyecto atribuya cada respuesta errónea a
su etapa de origen (OE4), y que sus resultados se lean junto a esta literatura: la caída de
corrección de C2 a C3 es coherente con la propagación de errores desde la extracción
([avance 13](13-jss-conclusiones.md), §4; pre-informe 02, §7.1), sin que el experimento pruebe por
sí mismo el mecanismo de Cai y O'Connor (2025).

## 7. Conocimiento que cambia con el tiempo

**Qué propone.** Hay trabajos sobre cómo responden los modelos cuando la respuesta depende de la fecha:
StreamingQA (Liska et al., 2022), FreshLLMs (Vu et al., 2024), RealTime QA (Kasai et al., 2023), un
conjunto de preguntas sensibles al tiempo (Chen et al., 2021) y los modelos de lenguaje sensibles al
tiempo de Dhingra et al. (2022). Cai et al. (2023) revisan los grafos de conocimiento temporales, en
que cada hecho lleva su intervalo de validez, y Kulkarni y Michels (2012) distinguen el tiempo en que
algo fue cierto del tiempo en que se registró.

**Supuestos.** Que los hechos se actualizan por el paso del tiempo, con un historial limpio, y que el
desafío es no responder con información vencida.

**Fortalezas.** Dan el vocabulario y los bancos de prueba para evaluar respuestas vigentes frente a
desactualizadas, y la distinción entre tiempo de validez y de registro es directamente aplicable.

**Límites.** Tratan hechos del mundo o noticias, no decisiones internas de un equipo, donde el cambio
ocurre entre reuniones y no queda escrito en ninguna transcripción. Y no miden qué aporta registrar
explícitamente la evolución dentro de una base construida automáticamente.

**Relación con este proyecto.** Sustenta la hipótesis H4: preguntar por la versión vigente exige
saber qué decisión reemplazó a cuál. Se toma la distinción entre tiempo de validez y de registro para
representar que una decisión se tomó en una reunión y se revirtió en otra.

## 8. Memoria organizacional y racionalidad de diseño

**Qué propone.** La gestión estudia desde hace décadas cómo una organización recuerda (Walsh y
Ungson, 1991; Stein, 1995) y cómo olvida (Klammer y Gueldenberg, 2019). En ingeniería de diseño, los
sistemas de racionalidad de diseño, como IBIS (Kunz y Rittel, 1970), registran las alternativas y los
argumentos tras cada decisión. Buckingham Shum y Hammond (1994) y Grudin (1996) preguntan cuánto
cuesta registrar y cuánto se gana. Zhou et al. (2026) usan modelos de lenguaje para generar la
racionalidad de decisiones de arquitectura de software.

**Supuestos.** Que registrar la decisión y su razón vale la pena y que alguien, una persona o ahora
un modelo, hará el registro.

**Fortalezas.** Sitúan el problema en su dimensión organizacional y formulan la pregunta económica
correcta: el costo de capturar frente al beneficio de recordar.

**Límites.** Los enfoques clásicos dependen de que las personas documenten durante el trabajo, lo
que en la práctica se omite; Grudin (1996) evalúa cuándo vale la pena capturar el diseño. El trabajo reciente con modelos de lenguaje (Zhou et al., 2026) genera
la racionalidad de decisiones de arquitectura de software, no extrae decisiones de conversaciones ni las sigue
entre reuniones.

**Relación con este proyecto.** Se retoma la pregunta del costo de registrar, pero se intenta
extraer la decisión de la transcripción y no pedir que alguien la escriba. El proyecto mide, en
tiempo y en corrección, si ese camino automático compensa.

## 9. Evaluación con modelos de lenguaje como jueces, alucinación y atribución

**Qué propone.** Calificar respuestas abiertas a gran escala requiere un juez automático. Zheng et al.
(2023) muestran que un modelo de lenguaje puede calificar las respuestas de otro de manera útil
(LLM-as-a-judge); Wang et al. (2024) y Panickssery et al. (2024) documentan sus sesgos, en
particular que un modelo favorece sus propias respuestas. Ji et al. (2023) y Huang et al. (2025)
clasifican la alucinación, y Rashkin et al. (2023) y Bohnet et al. (2022, *preprint*) definen cómo
medir si una respuesta señala el pasaje que la respalda (atribución).

**Supuestos.** Que el juez automático concuerda con el criterio humano y que la atribución puede
verificarse comparando la respuesta con la fuente citada.

**Fortalezas.** Hacen viable una evaluación amplia y ofrecen definiciones operativas: la distinción
entre inventar algo que contradice la fuente y agregar algo que la fuente no dice, y la noción de
respuesta atribuible.

**Límites.** El juez puede sesgarse y su acuerdo con las personas debe comprobarse en cada dominio.
Ningún banco público mide la calificación de respuestas sobre decisiones de reuniones
([avance 04](04-jss-bibliografia.md), «Trabajos relacionados»).

**Relación con este proyecto.** Se adoptan ambas lecciones: el juez es de una familia de modelos
distinta de la del extractor y una persona verifica una parte de sus veredictos, y una respuesta sin
fuente cuenta como falla. Los límites de esa calibración se declaran en el informe.

## 10. Procedencia y gestión de riesgos

**Qué propone.** La procedencia es el registro de dónde viene cada dato. PROV-O (Lebo et al., 2013)
es el estándar del W3C para expresarla; Singh et al. (2019) la aplican a las decisiones de sistemas
automatizados para poder rendir cuentas de ellas. El marco de riesgos del NIST (Tabassi, 2023)
organiza los aspectos éticos de un sistema de inteligencia artificial.

**Supuestos y límites.** Son marcos generales: dicen qué registrar y qué riesgos considerar, pero no
resuelven cómo extraer decisiones ni miden su efecto en las respuestas. El NIST indica que su marco
está en revisión.

**Relación con este proyecto.** Cada decisión extraída debe llevar su evidencia, por exigencia del
diseño, y el marco del NIST estructura el análisis ético.

## 11. Comparación de los enfoques

| Enfoque | Qué resuelve | Qué deja abierto | Relación con este proyecto |
|---|---|---|---|
| Detección de decisiones en AMI (Hsueh y Moore, 2007a; Fernández et al., 2008; Bui et al., 2009) | Reconocer decisiones dentro de una reunión | Criterio no compartido (acuerdo peor que el azar); sin enlaces entre reuniones | Mide el acuerdo en lugar de suponerlo; agrega el enlace tipado entre reuniones (OE1) |
| Auditoría de decisiones (Murray et al., 2009) | Muestra que reconstruir la historia de una decisión es real y difícil | Sin datos reutilizables ni medición de sistemas automáticos | Construye la referencia reutilizable y mide el seguimiento automático |
| RAG (Lewis et al., 2020) | Responde con fragmentos relevantes, sin preparar los documentos | Sin memoria entre consultas; no ve la relación entre pasajes lejanos; unidad = fragmento | Es la condición C1, la práctica actual |
| Índices estructurados (Edge et al., 2024; Guo et al., 2025) | Reúne información dispersa mediante una estructura previa | Sistemas completos comparados entre sí; no separan estructura y constructor; no modelan decisiones | Condición C2; C3 permite separar el costo de construirla con una máquina |
| Compilar antes de consultar: patrón «LLM Wiki» (Karpathy, 2026) y OKF (Google Cloud, 2026) | Propone mantener una base de páginas enlazadas en lugar de recuperar fuentes en cada consulta, y un formato portable para ella | Propuesta de practicante y borrador, sin revisión por pares ni evaluación empírica; la estructura añadida debe justificar su costo | Origen de la pregunta y del instrumento OpenKOS; el estudio mide si compilar rinde frente a RAG |
| Extracción con modelos de lenguaje y propagación de errores (Dagdelen et al., 2024; Cai y O'Connor, 2025; Zhang y Li, 2026) | Extrae información estructurada; advierte que el error se propaga | Tareas con definición estable; poca medición sobre la respuesta final en este dominio | Atribuye cada error a su etapa de origen (OE4) |
| Conocimiento temporal (Liska et al., 2022; Vu et al., 2024; Cai et al., 2023) | Evalúa respuestas vigentes frente a desactualizadas | Hechos del mundo, no decisiones internas; no mide el aporte de registrar la evolución | Sustenta H4; adopta validez frente a registro (Kulkarni y Michels, 2012) |
| Memoria organizacional y racionalidad de diseño (Walsh y Ungson, 1991; Buckingham Shum y Hammond, 1994; Zhou et al., 2026) | Formula el costo de registrar frente al beneficio de recordar | Depende de que alguien documente; el trabajo con modelos no sigue decisiones entre reuniones | Extrae de la transcripción y mide el costo del camino automático |
| LLM-as-a-judge, alucinación y atribución (Zheng et al., 2023; Wang et al., 2024; Rashkin et al., 2023) | Evaluación amplia con definiciones operativas | Sesgos del juez; sin banco para decisiones de reuniones | Juez de otra familia, verificado por personas; respuesta sin fuente = falla |
| Procedencia y riesgos (Lebo et al., 2013; Singh et al., 2019; Tabassi, 2023) | Marcos para registrar el origen y gestionar riesgos | No resuelven la extracción ni miden su efecto | Evidencia obligatoria en cada decisión; marco ético |

## 12. Por qué este estudio es necesario

Cada pieza del problema tiene antecedentes: reconocer decisiones, reconstruir su historia, indexar
antes de consultar (incluida la propuesta de compilar en lugar de recuperar), extraer con modelos de lenguaje, razonar sobre el tiempo y medir con jueces
automáticos. Lo que falta es la combinación medida con control, y tres hechos lo muestran.

Primero, los estudios de índices estructurados comparan sistemas completos entre sí y no separan el
valor de la estructura del de quien la construye (Edge et al., 2024; Guo et al., 2025). Quien
decide si conviene compilar las decisiones no puede saber cuánto de una mejora se debe a la
estructura y cuánto a un modelo más capaz.

Segundo, el corpus más completo para este terreno, AMI, diseñó una capa de anotación pensada para
enlazar decisiones, `decisionlink`, y la dejó vacía: de las 288 decisiones marcadas en sus 47
archivos de decisiones hay cero enlaces entre ellas, y esa capa solo vincula una decisión con una
frase del resumen de la misma reunión ([avance 01](01-jss-problema.md), §4). Sin referencia no hay
forma de medir el seguimiento entre reuniones.

Tercero, la literatura advierte que el error de extracción se propaga (Cai y O'Connor, 2025; Zhang y
Li, 2026), pero no se encontró en las fuentes revisadas una medición controlada de ese costo para
decisiones de reuniones, ni del aporte específico de representar su evolución en el tiempo.

Este estudio aborda esos tres vacíos con una referencia anotada con enlaces tipados, tres condiciones
que separan estructura de constructor y una atribución del error por etapa. No se afirma novedad
absoluta: la revisión cubre las fuentes reunidas en el [avance 04](04-jss-bibliografia.md), cuyo
alcance es finito, y el propio trabajo de Zhang y Li (2026), de nombre y problema cercanos, se leyó y
no acota esta afirmación porque resuelve la admisión de hechos aislados en chats. El aporte que se
sostiene es más modesto y verificable: una medición controlada, con sus limitaciones declaradas, de
algo que hasta ahora aparecía mezclado.

## Trazabilidad

| Sección de este documento | Fuente que la alimenta |
|---|---|
| 2 a 4 (decisiones en reuniones, seguimiento, RAG) | [Avance 04](04-jss-bibliografia.md), secciones 1 y 2 y «Trabajos relacionados»; [avance 01](01-jss-problema.md), §2 y §3 |
| 5 y 6 (índices estructurados, patrón «LLM Wiki» y OKF, extracción y errores) | Avance 04, secciones 2, 3 y 7; [pre-informe 02](informes/02-jss-pre-informe.md), §2.2 y §7.1; [avance 13](13-jss-conclusiones.md), §4 |
| 7 y 8 (tiempo, memoria organizacional) | Avance 04, secciones 5 y 6; [avance 03](03-jss-objetivos.md), H4 |
| 9 y 10 (jueces, atribución, procedencia) | Avance 04, secciones 4 y 7; [avance 06](06-jss-metodologia.md) |
| 12 (brecha) | [Avance 01](01-jss-problema.md), §4 y §5; pre-informe 02, §2.2 |

La sección «Estado del arte» del informe final se construirá a partir de este documento, condensada a
cinco o seis páginas, y la lámina correspondiente del video final tomará de él la tabla de la
sección 11 y el párrafo de la sección 12.
