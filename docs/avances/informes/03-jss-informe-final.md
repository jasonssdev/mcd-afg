# Compilar o recuperar: una medición controlada del valor de una base persistente de decisiones frente a un RAG convencional

Informe final de la Actividad Final de Graduación III.

| | |
|---|---|
| **Documento** | 03 — Informe final AFG III |
| **Universidad** | Pontificia Universidad Católica de Chile |
| **Programa** | Magíster en Ciencia de Datos |
| **Curso** | MDS 3070, Actividad Final de Graduación III |
| **Autores** | Jason Sepúlveda S., Germán Vega, Gustavo Martínez |
| **Tutor** | Jean Philipe Fuentes Bordagaray |
| **Versión** | 1.2 |
| **Fecha** | 2026-12-31 |
| **Estado** | Borrador para revisión del equipo |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.2 | 2026-12-31 | Precisiones de redacción de la [revisión del equipo](../../entregables/10-gm-propuestas-guion-presentacion-afg3.md) y dos antecedentes recientes (KITE, TMRL). La leyenda de la figura 8 se regeneró desde su fuente. | Que el texto no diga más de lo que la evidencia permite; sin cambios en cifras, veredictos, objetivos ni hipótesis. |
| 1.1 | 2026-12-31 | Figuras en estilo académico (ocho figuras numeradas, con diagrama del ciclo de vida, pie autocontenido y fuente), partición sobre las 358 decisiones (80 de desarrollo y 278 de evaluación), n por estrato en la tabla 7 y referencias alineadas con el [avance 04](../04-jss-bibliografia.md). | Preparar el informe para su revisión con figuras legibles en impresión y sin cifras nuevas. |
| 1.0 | 2026-12-31 | Primer borrador completo del informe final, redactado a partir del [pre-informe 02](02-jss-pre-informe.md) y de los avances [03](../03-jss-objetivos.md), [08](../08-jss-metricas-y-criterio-de-exito.md), [10](../10-jss-confiabilidad-de-la-referencia.md) a [12](../12-jss-resultados-experimento-b.md) y [18](../18-jss-extension-modelos-de-pago.md) a [21](../21-jss-brecha-del-extractor.md), y de los textos de cierre [27](../27-jss-estado-del-arte.md) (estado del arte), [28](../28-jss-discusion.md) (discusión), [29](../29-jss-conclusiones.md) (conclusiones) y [30](../30-jss-trabajo-futuro.md) (trabajo futuro). No se ha enviado. | El informe final de AFG III se entrega el 2027-02-01 y el equipo necesita un borrador completo, con margen de páginas, para revisarlo y completarlo. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero y **debe declarar la evidencia
> que lo motivó**. El historial nunca se reescribe: se agrega una fila. El PDF enviado en
> cada entrega se registra aquí, con su fecha y su versión.

---

## Resumen

En las transcripciones de reuniones, lo que se decidió y cómo cambió entre una reunión y otra queda enterrado en el texto. Este trabajo evalúa si conviene compilar las decisiones en una base persistente que registre su evolución, en lugar de buscar fragmentos de la transcripción cada vez que alguien pregunta (recuperación aumentada, RAG). Se plantea como extracción de decisiones y relaciones temporales más una evaluación comparativa de respuesta a preguntas. Sobre 14 series de cuatro reuniones del corpus público AMI se construyó una referencia humana de 358 decisiones y 46 relaciones (kappa de Cohen de 0,783 en la existencia de relaciones, en cuatro series con doble anotación). Con 11 series de evaluación, un modelo local pequeño y un criterio principal fijado de antemano, se midió la extracción y se compararon cuatro condiciones de respuesta. La extracción encontró 0,308 de las decisiones de la referencia, con precisión de 0,149. La búsqueda de texto respondió mejor que la base automática (corrección total de 0,72 frente a 0,49; en preguntas de evolución, diferencia de −0,38, intervalo de 95 % de −0,61 a −0,14); la extracción fue la causa más frecuente del fallo de la base automática en hechos puntuales (21 de 43 respuestas incorrectas, con repeticiones). Con las decisiones de la referencia humana, en un control descriptivo, la base alcanzó 0,80. Extensiones posteriores y descriptivas, con seis modelos de pago, mejoraron la extracción (recall máximo de 0,71) sin demostrar ventaja de la base. Con un modelo local pequeño, la búsqueda de texto sigue siendo la opción más sólida; el aporte es una medición controlada.

## 1. Introducción

Esta sección presenta el problema, por qué importa y por qué la ciencia de datos puede abordarlo, y anticipa el enfoque y los resultados.

Las organizaciones deciden en reuniones, y casi todas las reuniones se transcriben. Pero una transcripción conserva lo dicho, no lo decidido: una decisión es un pasaje repartido entre varios turnos de conversación y, cuando se revisa en una reunión posterior, el cambio no queda escrito en ninguna transcripción. Quien necesita saber qué se acordó, y qué quedó sin efecto, tiene que releer las reuniones, y ignorar que una decisión fue revertida cuesta tiempo y errores. Es un problema de ciencia de datos porque exige extraer información estructurada desde texto conversacional con modelos de lenguaje, medir esa extracción contra una referencia cuya confiabilidad se pueda cuantificar y comparar alternativas con un diseño experimental y estadística adecuados.

Un caso lo ilustra. En la cuarta reunión de un equipo del corpus AMI (sección 4.1), el resumen oficial afirma que el equipo eliminó el botón «turbo» de un control remoto, pero la transcripción muestra que decidió conservarlo. Quien consulte solo el resumen recibe una respuesta segura, bien redactada y falsa.

La respuesta habitual a «¿qué se decidió sobre X?» es la recuperación aumentada (RAG; Lewis et al., 2020): se buscan los fragmentos más parecidos a la pregunta y un modelo de lenguaje redacta con ellos. La alternativa es compilar las decisiones en una base persistente que registre su evolución. Compilar tiene un costo y un riesgo: un error de extracción se escribe una vez y se lee en cada consulta. Y la evidencia disponible compara sistemas completos sin separar el valor de la estructura del de quien la construye (Edge et al., 2024).

**Objetivos operativos.** Construir la referencia humana con confiabilidad medida, medir cuánto de ella encuentra la máquina, comparar cuatro condiciones de respuesta (sin contexto, búsqueda de texto, base automática y base con decisiones humanas) y atribuir cada error a su etapa de origen.

**Enfoque.** No se entrena ningún modelo: se evalúa el procedimiento completo con que cada condición responde, con modelos de lenguaje ya entrenados que se ejecutan localmente. Los datos son series de cuatro reuniones del corpus público AMI, separadas en desarrollo (donde se ajusta) y evaluación (donde se reporta). La comparación principal, las hipótesis y las reglas de lectura se fijaron antes de ejecutar los experimentos.

**Resultados anticipados.** Con el modelo local pequeño usado, la búsqueda de texto responde mejor que la base construida por la máquina, y la causa más frecuente de fallo es la extracción. Con las decisiones y relaciones de la referencia humana la base responde mucho mejor, lo que indica que el contenido influye. Extensiones posteriores, solo descriptivas, con modelos de pago mejoran la extracción sin demostrar una ventaja de la base.

**Organización del documento.** La sección 2 define el problema, los objetivos y las hipótesis; la 3, la literatura; la 4, el ciclo de vida técnico; la 5, los resultados; las 6 y 7, la discusión y las conclusiones; la 8, la ética; la 9, el trabajo futuro.

### 2.1 El problema como tarea de ciencia de datos

El trabajo combina dos tareas. La primera es una **tarea de extracción de información**: dada una serie de transcripciones ordenadas en el tiempo, obtener el conjunto de decisiones, cada una con el fragmento que la respalda, y las **relaciones temporales** entre decisiones de reuniones distintas. Una relación tiene un tipo (*introduce*, *reafirma*, *refina*, *revierte* o *reemplaza*) y una dirección, que dice cuál decisión revisa a cuál; las tres últimas son relaciones de **evolución**. La segunda es una **evaluación comparativa de respuesta a preguntas**: dada una pregunta sobre la serie, responder con su fuente, o abstenerse si no hay dato, bajo cuatro condiciones que se comparan sobre las mismas preguntas. La extracción se evalúa con precision, recall y F1 contra la referencia humana; la respuesta, con corrección calificada por un juez automático verificado por personas.

### 2.2 Objetivo general y objetivos específicos

**Objetivo general.** Diseñar, implementar y evaluar un método de extracción automática y representación persistente de decisiones organizacionales, incluida su evolución entre reuniones, con modelos de lenguaje de ejecución local, para cuantificar por separado el valor del sistema compilado frente a un RAG convencional, el costo de los errores de su extracción y las condiciones en que el resultado neto supera a ese RAG.

**Tabla 1.** Objetivos específicos, medida, criterio de éxito o de validez y sección de resultados.

| Objetivo específico | Qué se mide | Criterio de éxito o de validez | Resultados |
|---|---|---|---|
| **OE1.** Construir una referencia de decisiones con enlaces de evolución y confiabilidad medida | Kappa de Cohen en existencia, tipo y dirección de las relaciones, por separado | Sin umbral de kappa, por diseño: un valor bajo se reporta como hallazgo. Cumplimiento: referencia para las 14 series, kappa por eje y doble anotación de al menos 25 % de la evaluación | 5.2 |
| **OE2.** Medir la calidad de la extracción automática | Precision, recall y F1 de decisiones (curva sobre el umbral de similitud τ); existencia, tipo y dirección de las relaciones | **No existe criterio de éxito para OE2**: se reporta de forma descriptiva. Validez: concordancia ≥ 0,80 entre la regla de alineación y una revisión manual | 5.3 |
| **OE3.** Medir la utilidad funcional de las condiciones sobre un mismo banco de preguntas | Corrección de la respuesta por estrato de pregunta, con intervalos *bootstrap* | Criterio principal preregistrado: intervalo de 95 % de la diferencia entre base automática y búsqueda de texto en preguntas de evolución por encima de 0. Validez: kappa ≥ 0,70 entre el juez y las personas | 5.4 |
| **OE4.** Atribuir cada error de la base automática a su etapa de origen | Proporción de fallos por extracción, recuperación o síntesis, con reglas fijas | Cada respuesta fallida queda en una sola categoría. Descriptivo, sin umbral | 5.5 |

Los criterios de OE1 y OE2 no incluyen un umbral numérico de «bueno», y el proyecto lo declara así: fijar un kappa o un F1 mínimo sin datos previos habría sido arbitrario, y esas cifras se leen como descripciones, no como aprobaciones.

### 2.3 Hipótesis

Las hipótesis se declararon antes de ejecutar ningún experimento. La principal (H1) es que la base compilada supera al RAG convencional en preguntas de evolución de una decisión, con diferencia pequeña o nula en hechos puntuales; su contraste principal es el criterio de la tabla 1 para OE3 (llamado D16 en el registro del proyecto). Las otras tres: la brecha entre una base con decisiones humanas y una construida por la máquina es mayor en relaciones temporales que en decisiones (H2); la dirección de una relación es un modo de falla dominante, sin mejora proporcional al tamaño del modelo (H3); y el RAG da más respuestas seguras pero desactualizadas (H4). El proyecto declaró además que un resultado contrario al esperado es igualmente publicable: el aporte es la medición, no el sistema.

### 2.4 Alcance y límites

La referencia humana cubre 14 series. Los experimentos formales usan las 11 series de evaluación y un modelo local pequeño, con una corrida por experimento. Los resultados corresponden a este corpus (reuniones actuadas, de un solo dominio) y a esta configuración. Lo que se hizo después de conocer las cifras formales (extensiones de la sección 5.8) es descriptivo y no confirma hipótesis. Quedan fuera de alcance medir el esfuerzo humano de capturar decisiones, desplegar el sistema en una organización y evaluar otros corpus o idiomas.

## 3. Estado del arte

Esta sección revisa los trabajos previos para mostrar qué piezas del problema ya tienen antecedentes, qué supuestos hacen y qué queda sin medir. Cada familia se examina con el mismo esquema: qué propone, qué deja abierto y cómo se relaciona con este trabajo.

### 3.1 Detección y seguimiento de decisiones en reuniones

Hsueh y Moore (2007a, 2007b), Fernández et al. (2008) y Bui et al. (2009) intentaron reconocer automáticamente, en las transcripciones del corpus AMI (reuniones reales grabadas y anotadas; Carletta et al., 2006), los tramos donde se toma una decisión. Muestran que la tarea es tratable, pero suponen que una decisión es una propiedad local de un tramo de conversación, y el criterio de qué es una decisión no era compartido: al comparar las marcas de dos de esos equipos sobre las mismas reuniones, el acuerdo fue peor que el azar (kappa negativo; Fernández et al., 2008). Además, reconocen decisiones dentro de una reunión y no las enlazan con su revisión posterior. Murray et al. (2009) plantean una auditoría en que personas reconstruyen la historia de una decisión leyendo una serie completa de reuniones, el antecedente más cercano en el planteamiento, pero no dejaron un conjunto de datos reutilizable que permita medir sistemas automáticos. Los resúmenes automáticos de reuniones (Zhong et al., 2021; Rennard et al., 2023) condensan lo dicho sin registrar qué decisión sustituye a cuál. De esta familia se toma la lección de que el acuerdo entre anotadores se mide y no se supone, y se cambia la unidad de análisis: la serie completa, con el enlace tipado entre decisiones sucesivas.

### 3.2 Recuperación aumentada

Lewis et al. (2020) combinan un modelo de lenguaje con una búsqueda de pasajes: ante una pregunta se recuperan los fragmentos más parecidos y el modelo redacta con ellos. No exige preparar los documentos, incorpora contenido nuevo de inmediato y, si cita el pasaje, permite verificar la respuesta; hay además marcos para evaluarlo (Es et al., 2024; Saad-Falcon et al., 2024). Supone que la respuesta cabe en uno o pocos fragmentos y que la similitud con la pregunta basta para encontrarlos. Cada consulta empieza de cero, nada de lo concluido se conserva, y la relación entre dos pasajes lejanos (que uno revierta al otro) no es propiedad de ninguno de ellos. Es la condición de comparación: se mide frente a lo que las organizaciones ya usan, no frente a una línea base debilitada.

### 3.3 Índices estructurados, compilar antes de consultar

GraphRAG (Edge et al., 2024) y LightRAG (Guo et al., 2025) construyen primero un grafo de entidades y relaciones extraídas por un modelo de lenguaje y consultan después esa estructura, lo que permite reunir información dispersa que la búsqueda de fragmentos no alcanza. Suponen que el modelo extrae con fidelidad suficiente y que el costo de construir se compensa al consultar. Sus evaluaciones comparan sistemas completos entre sí: si el sistema con índice responde mejor, no se sabe cuánto viene de la estructura y cuánto del modelo que la construyó. Además, sus grafos modelan entidades y relaciones generales, no decisiones con fecha, evidencia y estado vigente, y GraphRAG es un *preprint* sin revisión por pares.

La idea de compilar antes de consultar tiene también un origen fuera de la literatura académica. El patrón «LLM Wiki» (Karpathy, 2026) propone que un modelo de lenguaje construya y mantenga de forma incremental una base de páginas enlazadas entre el usuario y sus fuentes, en lugar de buscar en los documentos originales en cada consulta, y el formato OKF (Google Cloud, 2026), en su borrador v0.1, lo formaliza como un formato portable, que es el que usa el instrumento OpenKOS (sección 4.4). Ambos suponen que mantener la base cuesta poco y que la estructura rinde más de lo que cuesta producirla. Son una propuesta de un practicante y un borrador, sin revisión por pares ni evaluación empírica de si compilar conviene frente a recuperar. Es la familia más cercana a la base automática del estudio, que no evalúa esas propuestas ni OpenKOS como producto: lo usa como instrumento, con dos condiciones que comparten el código de consulta y solo cambian las decisiones y sus enlaces. KITE (Li et al., 2026, *preprint*) trata la recuperación en memoria conversacional como un procedimiento con planes inspeccionables, pero se evalúa en LoCoMo y LongMemEval-S, no en decisiones de reuniones.

### 3.4 Extracción con modelos de lenguaje y propagación de errores

Hay literatura sobre cuán bien extraen información estructurada los modelos de lenguaje (Dagdelen et al., 2024; Wadhwa et al., 2023; Xu et al., 2024), cómo se construyen grafos de conocimiento con ellos y cómo se mide (Mihindukulasooriya et al., 2023; Zhu et al., 2024; Jarnac et al., 2025). Suponen un esquema fijo y textos acotados, y rara vez evalúan una tarea cuya definición discuten las propias personas, como la de «decisión», ni miden el efecto de la extracción sobre las respuestas finales. Cai y O'Connor (2025, *preprint*) estudian cómo un error de extracción se propaga a lo que se calcula después, pero en grafos de afiliación; Zhang y Li (2026, *preprint*) nombran la «contaminación de memoria» en agentes conversacionales y proponen controlar la admisión de hechos aislados, no el enlace entre decisiones de reuniones distintas. De aquí viene el riesgo que justifica el diseño: un error escrito una vez se lee en cada consulta, y por eso el trabajo atribuye cada respuesta errónea a su etapa de origen.

### 3.5 Conocimiento que cambia, memoria organizacional y racionalidad de diseño

Los trabajos sobre respuestas que dependen de la fecha (Liska et al., 2022; Vu et al., 2024; Kasai et al., 2023; Chen et al., 2021; Dhingra et al., 2022) y los grafos de conocimiento temporales (Cai et al., 2023; Kulkarni y Michels, 2012, que distinguen el tiempo en que algo fue cierto del tiempo en que se registró) dan vocabulario y bancos de prueba, pero tratan hechos del mundo, no decisiones internas de un equipo, donde el cambio ocurre entre reuniones y no queda escrito. La memoria organizacional (Walsh y Ungson, 1991; Stein, 1995; Klammer y Gueldenberg, 2019) y los sistemas de racionalidad de diseño (Kunz y Rittel, 1970; Buckingham Shum y Hammond, 1994; Grudin, 1996) formulan la pregunta económica correcta, el costo de capturar frente al beneficio de recordar, pero dependen de que alguien documente; el trabajo reciente con modelos de lenguaje genera la racionalidad de decisiones de arquitectura de software (Zhou et al., 2026), no extrae decisiones de conversaciones. Este trabajo retoma esa pregunta extrayendo la decisión de la transcripción, y mide en tiempo y corrección si ese camino automático compensa. TMRL (Huynh et al., 2026) adapta *embeddings* a la recuperación temporal; este trabajo no entrena modelos ni implementa esa adaptación.

### 3.6 Evaluación con jueces automáticos, atribución, procedencia y riesgos

Calificar respuestas abiertas a gran escala requiere un juez automático. Un modelo de lenguaje puede calificar las respuestas de otro de manera útil (Zheng et al., 2023), pero tiene sesgos, en particular favorecer sus propias respuestas (Wang et al., 2024; Panickssery et al., 2024); la alucinación y la atribución tienen taxonomías y definiciones operativas (Ji et al., 2023; Huang et al., 2025; Rashkin et al., 2023; Bohnet et al., 2022, *preprint*). Ningún banco público mide la calificación de respuestas sobre decisiones de reuniones. De aquí se adoptan dos prácticas: el juez es de una familia de modelos distinta de la del extractor y una persona verifica una parte de sus veredictos, y una respuesta sin fuente cuenta como falla. La procedencia, el registro de dónde viene cada dato (Lebo et al., 2013; Singh et al., 2019), y el marco de riesgos del NIST (Tabassi, 2023) son marcos generales: dicen qué registrar y qué riesgos considerar, no cómo extraer decisiones.

### 3.7 Comparación de los enfoques

**Tabla 2.** Comparación de los enfoques revisados y su relación con este trabajo.

| Enfoque | Qué deja abierto | Relación con este trabajo |
|---|---|---|
| Detección de decisiones en AMI (Hsueh y Moore, 2007a; Fernández et al., 2008; Bui et al., 2009) | Criterio no compartido; sin enlaces entre reuniones | Mide el acuerdo y agrega el enlace tipado entre reuniones |
| Auditoría de decisiones (Murray et al., 2009) | Sin datos reutilizables ni medición de sistemas | Construye la referencia y mide el seguimiento automático |
| RAG (Lewis et al., 2020) | Sin memoria entre consultas; la unidad es el fragmento | Es la condición de comparación |
| Índices estructurados (Edge et al., 2024; Guo et al., 2025) | Sistemas completos comparados; no separan estructura y constructor | Las condiciones de base automática y humana separan el costo de construirla con una máquina |
| «LLM Wiki» y OKF (Karpathy, 2026; Google Cloud, 2026) | Propuesta y borrador, sin revisión por pares ni evaluación empírica | Origen de la pregunta y del instrumento; se mide si compilar rinde |
| Extracción con modelos y propagación de errores (Dagdelen et al., 2024; Cai y O'Connor, 2025; Zhang y Li, 2026) | Tareas de definición estable; poca medición sobre la respuesta final | Atribuye cada error a su etapa de origen |
| Memoria conversacional y recuperación temporal (Li et al., 2026; Huynh et al., 2026) | Otras tareas y bancos (LoCoMo, LongMemEval-S); no decisiones ni enlaces de reuniones | Antecedentes recientes; no se trasladan sus puntuaciones |
| Conocimiento temporal y memoria organizacional (Liska et al., 2022; Walsh y Ungson, 1991; Zhou et al., 2026) | Hechos del mundo; depende de que alguien documente | Extrae de la transcripción y mide el costo del camino automático |
| Jueces, atribución y riesgos (Zheng et al., 2023; Rashkin et al., 2023; Tabassi, 2023) | Sesgos del juez; sin banco para decisiones de reuniones | Juez de otra familia verificado por personas; respuesta sin fuente es falla |

### 3.8 La brecha que aborda el trabajo

Cada pieza del problema tiene antecedentes: reconocer decisiones, reconstruir su historia, indexar antes de consultar, extraer con modelos de lenguaje, razonar sobre el tiempo y medir con jueces automáticos. Lo que falta es la combinación medida con control, y tres hechos lo muestran. Primero, los estudios de índices estructurados no separan el valor de la estructura del de quien la construye (Edge et al., 2024; Guo et al., 2025); quien decide si conviene compilar no puede saber cuánto de una mejora se debe a la estructura y cuánto a un modelo más capaz. Segundo, AMI diseñó una capa de anotación para enlazar decisiones y la dejó vacía: de las 288 decisiones marcadas en sus 47 archivos de decisiones hay cero enlaces entre ellas, y esa capa solo vincula una decisión con una frase del resumen de la misma reunión; sin referencia no hay forma de medir el seguimiento entre reuniones. Tercero, la literatura advierte que el error de extracción se propaga (Cai y O'Connor, 2025; Zhang y Li, 2026), pero no se encontró una medición controlada de ese costo para decisiones de reuniones ni del aporte de representar su evolución en el tiempo. El trabajo aborda esos vacíos con una referencia con enlaces tipados, condiciones que separan estructura de constructor y una atribución del error por etapa. No afirma novedad absoluta: la revisión cubre las fuentes reunidas, de alcance finito. Los trabajos recientes sobre memoria conversacional estructurada y recuperación temporal (Li et al., 2026; Huynh et al., 2026) refuerzan la actualidad de la pregunta, pero sus tareas y diseños son distintos.

## 4. Resumen técnico del proyecto (ciclo de vida)

Esta sección describe, en el orden del ciclo de vida, cómo se obtuvieron los datos, se construyó la referencia, se definieron las condiciones, se fijaron las métricas y se validó la medición, para juzgar si los resultados de la sección 5 se sostienen. La figura 1 resume el recorrido.

### 4.1 Datos: origen, permisos y partición

Los datos son el AMI Meeting Corpus (Carletta et al., 2006): unas 100 horas de reuniones grabadas en tres centros europeos, ES (Edimburgo), IS (Idiap) y TS (TNO), cerca de dos tercios con un escenario en que un equipo de cuatro personas, cada una con un rol asignado, diseña un control remoto en cuatro reuniones consecutivas. Ese bloque es una **serie**, la unidad con que se elige y se anota, porque la evolución de una decisión solo se observa dentro de la misma serie. La licencia es CC BY 4.0, que permite usar y redistribuir citando la fuente (AMI Meeting Corpus, s.f.); se verificó en la página oficial y no en los artículos del corpus, que describen un régimen anterior más restrictivo. Los participantes están anonimizados y no se intenta reidentificarlos.

![Ciclo de vida del estudio: corpus AMI dividido en desarrollo y evaluación, extracción automática y referencia humana, cuatro condiciones, generador y juez, métricas y resultados](../../entregables/figuras/informe-ciclo-de-vida.png)

**Figura 1.** Ciclo de vida del estudio. El corpus AMI (14 series, 56 reuniones, 358 decisiones) se divide en 3 series de desarrollo (80 decisiones), donde se ajusta y congela la configuración, y 11 series de evaluación (278 decisiones), donde se reportan los resultados. C1 (azul) es la línea base; el juez automático se verificó contra personas (kappa de 0,807). Fuente: cuaderno 42; `config/corpus.toml` y avance 10.

Una **decisión** es una frase del apartado «Decisiones» del resumen que se redactó a mano para cada reunión, y su evidencia son los actos de diálogo (los enunciados anotados en la transcripción) enlazados a ella. De 33 series completas se seleccionaron 14, equilibradas por sitio y, dentro de cada sitio, las de más decisiones: 56 reuniones, 343 frases candidatas de decisión y 3.071 pares entre reuniones. Las personas anotaron en español y la referencia se tradujo al inglés para compararla, texto con texto, con lo que la máquina extrae de las transcripciones. Tras el etiquetado humano, la referencia final tiene **358 decisiones** y **46 relaciones**.

**Tabla 3.** Partición de las 14 series por uso. Unidades contadas: series, reuniones, decisiones de la referencia final (358) y relaciones entre decisiones (46); el porcentaje es la parte de cada partición sobre el total de su columna. Las preguntas son del banco del Experimento B, no de la referencia.

| Partición | Series | Reuniones | Decisiones de la referencia | Relaciones | Preguntas |
|---|---|---|---|---|---|
| Desarrollo | 3 (21,4 %) | 12 (21,4 %) | 80 (22,3 %) | 9 (19,6 %) | 21 de calibración |
| Evaluación | 11 (78,6 %) | 44 (78,6 %) | 278 (77,7 %) | 37 (80,4 %) | 99 validadas |
| Total | 14 | 56 | 358 | 46 | — |

Los 358 resultan de 343 − 49 descartadas − 24 reemplazadas + 88 decisiones hijas; por eso el reparto de decisiones (22,3 % y 77,7 %) difiere levemente del de las frases candidatas (22,4 % y 77,6 %).

La partición no es de entrenamiento y prueba, porque nada se entrena: separa los datos donde se toman decisiones de diseño (desarrollo: línea base, umbral de similitud y punto de operación de un filtro) de los datos donde se reportan resultados (evaluación, con 4 series de ES, 4 de IS y 3 de TS). Todo lo ajustado en desarrollo se congeló antes de tocar la evaluación. Dos series de desarrollo ya se habían leído en un piloto y no servían como datos limpios; se sumó una tercera para cubrir los tres sitios. **Fuga declarada:** dos umbrales con que el motor de extracción parte las fuentes largas se fijaron en agosto de 2026 con mediciones sobre una serie de evaluación; lo medido fue si la llamada al modelo colapsaba, no si lo extraído coincidía con la referencia. La fuga se reconoce sin afirmar que la corrección se optimizó sobre la evaluación ni que la separación esté libre de excepciones.

*Decisión ética.* De las series de evaluación solo se publican identificadores y cifras agregadas, nunca texto de decisiones, respuestas ni transcripciones. Es una decisión del proyecto que protege la integridad de la evaluación y evita republicar contenido de personas anonimizadas.

### 4.2 Calidad de los datos y análisis exploratorio

A partir de los metadatos del corpus se construyó un conjunto tabular de reuniones, hablantes y decisiones con 77 variables. Solo tres tienen celdas vacías: hora de inicio (32 de 56 reuniones, 57,1 %), lengua materna (64 de 224 hablantes, 28,6 %) y evidencia de la decisión (26 de 343, 7,6 %); los dos primeros son faltantes estructurales. No se imputó nada: estimar la evidencia de una decisión fabricaría un respaldo inexistente. Hay 4 frases idénticas y 8 casi idénticas, siempre en reuniones consecutivas (decisiones reafirmadas), y cuatro métodos de detección de valores extremos marcaron 15 de las 56 reuniones, que se conservaron con una marca. La mediana de decisiones por reunión es 3,5 en la primera y de 6,5 a 8,0 en las siguientes, y la proporción de frases sin evidencia sube de 0 % en la primera al 11,5 % en la cuarta. Una serie completa ocupa entre 1,6 y 2,8 veces la ventana de contexto del generador (12.288 tokens), por lo que hay que segmentar o recuperar contexto.

**Sesgo por rol de la fuente.** Cada participante tiene un rol: jefe de proyecto (PM), diseñador industrial (ID), experto en marketing (ME) y diseñador de interfaz (UI). El PM respalda casi la mitad de las decisiones, en los tres sitios (figura 2). Los resultados se publican por rol, solo como agregados (sección 8).

![El jefe de proyecto enuncia casi la mitad de las decisiones, en los tres sitios](../../entregables/figuras/eda-decisiones-por-rol.png)

**Figura 2.** Porcentaje de los actos de diálogo que respaldan decisiones, por rol (izquierda, 685 actos en las 14 series), y porcentaje atribuido al PM en cada sitio de grabación (derecha). La línea punteada es el reparto uniforme. Unidad: porcentaje de actos de diálogo. Fuente: las 14 series de la referencia (cuaderno 24).

El PM respalda el 47,0 % de los actos, casi el doble de un reparto uniforme; siguen ID (22,8 %), ME (15,3 %) y UI (14,9 %), y en cada sitio el PM se mantiene entre 44 % y 50 %.

**El filtro léxico.** Para construir la referencia de relaciones hay que comparar cada decisión con las de las otras reuniones de su serie: 3.071 pares, casi todos sin relación entre sí, unas 77 horas de anotación. Un filtro léxico (*blocking*) conserva los pares que comparten al menos 2 palabras de contenido y alcanzan un *overlap coefficient* de al menos 0,30, la fracción de palabras de la frase más corta que aparece en la otra. Quedan 92 pares (3,0 %, unas 2,3 horas). Se prefirió esa medida al índice de Jaccard porque una reversión suele ser una frase breve que apunta a una decisión extensa y Jaccard la penaliza. Todo filtro así deja fuera relaciones reales: en una muestra de 200 pares rechazados, su *recall* estimado es 0,407 (intervalo de Wilson al 95 % de 0,245 a 0,596), con sesgo contra las frases muy cortas. Por eso la referencia de relaciones se declara incompleta: no es el universo de relaciones del corpus.

### 4.3 Construcción de la referencia humana

Las etiquetas las ponen personas, nunca un modelo: si lo hiciera, la base con decisiones humanas tendría errores de extracción por construcción y la brecha con la automática dejaría de medir algo. Los modelos solo proponen candidatos y calculan acuerdo. Cada relación lleva una etiqueta de un conjunto cerrado (*introduce*, *reafirma*, *refina*, *revierte*, *reemplaza* o no relacionada) y evidencia obligatoria: el anotador señala el pasaje exacto que la respalda. El trabajo se hizo en tres fases, porque una guía mal calibrada mide a la guía y no a la referencia: calibración de la guía sobre dos series de desarrollo, que no se reportan; doble anotación independiente de cuatro series de evaluación (36,4 % de la evaluación), con una tercera persona que resuelve cada desacuerdo y deja escrita la razón; y anotación individual de las series restantes. La confiabilidad medida se presenta en la sección 5.2.

### 4.4 Condiciones, modelos y justificación

No se entrena ningún modelo: se evalúa el procedimiento completo con que cada condición responde (qué recupera, cómo lo representa y cómo redacta). Los modelos ya entrenados se ejecutan localmente con Ollama, versión 0.32.9 (Ollama, 2026). OpenKOS (Sepúlveda, 2026), en su versión 0.7.0 para los experimentos formales, es el instrumento que compila y consulta la base: es un programa de código abierto desarrollado antes por un integrante del equipo, no un aporte de este trabajo. La **base compilada** se construye reunión por reunión: el extractor lee cada transcripción en orden cronológico y escribe objetos con procedencia (decisiones, conceptos, eventos, proyectos y fuentes), cada uno con el fragmento que lo respalda, y al alinear las decisiones de reuniones sucesivas escribe los enlaces entre ellas.

**Tabla 4.** Condiciones de respuesta. Las cuatro usan el mismo generador y reciben las mismas preguntas.

| Condición | Qué recibe el modelo para responder | Papel |
|---|---|---|
| C0 | Responde sin recuperar contexto | Referencia descriptiva |
| C1 | Recupera hasta cinco fragmentos de la transcripción mediante búsqueda híbrida y responde en una llamada | **Línea base** (RAG convencional) |
| C2 | Recupera objetos de la base compilada por la máquina; OpenKOS comprueba si el contexto alcanza antes de responder | Propuesta evaluada |
| C3 | Aplica la consulta de C2 a una copia de su base en que las decisiones y sus enlaces son los de la referencia humana; los demás objetos siguen siendo los de la máquina | Control con decisiones de referencia |

Comparar C1 con C2 es comparar dos sistemas completos, porque cambian la representación y el procedimiento de respuesta. Comparar C2 con C3 mantiene la consulta y mide el efecto conjunto de sustituir las decisiones y sus enlaces. C3 es un control descriptivo y no un techo teórico: sus conceptos, eventos y fuentes siguen siendo los de la extracción automática, y recibe la referencia de la que salieron las preguntas. Permite afirmar que el contenido influye, no que se aísle el efecto de la estructura.

**Tabla 5.** Modelos por rol, con el fundamento de la elección.

| Rol | Modelo | Fundamento |
|---|---|---|
| Generador de respuestas (C0 a C3) | Qwen3 8B (Qwen Team, 2025) | Local; modelo por defecto de OpenKOS; el mismo en las cuatro condiciones |
| Extractor de la base (C2, C3) | Qwen3 8B, con una pasada dedicada a decisiones | Es el modelo del producto evaluado; en un tamizaje de cuatro modelos en desarrollo, uno de 27 mil millones mejoró el F1 con mayor tiempo y se descartó por costo |
| *Embeddings* (recuperación y alineación) | BGE-M3 (Chen et al., 2024) | Multilingüe; adoptado por OpenKOS por su fiabilidad en documentos largos |
| Verificación de suficiencia (C2, C3) | Gemma 4 26B-A4B (Google DeepMind, s.f.) | Empaquetado en OpenKOS; C1 no tiene este paso |
| Juez automático | gpt-oss 20B (OpenAI, 2025) | Kappa de 0,951 con personas y consistencia de 0,952 ante el orden de las respuestas, con latencia de 3,2 s, en 42 respuestas de calibración; familia distinta de la del generador para limitar la autopreferencia (Panickssery et al., 2024; Wang et al., 2024; Zheng et al., 2023) |

Los parámetros se fijaron por diseño: temperatura de 0,1 en el generador y 0,0 en el juez, semilla 42, ventana de 12.288 tokens y tres repeticiones por pregunta. El generador y el extractor son un modelo pequeño (8 mil millones de parámetros), el que un equipo podría ejecutar en un computador propio, por el requisito de ejecución local (sección 8).

### 4.5 Métricas, regla de decisión y línea base

OE1 se mide con kappa de Cohen (Cohen, 1960), que descuenta el acuerdo esperado por azar: 0 es azar y 1 es acuerdo total. OE2 se mide con **precision** (qué parte de lo extraído está en la referencia), **recall** (qué parte de la referencia se encontró) y **F1** (un número que combina ambos). Una decisión extraída se alinea con una de referencia cuando la similitud coseno entre sus *embeddings* alcanza un umbral τ = 0,70; se comprobó la sensibilidad a 0,75 y 0,80. Las relaciones se miden por existencia, tipo y dirección. OE3 se mide con la corrección de la respuesta calificada por el juez, por estrato de pregunta: hecho puntual (E1), estado vigente (E2), evolución (E3) y sin respuesta (E4); una abstención es incorrecta en E1 a E3 y correcta en E4. OE4 usa reglas fijas aplicadas en orden que asignan cada respuesta fallida a una sola categoría.

La comparación principal, fijada antes de correr, es la diferencia de corrección entre C2 y C1 en E3, con un intervalo *bootstrap* de 95 % (10.000 remuestreos pareados por pregunta; en la extracción, por reunión). La serie es la unidad de selección y partición; los intervalos no modelan por separado la dependencia dentro de una serie. H1 se respalda si todo el intervalo queda por encima de 0; si incluye 0, la comparación es no concluyente; si queda por debajo, la dirección es contraria a la hipótesis. El equipo redactó el banco de 99 preguntas (25 por estrato y 24 en E3) a partir de la referencia humana de las 11 series de evaluación, con respuesta esperada y evidencia.

**Línea base.** C1 es la línea base porque resuelve la misma tarea sobre las transcripciones con búsqueda léxica y semántica ajustada en desarrollo. Segmenta con un divisor recursivo por caracteres (LangChain, 2026): se evaluaron 32 configuraciones de tamaño de fragmento, solapamiento y número de fragmentos sobre las 17 preguntas de una serie de desarrollo que tienen evidencia de referencia, con una regla fijada de antemano y el mismo presupuesto de texto que en C2, y ganó la de fragmentos de hasta 1.200 caracteres sin solapamiento y cinco fragmentos recuperados. C0 describe al generador sin contexto.

### 4.6 Validación de la medición

Antes de leer los resultados hay que saber si las mediciones son confiables. Hay tres comprobaciones. Primero, la regla automática de alineación se contrastó con la revisión manual de una persona sobre 100 pares (50 que la regla empareja y 50 que descarta), con un criterio de concordancia de al menos 0,80. Segundo, el juez se eligió en desarrollo entre tres candidatos, con seis requisitos fijados antes de correr (dos los cumplieron y uno no), y su calibración inicial (42 respuestas, kappa de 0,951) fundamenta esa elección sin sustituir la validación posterior. Tercero, tras la corrida, una persona verificó a ciegas el 20 % aproximado de las respuestas, una muestra estratificada de 240 (60 por condición), sin ver la condición ni el veredicto del juez, con un kappa mínimo de 0,70 por etiqueta. Un control nulo, que cruza lo extraído de una serie con la referencia de otra, da el piso del azar para la extracción.

### 4.7 Uso, ejecución y reproducibilidad

El sistema evaluado se ejecuta de punta a punta en un computador personal: los tiempos se midieron en un MacBook Pro de 16 pulgadas (2024) con chip Apple M4 Pro y 48 GB de memoria unificada, con macOS 27. El proyecto no es un producto desplegado: la etapa de uso muestra que el procedimiento corre localmente y mide su costo; las condiciones para llevarlo a una organización están en la sección 6.5. El código, los cuadernos de análisis y las tablas de resultados están en el repositorio público del proyecto, https://github.com/jasonssdev/mcd-afg (Sepúlveda, Vega y Martínez, 2026), y el instrumento, en https://github.com/jasonssdev/openkos. Cada decisión de diseño se registró antes de la corrida correspondiente y cada cifra remite a un avance del repositorio (Anexo A).

### 4.8 Extensión con modelos de pago y chequeo de suficiencia

Después de conocer las cifras formales se hicieron cuatro análisis adicionales, descriptivos, que responden a observaciones sobre el pre-informe. **Modelos de pago:** la extracción de la base se repitió con seis modelos de pago, dos de cada uno de tres laboratorios, sobre las mismas 11 series con tres repeticiones y el mismo ajuste de razonamiento bajo, para no favorecer a un laboratorio. Un modelo «mejora» solo si su recall supera al de la línea base con certeza (intervalo de la diferencia por encima de 0, con 99,17 % por comparar seis modelos) y su precisión no cae más de 0,05. Se repitió el Experimento B solo con C2 y cada extractor, con el mismo generador y juez, y se corrió el modelo local en la versión 0.7.3 de OpenKOS para comprobar que el cambio de versión no explicara diferencias. **Chequeo de suficiencia:** se comparó C2 y C3 con el chequeo activo y apagado, con una regla de cuatro veredictos fijada antes de ver respuestas. **Sesgo por rol y brecha del extractor:** se combinó la participación de cada rol con lo que recupera la extracción formal y se proyectó cuánto tendría que mejorar la extracción para igualar a la búsqueda de texto.

*Decisión ética.* Fue la primera vez que las transcripciones (del corpus público) se enviaron a terceros; se declaró y acotó a esta extensión (sección 8).

## 5. Resultados

Esta sección reporta lo que se midió, objetivo por objetivo, para que cada conclusión de la sección 7 remita a una cifra. Primero se presentan los resultados **formales**, de corridas definidas antes de ver los datos (un modelo local pequeño, una corrida por experimento sobre las 11 series de evaluación); después, por separado, las **extensiones posteriores**, que se hicieron con series ya conocidas y por eso solo describen. Como se usó un solo modelo, los intervalos describen la variación entre reuniones o preguntas, no entre modelos. Todas las cifras son agregados sobre series de evaluación.

### 5.1 Lectura de las cifras

La corrección es la fracción de respuestas correctas según el juez, promediada sobre tres repeticiones de cada pregunta; los intervalos son de 95 % por *bootstrap* salvo que se indique otra cosa.

### 5.2 Confiabilidad de la referencia (OE1)

En las cuatro series de evaluación con doble anotación, dos personas anotaron por separado y una tercera resolvió los desacuerdos (figura 3).

![Kappa de Cohen y acuerdo simple por pregunta de anotación: existencia 0,783 con 37 pares, tipo 0,554 con 18 pares y dirección indefinida con 37 pares](../../entregables/figuras/informe-acuerdo-oe1.png)

**Figura 3.** Acuerdo entre anotadores en las 4 series de evaluación con doble anotación (fase 2): kappa de Cohen (izquierda) y porcentaje de pares con la misma etiqueta (derecha) para existencia (37 pares), tipo (18) y dirección (37). La dirección no tiene kappa porque las dos personas marcaron siempre la misma. Fuente: cuaderno 42 y tabla `agreement-pooled.csv`.

Las dos personas coinciden en si dos decisiones están enlazadas (kappa de 0,783; acuerdo de 89,2 % en 37 pares) y menos en el tipo de enlace (kappa de 0,554; 72,2 % en los 18 pares que ambas enlazaron): sustancial y moderado en la escala de lectura de Landis y Koch (1977). En la dirección, ambas marcaron la misma en los 37 pares y, con un solo valor posible, el kappa no existe. La dificultad humana está en la frontera entre tipos, no en detectar el vínculo. En la evaluación hay 278 decisiones y 37 relaciones, de las que 24 son de evolución (*refina*, *revierte* o *reemplaza*). De las 14 series, 6 tienen referencia adjudicada tras doble anotación (4 de las 11 de evaluación) y 8 tienen un solo anotador (7 de evaluación); esa parte no tiene medida de acuerdo. En el diagnóstico de qué frases son decisiones, el acuerdo simple fue de 81,1 % y el kappa de −0,054, porque casi todas las frases son decisiones para ambas personas y el azar explica casi todo el acuerdo. Los kappas de 0,783 y 0,554 miden existencia y tipo de enlace en las cuatro series con doble anotación y no certifican la exhaustividad de decisiones o relaciones; el diagnóstico de decisiones, condicionado por la prevalencia, no los invalida ni los reemplaza.

### 5.3 Extracción automática (OE2, Experimento A)

Se extrajo con el generador en las 11 series con 3 repeticiones (33 corridas completas, sin errores). Con el criterio principal (τ = 0,70), la máquina encuentra cerca de 3 de cada 10 decisiones de la referencia y solo cerca de 1,5 de cada 10 de lo que extrae coincide con ella (tabla 6).

**Tabla 6.** Precision, recall y F1 de decisiones, totales de las 33 corridas (intervalo de 95 % por remuestreo de reuniones), según el umbral de similitud τ. Evaluación, 11 series.

| τ | Lectura | Precision | Recall | F1 |
|---|---|---|---|---|
| 0,70 | principal | 0,149 [0,117; 0,184] | 0,308 [0,247; 0,373] | **0,201** [0,161; 0,240] |
| 0,75 | sensibilidad | 0,100 | 0,206 | 0,134 |
| 0,80 | sensibilidad | 0,050 | 0,104 | 0,068 |

La medida es estable entre repeticiones (F1 de 0,201 ± 0,003) y supera el piso del azar: el control nulo cubre el 13,8 % de la referencia con τ = 0,70. Entre series el F1 va de 0,130 a 0,260, con intervalos amplios, y por rol el recall va de 0,128 (UI) a 0,347 (PM). La precision baja no se interpreta como «la máquina inventa»: una decisión que no figura en la referencia puede ser un error o una decisión real que las personas no registraron.

**Relaciones.** Las 37 relaciones de la referencia, buscadas en cada una de las 3 repeticiones, dan 111 ocasiones de encontrar un enlace (37 enlaces por 3 repeticiones, no 111 relaciones distintas). De extremo a extremo se encuentra 1 de cada 10 (11 de 111; recall de 0,099). Casi toda la pérdida viene de antes: un enlace solo puede encontrarse si se hallaron sus dos decisiones, y eso ocurre en 24 de las 111; entre esas 24, la máquina encuentra 11 (recall de 0,458; precision de 0,407). En los 11 acertó la dirección en todos y el tipo en 6, o en 3 si *revierte* y *reemplaza* se cuentan como etiquetas distintas.

**Validez de la medición.** La concordancia entre la regla de alineación y la revisión manual de 100 pares fue de 0,825 y cumple el criterio de 0,80; el acuerdo simple fue de 90 de 100 y el kappa de 0,800. De los 10 desacuerdos, 7 son pares que la regla descarta y la persona empareja, así que las cifras quedan algo por debajo de lo real; el tamaño de ese sesgo no está medido.

### 5.4 Respuesta a preguntas (OE3, Experimento B)

Se hicieron 99 preguntas (25 en E1, 25 en E2, 24 en E3 y 25 en E4), cada una a las 4 condiciones con 3 repeticiones (1.188 registros, ninguno con error), calificadas por el juez (tabla 7 y figura 4).

**Tabla 7.** Corrección (fracción de respuestas correctas) por condición y estrato, con intervalo de 95 % en el total. Evaluación, 99 preguntas (n por estrato: E1, 25; E2, 25; E3, 24; E4, 25). La línea base es C1.

| Condición | E1 (n = 25) | E2 (n = 25) | E3 (n = 24) | E4 (n = 25) | Total (n = 99) [IC 95 %] |
|---|---|---|---|---|---|
| C0 (sin contexto) | 0,17 | 0,04 | 0,01 | 0,40 | 0,16 [0,09; 0,23] |
| **C1 (línea base, búsqueda de texto)** | 0,72 | 0,64 | 0,54 | 0,96 | 0,72 [0,63; 0,80] |
| C2 (base automática) | 0,43 | 0,35 | 0,17 | 1,00 | 0,49 [0,39; 0,58] |
| C3 (base con decisiones humanas) | 0,72 | 0,76 | 0,71 | 1,00 | 0,80 [0,72; 0,87] |

*Estratos:* E1, hecho puntual; E2, estado vigente; E3, evolución; E4, sin respuesta (lo correcto es abstenerse; C2 y C3 lo hacen siempre, de modo que ese 1,00 no mide capacidad de responder).

![Corrección por condición y estrato, con intervalo de 95 %](../../entregables/figuras/informe-correccion-por-estrato.png)

**Figura 4.** Proporción de respuestas correctas por condición (C0 a C3) y estrato de pregunta (E1 a E4), con intervalo de 95 % (n = 25, 25, 24 y 25 preguntas, cada una con 3 repeticiones). Evaluación, 11 series. La línea base es C1. Fuente: cuaderno 42 y tabla `final-b-cells.csv`.

**El criterio principal no se respalda** (figura 5). La diferencia C2 − C1 en E3 es −0,38 (−0,375 sin redondear; restar las cifras ya redondeadas de la tabla 7 da −0,37) y su intervalo de 95 % va de −0,61 a −0,14: queda por completo por debajo de 0, es decir, la dirección es la contraria a la esperada y C1 supera a C2. Lo mismo ocurre en hechos puntuales (−0,29 [−0,49; −0,08]), en estado vigente (−0,29 [−0,51; −0,08]) y en el total (−0,23 [−0,33; −0,13]). H1 no se respalda para C2. Parte de la brecha de C2 es abstención: se abstiene en 36 %, 51 % y 71 % de sus respuestas en E1, E2 y E3, y cuentan como incorrectas.

**Las demás hipótesis** (tabla 8). H2 queda sin respuesta: la brecha C3 − C2 es de 0,54 en E3 y de 0,29 en E1, y la diferencia entre ambas (0,25) tiene un intervalo que incluye 0. H3 se mide en el Experimento A: de los 11 enlaces detectados, ninguno tiene la dirección equivocada (cota superior de Wilson al 95 %: 0,259) y 5 tienen el tipo equivocado; son pocos casos y una sola escala de modelo, así que no se evalúa la cláusula sobre el tamaño. H4 no es evaluable: en los 42 ítems de la muestra de verificación en que el juez calificó si la respuesta estaba desactualizada, ni el juez ni las personas marcaron ninguna; cero detecciones no prueban ausencia del riesgo. C3 y C1 tienen la misma media redondeada en E1 (0,72), lo que no demuestra equivalencia, y C3 la supera en valor numérico en E2 y E3; esa comparación no se preregistró y es descriptiva.

*Decisión ética.* El resultado contrario al esperado se reporta como tal, no como «inconcluso», y el 1,00 de E4 se acompaña de su lectura.

**Validez del juez.** El verificador humano revisó a ciegas 240 respuestas; es la validación formal, distinta de la calibración inicial (sección 4.6). El kappa de corrección (0,807) supera el umbral de 0,70; el de evidencia respaldada (0,438) queda por debajo y la limita a una lectura descriptiva. El desglose por condición es exploratorio: en C0 el acuerdo es el menor (0,484) y el juez da menos respuestas correctas que la persona (16,7 % frente a 28,3 %), así que las diferencias frente a C0 podrían estar sobreestimadas; el criterio principal y H2 no la usan.

![Diferencias pareadas de corrección C2 − C1 y C3 − C2 por estrato y en el total, con intervalo de 95 %](../../entregables/figuras/informe-diferencias-pareadas.png)

**Figura 5.** Diferencias pareadas de corrección (C2 − C1 y C3 − C2) por estrato y en el total, con intervalo de 95 %; la línea vertical marca la diferencia nula y el rombo rojo, el contraste primario preregistrado (E3). Evaluación, 11 series; n = 25, 25, 24 y 25 preguntas por estrato y 99 en el total. Fuente: cuaderno 42 y tabla `final-b-paired.csv`.

### 5.5 Atribución del error (OE4)

El juez marcó 43 respuestas de C2 como incorrectas en E1, contando las tres repeticiones. La extracción fue la etapa más frecuente, con 21 casos (48,8 %), seguida de la recuperación y la síntesis, con 11 cada una (25,6 %) (figura 6). De los 43 casos, 40 los etiquetó una persona (21 de extracción, 11 de recuperación y 8 de síntesis) y 3 los atribuye a la síntesis una regla automática que compara palabras, no significados. Es la categoría individual más frecuente de este análisis, no la mayoría de los errores del proyecto ni una causa aislada.

![Etapa de origen de las 43 respuestas incorrectas de la base automática en hechos puntuales](../../entregables/figuras/informe-causas-error.png)

**Figura 6.** Etapa de origen de las 43 respuestas incorrectas de la base automática (C2) en hechos puntuales (E1), contando 3 repeticiones de 25 preguntas. Evaluación, 11 series. Fuente: cuaderno 42 y tabla `final-oe4-stages.csv`.

### 5.6 Costo y latencia

Son tiempos de pared (tiempo transcurrido medido con el reloj) de un solo equipo (sección 4.7); no se registraron tokens ni memoria. El tiempo promedio por consulta es de 4,2 s en C0, 5,7 s en C1 (línea base), 15,3 s en C2 y 14,5 s en C3; C2 tarda unas 2,7 veces lo que C1, y el juez tarda 6,3 s por respuesta. Extraer las once series (tres repeticiones) tomó 11,8 horas y compilar la base de una repetición, 3,9 horas. El diseño suponía que, tras construir la base, cada consulta costaría menos que una RAG y la inversión se recuperaría con el uso. No ocurrió: una consulta a la base es más lenta que una de texto, así que no hay amortización en tiempo bajo este montaje (el punto de equilibrio **no existe**); no es costo económico total, energético ni humano.

### 5.7 Veredictos sobre las hipótesis

**Tabla 8.** Veredicto de cada hipótesis con el montaje formal.

| Hipótesis | Qué afirma | Resultado | Veredicto |
|---|---|---|---|
| Criterio principal | C2 supera a C1 en E3 | −0,38 [−0,61; −0,14] | **No respaldado**, con dirección contraria |
| H1 | C2 y C3 superan a C1 en E3, con diferencia pequeña o nula en E1 | También por debajo en E1 (−0,29); C3 frente a C1 sin contraste preregistrado | **No respaldada para C2** |
| H2 | La brecha C3 − C2 es mayor en relaciones que en decisiones | Diferencia de 0,25 [−0,04; 0,54] | **No concluyente** |
| H3 | La dirección es un modo de falla dominante, sin mejora con el tamaño del modelo | 0 de 11 enlaces con la dirección equivocada; 5 con el tipo equivocado | **No concluyente** |
| H4 | C1 da más respuestas seguras pero desactualizadas | Ninguna marcada en 42 ítems | **No evaluable** con este juez |

### 5.8 Extensiones posteriores (descriptivas, no confirman hipótesis)

Las cuatro extensiones siguientes se hicieron después de conocer las cifras formales, con las mismas series de evaluación; orientan, pero no cambian ningún veredicto de la tabla 8.

**Extracción con modelos de pago.** Cuatro de seis modelos mejoran la extracción según la regla fijada de antemano (tabla 9), lo que no equivale a una mejora de la utilidad final; el mejor recall es de 0,71, frente a 0,31 de la corrida formal. Las seis corridas completas costaron USD 68,35 (USD 70,93 con los pilotos previos) y los seis modelos son más rápidos que el modelo local (mediana por reunión de 67 a 195 s, frente a 307 s), aunque el modelo local corre en un equipo del proyecto y los de pago en servidores de cada proveedor. Pasar de la versión 0.7.0 de OpenKOS a la 0.7.3 con el mismo modelo local no muestra un efecto (diferencias de −0,00, con intervalos que cruzan 0).

**Tabla 9.** Extracción con modelos de pago (τ = 0,70, evaluación, 3 repeticiones). La referencia es la corrida formal con el modelo local (precision 0,15, recall 0,31, F1 0,20; mediana de 307 s por reunión).

| Modelo (laboratorio) | Precision | Recall | F1 | Veredicto frente a la corrida formal | Mediana por reunión | Costo de la corrida |
|---|---|---|---|---|---|---|
| `gpt-5-mini` (OpenAI) | 0,13 | 0,49 | 0,21 | sin diferencia demostrada | 143 s | USD 4,84 |
| `gpt-6-luna` (OpenAI) | 0,24 | 0,61 | 0,35 | **mejora** | 70 s | USD 1,07 |
| `claude-haiku-5-5` (Anthropic) | 0,21 | 0,63 | 0,31 | **mejora** | 111 s | USD 2,17 |
| `claude-sonnet-5-5` (Anthropic) | 0,28 | 0,67 | 0,40 | **mejora** | 101 s | USD 32,77 |
| `gemini-3.8-flash` (Google) | 0,44 | 0,38 | 0,40 | sin diferencia demostrada | 67 s | USD 6,28 |
| `gemini-4-argon` (Google) | 0,30 | 0,71 | 0,42 | **mejora** | 195 s | USD 21,22 |

**Respuestas de la base con cada extractor.** Se repitió el Experimento B solo con C2, cambiando el extractor, y se compararon las respuestas en E3 con una nueva corrida de C1 en el servidor de modelos actual, que acierta 0,43 frente a 0,54 en el montaje formal (tabla 10). **Ningún extractor demuestra que C2 supere a C1.** Solo uno queda por debajo con certeza; en los demás el intervalo, de 24 preguntas, va de un empate a una caída fuerte. Más decisiones extraídas no se traducen en más aciertos: con recall de 0,67, `claude-sonnet-5-5` acierta 0,19, lo mismo que la línea base local con recall de 0,31. C2 se abstiene en E3 entre el 53 % y el 72 % de las veces según el extractor, y C1 no se abstiene. El intervalo de la diferencia de C1 entre infraestructuras (−0,24 a 0,00) llega justo a 0, así que la caída no queda demostrada ni descartada, y las comparaciones con la corrida formal mezclan el extractor con el cambio de servidor.

**Tabla 10.** Corrección de C2 en E3 con cada extractor, frente a C1 en la misma infraestructura (0,43). Intervalo de 99,17 % por comparar seis modelos.

| Extractor | Recall de la extracción | Aciertos de C2 en E3 | Diferencia con C1 actual en E3 | Lectura |
|---|---|---|---|---|
| `gpt-5-mini` | 0,49 | 0,19 | −0,24 [−0,50; +0,04] | no se distingue de C1 |
| `gpt-6-luna` | 0,61 | 0,17 | −0,26 [−0,49; −0,03] | queda bajo C1 |
| `claude-haiku-5-5` | 0,63 | 0,25 | −0,18 [−0,40; +0,04] | no se distingue de C1 |
| `claude-sonnet-5-5` | 0,67 | 0,19 | −0,24 [−0,47; +0,01] | no se distingue de C1 |
| `gemini-3.8-flash` | 0,38 | 0,25 | −0,18 [−0,43; +0,06] | no se distingue de C1 |
| `gemini-4-argon` | 0,71 | 0,38 | −0,06 [−0,33; +0,21] | no se distingue de C1 |
| Línea base local (versión 0.7.3) | 0,31 | 0,19 | −0,24 [−0,51; +0,04] | no se distingue de C1 |

**Brecha del extractor.** Una proyección lineal entre la base automática (recall de 0,308) y la base con decisiones humanas (recall tratado como 1) estima que, para igualar a C1 en E3, la extracción tendría que encontrar 0,79 de las decisiones (intervalo de 95 % de 0,52 a 0,96), y 0,84 (de 0,66 a 0,98) al leer E1 a E3 juntos. Ningún extractor supera esa estimación puntual (figura 7), y cuatro caen dentro del intervalo, que es ancho. La recta es optimista: en cinco de los siete extractores la corrección observada queda de 0,10 a 0,26 por debajo de la predicha. Es una proyección lineal de dos puntos, no una predicción ni un objetivo cuyo logro garantice alcanzar a C1.

![Recall necesario para alcanzar a C1 en evolución, frente al de cada extractor](../../entregables/figuras/informe-recall-necesario.png)

**Figura 7.** Recall de extracción (τ = 0,70) de la corrida formal (línea base, con intervalo de 95 %) y de seis extractores de pago (sin intervalo propio), frente al recall estimado como necesario para que C2 alcance a C1 en evolución (E3; línea punteada, con su intervalo de 95 % en la banda). Evaluación, 11 series, extensión descriptiva. Fuente: cuaderno 42 y cuadernos 39 y 41.

**Sesgo por rol.** La amplificación por rol es la proporción de un rol entre las decisiones que el sistema recupera dividida por su proporción entre las decisiones de la referencia; 1 indica el mismo peso del rol que en la referencia (figura 8). El PM tiene el 46,3 % de las decisiones de la referencia y el 53,9 % de las recuperadas (índice de 1,16, de 1,02 a 1,30): una amplificación moderada y frágil, porque desaparece con cualquiera de los dos análisis más exigentes. El diseñador de interfaz tiene el 15,1 % de la referencia y el 6,5 % de lo recuperado (0,43, de 0,23 a 0,66): queda subrepresentado, y es la lectura más firme, porque se mantiene con dos de los tres análisis más exigentes. Para los otros dos roles no se detecta diferencia respecto de 1, lo que no demuestra igualdad. El análisis cubre 259 decisiones con rol, mide la extracción y no las respuestas, y atribuye cada decisión a un solo rol.

![Índice de amplificación por rol con su intervalo de 95 %](../../entregables/figuras/informe-sesgo-por-rol.png)

**Figura 8.** Índice de amplificación por rol con intervalo de 95 %; 1 indica el mismo peso del rol que en la referencia y un intervalo que incluye el 1 significa que no se detecta diferencia respecto de ella. n = decisiones de referencia por rol (259 con rol asignado). Evaluación, 11 series, extracción formal con τ = 0,70. Fuente: cuaderno 42 y tabla `final-sesgo-por-rol.csv`.

**Chequeo de suficiencia.** Antes de responder, OpenKOS revisa si el material recuperado alcanza y, si no, se abstiene. En las 74 preguntas de E1 a E3, según el juez, apagar el chequeo sube la corrección de C2 en 18,0 puntos pero también las respuestas sin respaldo en 34,7 (tabla 11): C2 acierta el 32,9 % con el chequeo activo y el 50,9 % apagado, pero con el 51,4 % de sus respuestas sin respaldo frente al 16,7 %. En C3 el efecto es menor y frágil, porque el límite inferior de las respuestas sin respaldo cae exactamente en 0, el borde de la regla. Como la verificación humana de 60 respuestas dio un kappa de 0,500 en corrección y 0,353 en respaldo, bajo el umbral de 0,70, **los veredictos son no concluyentes**, y la medición de referencia sigue siendo la corrida formal con el chequeo activo.

**Tabla 11.** Efecto de apagar el chequeo de suficiencia (apagado menos activo), E1 a E3, según el juez. Los veredictos son no concluyentes por la verificación humana del juez.

| Condición | Diferencia en corrección | Diferencia en respuestas sin respaldo | Veredicto de la regla |
|---|---|---|---|
| C2 | +0,180 (de +0,090 a +0,279) | +0,347 (de +0,239 a +0,464) | cambia abstenciones por respuestas sin respaldo |
| C3 | +0,063 (de +0,014 a +0,126) | +0,077 (de 0,000 a +0,167) | mejora, con una cautela |

## 6. Discusión

Esta sección interpreta los resultados, los contrasta con la literatura, declara hasta dónde valen y plantea cuándo se podrían usar.

### 6.1 Interpretación de los hallazgos principales

**El eslabón débil es la extracción, aunque no el único.** La base automática acierta menos que la búsqueda de texto en el tipo de pregunta principal (−0,38, con un intervalo por completo bajo 0). La interpretación más directa es que lo que se pierde, se pierde al construir la base: el sistema encuentra 0,308 de las decisiones de la referencia, con precisión de 0,149, y la extracción es la etapa más frecuente del fallo (21 de 43). Tiene dos cautelas: la extracción no es la única causa (sección 5.5), y el diseño de la extracción y la capacidad del modelo local están **confundidos**, de modo que el experimento formal no puede decir cuál explica el bajo recall.

**Qué muestra, y qué no, el control con decisiones humanas.** La base con decisiones humanas comparte con la automática el código de consulta y cambia solo las decisiones y sus enlaces. Que la corrección en evolución pase de 0,17 a 0,71 indica que el contenido influye con el mismo mecanismo de consulta, sin descartar que la consulta también limite el resultado. El control cambia a la vez decisiones y relaciones y no separa cuál pesa más (H2 no concluyente). Tampoco es un techo teórico ni una victoria sobre el texto: su comparación con C1 (0,80 y 0,72) no se preregistró y el banco de preguntas salió de la referencia que recibe (sección 4.4), de modo que describe un control y no un uso real.

**El resultado negativo es un resultado.** El proyecto declaró de antemano que un resultado contrario al esperado es igualmente publicable. Este acota el valor de compilar decisiones con un modelo local pequeño: no dice que compilar nunca convenga, sino que, en este montaje, el RAG convencional no fue superado. En costo y latencia la ventaja esperada tampoco apareció (sección 5.6), y esa medida es de tiempo en un montaje concreto.

### 6.2 Qué agregan las extensiones

**Tabla 12.** Lectura conjunta del montaje formal y de las extensiones descriptivas.

| Pregunta | Montaje formal | Lectura posterior (descriptiva) | Qué no permite concluir |
|---|---|---|---|
| ¿Un extractor más capaz arregla el eslabón débil? | Recall de 0,308 con el modelo local | Cuatro de seis modelos de pago mejoran el recall; el mejor llega a 0,71 | Que mejorar la extracción mejore las respuestas |
| ¿Mejores respuestas de C2 frente a C1? | En E3, C1 0,54 y C2 0,17 | Con C1 en la infraestructura actual (0,43), las medias de C2 van de 0,17 a 0,38; solo un extractor queda bajo C1 con certeza | Que C2 alcance a C1 ni que no pueda hacerlo |
| ¿Cuánto tendría que mejorar la extracción? | — | Proyección lineal de 0,79 (de 0,52 a 0,96) | Una predicción: es un escenario optimista de dos puntos |
| ¿Importa el chequeo de suficiencia? | Activo | Apagarlo sube la corrección de C2 en 18,0 puntos y las respuestas sin respaldo en 34,7 | Un veredicto: es no concluyente por el juez |
| ¿El sistema amplifica la jerarquía? | — | PM 1,16 (1,02 a 1,30), frágil; UI 0,43 (0,23 a 0,66), más firme | Atribuir el sesgo a la máquina sin separar la fuente |

La lectura conjunta es coherente con el montaje formal: mejorar la extracción ayuda, pero por sí sola fue insuficiente para demostrar una ventaja de la base. Además, la abstención de la base en E3 (sección 5.8) indica que la etapa de consulta también puede limitar el resultado; el estudio no puso a prueba esa explicación.

### 6.3 Contraste con la literatura

- **RAG.** El salto de C0 a C1 (0,16 a 0,72) es el esperable según la premisa de la recuperación aumentada (Lewis et al., 2020), acotado porque el juez es más estricto con C0.
- **Índices estructurados.** Esos trabajos comparan sistemas completos (Edge et al., 2024; Guo et al., 2025); aquí C2 y C3 mantienen fijo el mecanismo de consulta, lo que acota la diferencia al contenido de la base (decisiones y enlaces conjuntamente), sin descartar límites de la consulta. El estudio no replica esos sistemas.
- **Propagación de errores.** La caída de corrección de C2 a C3 es coherente con la advertencia de que un error de extracción se arrastra (Cai y O'Connor, 2025), y la precisión de 0,149 es compatible con el riesgo de memoria contaminada (Zhang y Li, 2026). Son compatibilidades, no pruebas del mecanismo; ambas fuentes son *preprints*.
- **Detección de decisiones.** Los acuerdos de existencia (0,783) y de tipo (0,554), medidos en cuatro series, corresponden a una guía y un procedimiento propios, que difieren de los de Fernández et al. (2008); no son comparables cifra a cifra.
- **Jueces automáticos.** El juez alcanza el umbral para la corrección (0,807) y no para la evidencia (0,438) ni con las respuestas del chequeo apagado (0,500 y 0,353), lo que la literatura sobre sesgos de evaluadores sugiere vigilar (Zheng et al., 2023; Wang et al., 2024; Panickssery et al., 2024).
- **Costo de registrar.** La pregunta de cuánto cuesta capturar frente a cuánto se gana es la de la racionalidad de diseño (Buckingham Shum y Hammond, 1994; Grudin, 1996); aquí se responde solo para el camino automático, sin el esfuerzo humano de la alternativa.

### 6.4 Limitaciones, amenazas a la validez y factores de confusión

- **Datos.** Un corpus y un idioma: reuniones actuadas de un solo dominio, con la referencia comparada en inglés por traducción automática. La muestra es pequeña (99 preguntas, 24 en E3) y los intervalos son anchos. La referencia de 7 de las 11 series de evaluación la anotó una sola persona (confiabilidad medida solo en cuatro series); un sesgo sistemático de ese anotador no se puede descartar.
- **Sesgos y supuestos.** El juez es más estricto con C0 y no evalúa la evidencia ni las respuestas desactualizadas, por lo que H4 queda sin respuesta. El análisis por rol atribuye cada decisión a un solo rol y mide la extracción, no las respuestas. La proyección de la brecha supone una relación proporcional entre recall y corrección.
- **Factores de confusión.** El diseño de la extracción y la capacidad del modelo no se separan en el montaje formal, y los modelos de pago ayudan a separarlos solo en parte. La diferencia de C1 entre infraestructuras (0,43 y 0,54) no permite afirmar ni descartar un efecto (sección 5.8). Las extensiones usaron series cuyas cifras el equipo ya había visto. El efecto de la versión del programa no se demuestra.
- **Robustez.** Repetir la extracción da prácticamente lo mismo (desviación de unas milésimas), de modo que el resultado es propiedad de la configuración. Con otros umbrales de similitud, dos de los seis modelos de pago pasan a «sin diferencia demostrada» frente a la corrida formal: el veredicto depende en parte de la comparación elegida.

### 6.5 Aplicabilidad

Los resultados no respaldan reemplazar la búsqueda de texto por una base construida automáticamente con un modelo local pequeño. Lo que sigue son **condiciones derivadas** de los hallazgos para considerar el enfoque en una organización; son propuestas por evaluar que no están probadas en este estudio, y no se establecieron condiciones de superioridad neta.

1. **Calidad de lo capturado.** Con buenas decisiones la base responde mucho mejor; si una organización puede garantizarlas, por ejemplo con personas que confirmen las decisiones al registrarlas, el enfoque merece evaluarse.
2. **Tipo de pregunta.** La base ayuda sobre todo cuando se pregunta cómo cambió una decisión; para hechos puntuales no se observa ventaja de C3 sobre C1 (0,72 y 0,72, sin que ello demuestre equivalencia).
3. **Costo y latencia.** En este montaje la base no es más barata por consulta ni se recupera la inversión; extraer con un modelo de pago costó de USD 1,07 a USD 32,77 por corrida, pero esa vía plantea el punto siguiente.
4. **Confidencialidad.** Usar modelos de pago implica enviar las transcripciones a terceros, algo aceptable aquí solo porque el corpus es público.
5. **Revisión humana y respaldo.** Mantener a una persona en el circuito y la búsqueda de texto como respaldo cuando la base no tiene el dato es una hipótesis razonable, no un resultado.
6. **Gobierno de la base.** Una base se escribe una vez y se lee muchas, de modo que exige una vía para corregir lo mal registrado y conservar la evidencia de cada decisión.

## 7. Conclusiones

Esta sección responde, uno a uno, a los objetivos y a las hipótesis de la sección 2, con la evidencia y el alcance de cada respuesta.

**Objetivo general.** Con el modelo local pequeño usado, convertir las transcripciones en una base de decisiones **todavía no** conviene frente a buscar en el texto: la base automática responde peor (corrección total de 0,49 frente a 0,72). El costo de los errores de la extracción se observa en la pérdida de corrección frente a la base con decisiones humanas (0,54 en evolución y de 0,49 a 0,80 en el total), y la extracción es la etapa más frecuente del fallo de C2 en hechos puntuales (48,8 %). Las condiciones en que el resultado neto supera al RAG no se establecieron; que personas confirmen las decisiones al capturarlas se plantea como hipótesis, no como resultado.

**Por objetivo específico.**

- **OE1.** Se construyó una referencia de 14 series, 358 decisiones y 46 relaciones. Dos personas coinciden bien en si hay una relación (kappa de 0,783) y moderadamente en su tipo (0,554) en cuatro series con doble anotación; la dirección no tiene kappa por falta de variación. La referencia es sólida donde se midió; 7 de las 11 series de evaluación tienen un solo anotador.
- **OE2.** La extracción automática encuentra 0,308 de las decisiones de la referencia, con precisión de 0,149 y F1 de 0,201 (de 0,161 a 0,240), y de las relaciones, 11 de 111 (37 enlaces por 3 repeticiones) de extremo a extremo y 11 de 24 cuando ya halló sus dos decisiones. Es el eslabón débil de la configuración formal, con diseño y capacidad del modelo confundidos.
- **OE3.** La búsqueda de texto supera a la base automática en todos los estratos con respuesta (corrección total de 0,72 frente a 0,49; en evolución, 0,54 frente a 0,17), y la base con decisiones humanas llega a 0,80, lectura descriptiva y no preregistrada. Una consulta a la base tarda unas 2,7 veces lo que una de texto y no existe punto de equilibrio.
- **OE4.** De 43 respuestas incorrectas de C2 en hechos puntuales, con repeticiones, 21 (48,8 %) nacen en la extracción, 11 en la recuperación y 11 en la síntesis: el dato se pierde sobre todo al extraer, pero no solo allí.

**Por hipótesis.** El criterio principal y H1 no se respaldan, con dirección contraria (−0,38, de −0,61 a −0,14; también −0,29 en hechos puntuales). H2 y H3 son no concluyentes (diferencia de 0,25 con intervalo de −0,04 a 0,54; 0 de 11 enlaces con la dirección equivocada y 5 con el tipo equivocado, con una sola escala de modelo). H4 no es evaluable con este juez.

**Extensiones.** Describen, no confirman, y no cambian ningún veredicto: cuatro de seis modelos de pago mejoran la extracción (recall hasta 0,71; mejora de extracción, no de utilidad final) sin demostrar que la base supere a la búsqueda de texto en evolución; el diseñador de interfaz queda subrepresentado (0,43); el chequeo de suficiencia intercambia abstenciones por respuestas sin respaldo, con veredictos no concluyentes; y una proyección lineal de dos puntos situaba en 0,79 el recall necesario para alcanzar a la búsqueda de texto, escenario optimista que no garantiza ese resultado.

**Contribución.** Una referencia con enlaces tipados entre decisiones de reuniones sucesivas; un diseño de tres condiciones que separa el valor de la estructura del costo de construirla con una máquina; una atribución determinista del error por etapa; y una medición del punto de equilibrio, que en este montaje no existe.

## 8. Alcances éticos

Esta sección analiza en profundidad tres dilemas que aparecieron en los datos y en los resultados, cada uno con su vínculo con el método y su mitigación, según el marco de riesgos del NIST (Tabassi, 2023): transparencia y trazabilidad, justicia y equidad, y responsabilidad. Las decisiones éticas de diseño se señalaron en las secciones 4 y 5.

**Quién desaparece del registro.** En las reuniones, el jefe de proyecto respalda casi la mitad de las decisiones (47,0 %). Si el sistema recupera mejor lo que dice quien preside, quien propuso la idea desaparece del registro y usarlo como registro oficial amplificaría una jerarquía que ya existe. La amplificación por rol lo hace medible y separa el sesgo del material del sesgo del sistema. El PM queda amplificado de forma frágil (1,16) y el diseñador de interfaz subrepresentado (0,43), de modo que la pérdida no es pareja entre roles. La mitigación es publicar los resultados por rol solo como agregados, vigilar esa razón en cualquier uso real y confirmar con personas las decisiones de los roles que más se pierden. Límite: la lengua nativa no se puede separar del sitio de grabación, así que no se sabe si el sistema falla más con hablantes no nativos o con ciertas salas.

**Errores persistentes, respuestas sin respaldo y confianza.** Una base de decisiones se escribe una vez y se lee muchas: un error no corregido deja de parecer un error y pasa a ser la premisa de la siguiente decisión. Por eso toda decisión conserva el fragmento que la respalda, una respuesta sin fuente cuenta como falla aunque sea correcta y el riesgo se mide: el 48,8 % de las respuestas incorrectas en hechos puntuales nace en la extracción. La abstención es la cara opuesta (sección 5.4). Apagar el chequeo de suficiencia sube las respuestas correctas pero también las sin respaldo (51,4 % frente a 16,7 %, lectura no concluyente), lo que advierte contra premiar la cantidad sin mirar el respaldo. Las mitigaciones son mantener la evidencia visible, una vía para corregir la base y a una persona en el circuito, con la búsqueda de texto como respaldo; estas dos últimas son hipótesis, no resultados. El juez automático no es confiable para la evidencia, de modo que esa dimensión no se puede delegar en él.

**Confidencialidad: ejecución local frente a modelos de pago.** La ejecución local es un requisito de diseño para organizaciones que no pueden enviar sus reuniones a terceros. Su valor es de control del flujo de datos y exige que todo el procesamiento quede dentro del perímetro previsto; una interfaz local no lo prueba por sí sola (Ollama, s.f.). El estudio no midió filtraciones, ataques, cumplimiento normativo ni incidentes, así que el argumento explica una elección de diseño y no permite decir «más seguro» ni «privacidad garantizada». C1 también puede ejecutarse localmente: la confidencialidad no es exclusiva de la base compilada. La extensión con modelos de pago envió por primera vez las transcripciones a tres proveedores, algo aceptable solo porque el corpus es público, de licencia abierta y sin datos personales sensibles, y se declaró y acotó a esa extensión. Esos modelos mejoraron la extracción pero no demostraron una ventaja de la base, así que no se demostró la ganancia que justificaría ese costo en confidencialidad. Los resultados no se trasladan sin revisión a datos confidenciales.

## 9. Trabajo futuro

Esta sección indica qué atendió el trabajo, qué queda como trabajo futuro y qué se deja fuera, de modo que los pasos siguientes se deriven de los resultados.

**Atendido.** Las cuatro líneas priorizadas tienen trabajo hecho (extractor más capaz, sesgo por rol, chequeo de suficiencia y brecha del extractor); no se agregaron corridas fuera de ellas.

**Trabajo futuro declarado**, en orden de prioridad:

1. **Una persona en el circuito.** Probar la captura de decisiones confirmadas por personas, con la búsqueda de texto como respaldo, y medir el esfuerzo humano que exige. Hoy es una hipótesis: la base con decisiones humanas mejora mucho a la automática, y esta se abstiene mucho cuando le falta el dato.
2. **Un juez que pueda evaluar H4 y la evidencia**, con marcas positivas de respuestas desactualizadas (casos construidos a propósito o evaluación humana). El juez actual no es confiable para la evidencia (0,438) ni para la corrección con el chequeo apagado (0,500).
3. **Doble anotación de las series con un solo anotador.** 7 de las 11 series de evaluación no tienen medida de acuerdo; con más relaciones confiables se podrían sostener H2 y H3, hoy no concluyentes. Exige trabajo humano que no cabía en el tiempo disponible.
4. **Contraste preregistrado de la base con decisiones humanas frente a la búsqueda de texto, con el costo completo medido** (tokens, memoria y trabajo humano, además del tiempo de pared). Es la única forma de afirmar algo sobre el valor de la base con buenas decisiones frente al RAG; hoy esa comparación es descriptiva.

**Se deja fuera**: nuevas corridas dentro de este trabajo (habrían contradicho la recomendación de enfocarse); repetir el análisis de respuestas desactualizadas sin un juez capaz o repetir H2 y H3 sin más doble anotación, porque conservarían la misma incertidumbre; y resolver el origen de la diferencia de C1 entre infraestructuras (0,54 frente a 0,43), que exigiría repetir corridas.

**Extensiones derivadas, no decididas.** Sin compromiso de ejecutarlas: un piloto de despliegue en una organización, con decisiones confirmadas por personas y la confidencialidad revisada; un monitoreo de lo que la base registra (errores por etapa, abstenciones y peso de cada rol); y más datos, con otros corpus, idiomas y preguntas por estrato.

## 10. Referencias

AMI Meeting Corpus. (s.f.). *Licence* [Página web]. University of Edinburgh. Recuperado el 20 de septiembre de 2026, de https://groups.inf.ed.ac.uk/ami/corpus/license.shtml

Bohnet, B., Tran, V. Q., Verga, P., Aharoni, R., Andor, D., Baldini Soares, L., Ciaramita, M., Eisenstein, J., Ganchev, K., Herzig, J., Hui, K., Kwiatkowski, T., Ma, J., Ni, J., Sestorain Saralegui, L., Schuster, T., Cohen, W. W., Collins, M., Das, D., ... Webster, K. (2022). *Attributed question answering: Evaluation and modeling for attributed large language models* (arXiv:2212.08037) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2212.08037

Buckingham Shum, S. J., y Hammond, N. (1994). Argumentation-based design rationale: What use at what cost? *International Journal of Human-Computer Studies*, *40*(4), 603–652. https://doi.org/10.1006/ijhc.1994.1029

Bui, T. H., Frampton, M., Dowding, J., y Peters, S. (2009). Extracting decisions from multi-party dialogue using directed graphical models and semantic similarity. En *Proceedings of SIGDIAL 2009* (pp. 235–243). Association for Computational Linguistics. (ACL Anthology W09-3934)

Cai, B., Xiang, Y., Gao, L., Zhang, H., Li, Y., y Li, J. (2023). Temporal knowledge graph completion: A survey. En *Proceedings of the 32nd International Joint Conference on Artificial Intelligence (IJCAI-23), Survey Track* (pp. 6545–6553). https://doi.org/10.24963/ijcai.2023/734

Cai, E., y O'Connor, B. (2025). *Understanding the effect of knowledge graph extraction error on downstream graph analyses: A case study on affiliation graphs* (arXiv:2506.12367) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2506.12367

Carletta, J., Ashby, S., Bourban, S., Flynn, M., Guillemot, M., Hain, T., Kadlec, J., Karaiskos, V., Kraaij, W., Kronenthal, M., Lathoud, G., Lincoln, M., Lisowska, A., McCowan, I., Post, W., Reidsma, D., y Wellner, P. (2006). The AMI Meeting Corpus: A pre-announcement. En *Machine Learning for Multimodal Interaction (MLMI 2005)* (Lecture Notes in Computer Science, vol. 3869, pp. 28–39). Springer. https://doi.org/10.1007/11677482_3

Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D., y Liu, Z. (2024). *M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation* (arXiv:2402.03216) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2402.03216

Chen, W., Wang, X., y Wang, W. Y. (2021). A dataset for answering time-sensitive questions. En *Advances in Neural Information Processing Systems 34 (NeurIPS 2021), Datasets and Benchmarks Track*. (arXiv:2108.06314)

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, *20*(1), 37–46. https://doi.org/10.1177/001316446002000104

Dagdelen, J., Dunn, A., Lee, S., Walker, N., Rosen, A. S., Ceder, G., Persson, K. A., y Jain, A. (2024). Structured information extraction from scientific text with large language models. *Nature Communications*, *15*, Artículo 1418. https://doi.org/10.1038/s41467-024-45563-x

Dhingra, B., Cole, J. R., Eisenschlos, J. M., Gillick, D., Eisenstein, J., y Cohen, W. W. (2022). Time-aware language models as temporal knowledge bases. *Transactions of the Association for Computational Linguistics*, *10*, 257–273. https://doi.org/10.1162/tacl_a_00459

Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., Metropolitansky, D., Ness, R. O., y Larson, J. (2024). *From local to global: A graph RAG approach to query-focused summarization* (arXiv:2404.16130) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2404.16130

Es, S., James, J., Espinosa Anke, L., y Schockaert, S. (2024). RAGAs: Automated evaluation of retrieval augmented generation. En *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations* (pp. 150–158). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.eacl-demo.16

Fernández, R., Frampton, M., Ehlen, P., Purver, M., y Peters, S. (2008). Modelling and detecting decisions in multi-party dialogue. En *Proceedings of the 9th SIGdial Workshop on Discourse and Dialogue* (pp. 156–163). Association for Computational Linguistics. (ACL Anthology W08-0125)

Google Cloud. (2026). *Open Knowledge Format (OKF): Especificación v0.1* [Borrador].

Google DeepMind. (s.f.). *Gemma 4 model card* [Documentación técnica]. Google AI for Developers. Recuperado el 9 de noviembre de 2026, de https://ai.google.dev/gemma/docs/core/model_card_4

Grudin, J. (1996). Evaluating opportunities for design capture. En T. P. Moran y J. M. Carroll (Eds.), *Design rationale: Concepts, techniques, and use* (cap. 21). Lawrence Erlbaum.

Guo, Z., Xia, L., Yu, Y., Ao, T., y Huang, C. (2025). LightRAG: Simple and fast retrieval-augmented generation. En *Findings of the Association for Computational Linguistics: EMNLP 2025* (pp. 10746–10761). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.findings-emnlp.568

Hsueh, P.-Y., y Moore, J. D. (2007a). What decisions have you made? Automatic decision detection in meeting conversations. En *Proceedings of NAACL-HLT 2007* (pp. 25–32). Association for Computational Linguistics. (ACL Anthology N07-1004)

Hsueh, P.-Y., y Moore, J. D. (2007b). Automatic decision detection in meeting speech. En *Machine Learning for Multimodal Interaction (MLMI 2007)* (Lecture Notes in Computer Science, vol. 4892, pp. 168–179). Springer. https://doi.org/10.1007/978-3-540-78155-4_15

Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., y Liu, T. (2025). A survey on hallucination in large language models: Principles, taxonomy, challenges, and open questions. *ACM Transactions on Information Systems*, *43*(2), Artículo 42. https://doi.org/10.1145/3703155

Huynh, T.-L., Wang, W., Vu, T.-T., Le, T., Gašević, D., Li, Y.-F., y Do, T.-T. (2026). Efficient temporal-aware Matryoshka adaptation for temporal information retrieval. En *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing* (pp. 5677–5701). Association for Computational Linguistics. https://doi.org/10.18653/2026.emnlp-main.249

Jarnac, L., Chabot, Y., y Couceiro, M. (2025). Uncertainty management in the construction of knowledge graphs: A survey. *Transactions on Graph Data and Knowledge*, *3*(1), 3:1–3:48. https://doi.org/10.4230/TGDK.3.1.3

Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y., Madotto, A., y Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, *55*(12), Artículo 248. https://doi.org/10.1145/3571730

Karpathy, A. (2026, 4 de abril). *LLM Wiki* [Gist; literatura gris, sin revisión por pares]. GitHub. https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

Kasai, J., Sakaguchi, K., Le Bras, R., Asai, A., Yu, X., Radev, D., Smith, N. A., Choi, Y., y Inui, K. (2023). RealTime QA: What's the answer right now? En *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), Datasets and Benchmarks Track* (pp. 49025–49043).

Klammer, A., y Gueldenberg, S. (2019). Unlearning and forgetting in organizations: A systematic review of literature. *Journal of Knowledge Management*, *23*(5), 860–888. https://doi.org/10.1108/JKM-05-2018-0277

Kulkarni, K., y Michels, J.-E. (2012). Temporal features in SQL:2011. *ACM SIGMOD Record*, *41*(3), 34–43. https://doi.org/10.1145/2380776.2380786

Kunz, W., y Rittel, H. W. J. (1970). *Issues as elements of information systems* (Working Paper No. 131). Institute of Urban and Regional Development, University of California, Berkeley.

Landis, J. R., y Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics*, *33*(1), 159–174. https://doi.org/10.2307/2529310

LangChain. (2026). *langchain-text-splitters* (Versión 1.1.3) [Software]. https://github.com/langchain-ai/langchain

Lebo, T., Sahoo, S., y McGuinness, D. (Eds.). (2013). *PROV-O: The PROV ontology* (W3C Recommendation, 30 de abril de 2013). World Wide Web Consortium.

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., y Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. En *Advances in Neural Information Processing Systems 33* (pp. 9459–9474). (arXiv:2005.11401)

Li, F., Tan, K., Zhou, Z., Wang, Y., Liu, L., Li, H., Du, F., y An, H. (2026). *KITE: Retrieval as a decision procedure for long-term conversational memory* (arXiv:2610.41521v1) [Preprint, sin revisión por pares]. https://arxiv.org/abs/2610.41521v1

Liska, A., Kocisky, T., Gribovskaya, E., Terzi, T., Sezener, E., Agrawal, D., de Masson d'Autume, C., Scholtes, T., Zaheer, M., Young, S., Molloy, R., Lazaridou, A., y Blunsom, P. (2022). StreamingQA: A benchmark for adaptation to new knowledge over time in question answering models. En *Proceedings of the 39th International Conference on Machine Learning (ICML 2022)* (PMLR, vol. 162, pp. 13604–13622).

Mihindukulasooriya, N., Tiwari, S., Enguix, C. F., y Lata, K. (2023). Text2KGBench: A benchmark for ontology-driven knowledge graph generation from text. En *Proceedings of the 22nd International Semantic Web Conference (ISWC 2023)* (Lecture Notes in Computer Science, pp. 247–265). Springer. https://doi.org/10.1007/978-3-031-47243-5_14

Murray, G., Kleinbauer, T., Poller, P., Becker, T., Renals, S., y Kilgour, J. (2009). Extrinsic summarization evaluation: A decision audit task. *ACM Transactions on Speech and Language Processing*, *6*(2).

Ollama. (s.f.). *FAQ* [Documentación técnica]. Recuperado el 31 de diciembre de 2026, de https://docs.ollama.com/faq

Ollama. (2026). *Ollama* (Versión 0.32.9) [Software]. https://github.com/ollama/ollama

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card* (arXiv:2508.10925) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2508.10925

Panickssery, A., Bowman, S. R., y Feng, S. (2024). LLM evaluators recognize and favor their own generations. En *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)* (pp. 68772–68802).

Qwen Team. (2025). *Qwen3 technical report* (arXiv:2505.09388) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2505.09388

Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., y Reitter, D. (2023). Measuring attribution in natural language generation models. *Computational Linguistics*, *49*(4), 777–840. https://doi.org/10.1162/coli_a_00486

Rennard, V., Shang, G., Hunter, J., y Vazirgiannis, M. (2023). Abstractive meeting summarization: A survey. *Transactions of the Association for Computational Linguistics*, *11*, 861–884. https://doi.org/10.1162/tacl_a_00578

Saad-Falcon, J., Khattab, O., Potts, C., y Zaharia, M. (2024). ARES: An automated evaluation framework for retrieval-augmented generation systems. En *Proceedings of NAACL-HLT 2024* (pp. 338–354). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.20

Sepúlveda, J. (2026). *OpenKOS* (Versiones 0.7.0 y 0.7.3) [Software]. GitHub. https://github.com/jasonssdev/openkos

Sepúlveda, J., Vega, G., y Martínez, G. (2026). *mcd-afg: Compilar o recuperar, código, cuadernos y tablas de resultados* [Software]. GitHub. https://github.com/jasonssdev/mcd-afg

Singh, J., Cobbe, J., y Norval, C. (2019). Decision provenance: Harnessing data flow for accountable systems. *IEEE Access*, *7*, 6562–6574. https://doi.org/10.1109/ACCESS.2018.2887201

Stein, E. W. (1995). Organization memory: Review of concepts and recommendations for management. *International Journal of Information Management*, *15*(1), 17–32. https://doi.org/10.1016/0268-4012(94)00003-C

Tabassi, E. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1

Vu, T., Iyyer, M., Wang, X., Constant, N., Wei, J., Wei, J., Tar, C., Sung, Y.-H., Zhou, D., Le, Q., y Luong, T. (2024). FreshLLMs: Refreshing large language models with search engine augmentation. En *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 13697–13720). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.813

Wadhwa, S., Amir, S., y Wallace, B. (2023). Revisiting relation extraction in the era of large language models. En *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL 2023)* (pp. 15566–15589). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.acl-long.868

Walsh, J. P., y Ungson, G. R. (1991). Organizational memory. *Academy of Management Review*, *16*(1), 57–91. https://doi.org/10.5465/amr.1991.4278992

Wang, P., Li, L., Chen, L., Cai, Z., Zhu, D., Lin, B., Cao, Y., Liu, Q., Liu, T., y Sui, Z. (2024). Large language models are not fair evaluators. En *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL 2024)* (pp. 9440–9450). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.acl-long.511

Xu, D., Chen, W., Peng, W., Zhang, C., Xu, T., Zhao, X., Wu, X., Zheng, Y., Wang, Y., y Chen, E. (2024). Large language models for generative information extraction: A survey. *Frontiers of Computer Science*, *18*(6), Artículo 186357. https://doi.org/10.1007/s11704-024-40555-y

Zhang, Y., y Li, S. (2026). *ConsistencyGate: Preventing memory contamination in LLM agents via self-consistency admission control* (arXiv:2607.22962) [Preprint, sin revisión por pares]. https://doi.org/10.48550/arXiv.2607.22962

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., y Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. En *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), Datasets and Benchmarks Track* (pp. 46595–46623).

Zhong, M., Yin, D., Yu, T., Zaidi, A., Mutuma, M., Jha, R., Hassan Awadallah, A., Celikyilmaz, A., Liu, Y., Qiu, X., y Radev, D. (2021). QMSum: A new benchmark for query-based multi-domain meeting summarization. En *Proceedings of NAACL-HLT 2021* (pp. 5905–5921). Association for Computational Linguistics. https://doi.org/10.18653/v1/2021.naacl-main.472

Zhou, X., Li, R., Liang, P., Zhang, B., Shahin, M., Li, Z., y Yang, C. (2026). Using LLMs in generating design rationale for software architecture decisions. *ACM Transactions on Software Engineering and Methodology*, *35*(8), 1–38. https://doi.org/10.1145/3785010

Zhu, Y., Wang, X., Chen, J., Qiao, S., Ou, Y., Yao, Y., Deng, S., Chen, H., y Zhang, N. (2024). LLMs for knowledge graph construction and reasoning: Recent capabilities and future opportunities. *World Wide Web*, *27*(5), Artículo 58. https://doi.org/10.1007/s11280-024-01297-w

---

## Anexo A. Reproducibilidad y trazabilidad

El código, los cuadernos de análisis, las tablas de resultados y los registros de decisión del proyecto están en el repositorio público https://github.com/jasonssdev/mcd-afg (Sepúlveda, Vega y Martínez, 2026), y el instrumento de compilación, en https://github.com/jasonssdev/openkos. La versión que corresponde a este informe se marca con una etiqueta de Git al enviarse y se registra en el historial de versiones. Por una decisión del proyecto, el repositorio no contiene texto de las series de evaluación (decisiones, respuestas ni transcripciones): solo identificadores y cifras agregadas. Cada cifra del informe proviene de un documento de avance del proyecto; ninguna se calculó aquí.

| Contenido del informe | Sección | Fuente en el repositorio |
|---|---|---|
| Problema, brecha (288 decisiones, 47 archivos, 0 enlaces) | 1, 3.8 | Avance 01 |
| Objetivos, hipótesis, criterios de cumplimiento | 2 | Avances 03 y 08 |
| Estado del arte y tabla comparativa (incluye Li et al., Huynh et al. y Ollama, s.f.) | 3, 8 | Avances 04 (versión 1.11) y 27 |
| Corpus, licencia, selección, partición (tabla 3) y fuga declarada | 4.1 | Avances 02 y 09; registro de decisión 0005 |
| Calidad de los datos, exploración, sesgo por rol de la fuente, filtro léxico (recall 0,407) | 4.2 | Avances 07 y 08; registro de decisión 0020 |
| Construcción de la referencia (358 decisiones; 49 descartadas, 24 reemplazadas por 88) | 4.3, 5.2 | Avance 10 |
| Condiciones, modelos, parámetros, línea base, tamizaje y calibración del juez | 4.4, 4.5 | Avances 06, 08 y 09; registros de decisión 0007, 0012, 0013 y 0014 |
| Validación de la alineación y del juez | 4.6, 5.3, 5.4 | Avances 11 y 12 |
| Equipo de medición y tiempos | 4.7, 5.6 | Avance 13 (versión histórica) |
| Extensión con modelos de pago y chequeo de suficiencia (diseño) | 4.8 | Avances 14 a 18 y 20; registros de decisión 0026 y 0027 |
| Acuerdo entre anotadores (0,783; 0,554; 37 y 18 pares) | 5.2 | Avance 10; cuaderno 29 |
| Extracción: tabla 6, relaciones, validación manual | 5.3 | Avance 11; cuaderno 28 |
| Corrección por condición (tabla 7), criterio principal, H2 a H4, juez | 5.4, 5.7 | Avance 12; cuadernos 30 y 31 |
| Atribución del error (figura 6) | 5.5 | Avance 12; cuaderno 31 |
| Costo y latencia | 5.6 | Avance 13; cuaderno 31 |
| Modelos de pago y respuestas con cada extractor (tablas 9 y 10) | 5.8 | Avances 15 a 18; cuaderno 33 |
| Brecha del extractor (figura 7) | 5.8 | Avance 21; cuaderno 39 |
| Sesgo por rol (figura 8) | 5.8, 8 | Avances 05 y 19; cuaderno 38 |
| Chequeo de suficiencia (tabla 11) | 5.8, 8 | Avance 20; cuaderno 40 |
| Discusión, aplicabilidad | 6 | Avance 28 |
| Conclusiones | 7 | Avance 29 |
| Alcances éticos | 8 | Avances 05, 19 y 20 |
| Trabajo futuro | 9 | Avance 30 |
| Precisiones de redacción de la versión 1.2 | 3 a 8 | [Propuestas de revisión del equipo](../../entregables/10-gm-propuestas-guion-presentacion-afg3.md) |

Las ocho figuras se generan en el cuaderno 42 y están en `docs/entregables/figuras/` (la figura 2 proviene del cuaderno 24); no se calculó ninguna cifra nueva.

## Anexo B. Glosario breve

| Término | Significado en este documento |
|---|---|
| Serie | Cuatro reuniones consecutivas del mismo equipo; unidad de selección y de anotación |
| Sitio (ES, IS, TS) | Centro donde se grabó la serie: Edimburgo, Idiap o TNO |
| Decisión | Frase del apartado «Decisiones» del resumen redactado a mano para una reunión, con los actos de diálogo que la respaldan |
| Acto de diálogo | Unidad en que AMI segmenta la transcripción: aproximadamente un enunciado con una función (proponer, aceptar, preguntar, informar) |
| Relación | Enlace entre dos decisiones de reuniones distintas de la misma serie, con un tipo y una dirección; *refina*, *revierte* y *reemplaza* son relaciones de evolución |
| *Ground truth* (referencia humana) | Decisiones y relaciones marcadas a mano, contra las que se mide todo lo demás |
| RAG | Recuperación aumentada: buscar fragmentos parecidos a la pregunta y redactar con ellos |
| Base compilada | Conjunto de objetos con procedencia que OpenKOS construye una vez a partir de las transcripciones y consulta después |
| Condición (C0 a C3) | Cada uno de los cuatro procedimientos con que se responde la misma pregunta: sin contexto, RAG convencional, base automática, base con decisiones de referencia |
| E1 a E4 | Estratos de preguntas: hecho puntual, estado vigente, evolución y sin respuesta |
| Abstención | Respuesta en que el sistema declara que no encuentra el dato; correcta en E4, incorrecta en E1 a E3 |
| Chequeo de suficiencia | Paso en que OpenKOS comprueba si el contexto recuperado alcanza para responder y, si no, se abstiene |
| Juez automático | Modelo de lenguaje que califica cada respuesta como correcta o incorrecta; su acuerdo con personas se mide con kappa |
| Kappa de Cohen | Acuerdo entre dos anotadores descontando el azar; 0 es azar y 1 es acuerdo total |
| τ | Umbral de similitud entre *embeddings* a partir del cual una decisión extraída se considera «la misma» que una de referencia |
| Precision, recall, F1 | Qué parte de lo extraído está en la referencia; qué parte de la referencia se encontró; un número que combina ambos |
| *Bootstrap* | Repetir un cálculo sobre muestras al azar del mismo conjunto para estimar su variación |
| Criterio principal (D16) | Comparación fijada de antemano: el intervalo de la diferencia de corrección entre base automática y búsqueda de texto en preguntas de evolución debe quedar por encima de 0 |
| Amplificación por rol | Proporción de un rol entre lo que el sistema recupera dividida por su proporción en la referencia; 1 significa que el sistema refleja la fuente |
| Filtro léxico (*blocking*) | Regla automática que reduce los pares a anotar según las palabras que comparten |
