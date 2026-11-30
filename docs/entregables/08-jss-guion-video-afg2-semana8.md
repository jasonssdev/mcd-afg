# Guion — Presentación final de AFG2, semana 8: del problema a los resultados

| | |
|---|---|
| **Entrega** | Presentación final de AFG2 (semana 8), en video, evaluada solo por el equipo docente |
| **Fecha de envío** | Pendiente |
| **Estado** | Propuesta de ajustes para revisión de Jason y del equipo |
| **Versión** | 1.3 |
| **Construido desde** | `docs/avances/01-jss-problema.md` v1.4 · `02-jss-fuente-de-datos.md` v1.6 · `03-jss-objetivos.md` v6.0 · `04-jss-bibliografia.md` v1.8 (trabajos relacionados) · `05-jss-aspectos-eticos.md` v2.5 · `06-jss-metodologia.md` v11.1 · `08-jss-metricas-y-criterio-de-exito.md` v9.0 · `09-jss-modelos-y-justificacion.md` v13.0 · `10-jss-confiabilidad-de-la-referencia.md` v2.0 · `11-jss-resultados-experimento-a.md` v1.1 · `12-jss-resultados-experimento-b.md` v1.2 · `13-jss-conclusiones.md` v1.3 (fuente principal de las cifras formales) · `18-jss-extension-modelos-de-pago.md` v2.3 · `19-jss-sesgo-por-rol.md` v1.1 · `20-jss-sensibilidad-suficiencia.md` v2.1 · `21-jss-brecha-del-extractor.md` v1.3 · `22-jss-retroalimentacion-preinforme-02.md` v1.2 · `docs/avances/informes/02-jss-pre-informe.md` v1.4 (título y encuadre para un lector externo; solo lectura) · `07-jss-guion-video-afg2-semana7.md` v1.3 (continuidad con el video #3) · figuras de `docs/entregables/figuras/` (las `final-*` del notebook 41) |
| **Duración objetivo** | 14:30 (máximo de la pauta: 15:00) |
| **Formato** | Tres presentadores en cuatro bloques consecutivos, en este orden: Jason, Germán, Gustavo, Jason. El plan de láminas sirve de referencia para construir las diapositivas de apoyo, que se hacen fuera del repositorio |
| **Extensión hablada** | 1.726 palabras, repartidas en 374 + 459 + 526 + 367. A 145 palabras por minuto son 11:54. El ensayo permitirá ajustar pausas y transiciones dentro del máximo de 15:00 |

> **Por qué existe este documento.** La presentación final cierra AFG2 y el equipo docente evalúa
> solo el video: todo lo que la rúbrica pide tiene que verse y oírse en él. El guion cuenta una
> historia en el orden que piden las pautas de la semana 8: problema → método → resultados →
> reflexiones. Una promesa razonable (ordenar las decisiones en una base debería responder mejor
> que buscar en el texto) se pone a prueba con un método en fases fijado de antemano; el resultado
> principal es negativo y se muestra como resultado; un control explica dónde se pierde el valor;
> tres análisis posteriores al pre-informe 02 acotan esa explicación, y el cierre trata los riesgos,
> los sesgos y la aplicabilidad. Las técnicas y métricas se nombran en voz y se explican en
> palabras corrientes la primera vez que aparecen. Ninguna cifra se calcula aquí: todas salen de un
> avance o de un notebook. Se dicen solo agregados e identificadores, nunca texto de decisiones,
> transcripciones, preguntas ni respuestas ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-30 | Versión inicial: guion de la presentación final de AFG2, con plan de láminas, reparto de tiempos, lista de recortes y trazabilidad de cada cifra. Incorpora los resultados posteriores al pre-informe 02 (avances 18 a 22), con el avance 20 en su versión 2.0: los veredictos sobre el chequeo de suficiencia se presentan como no concluyentes. | Pauta y rúbrica de la semana 8. Las láminas se construyen después, desde este guion. |
| 1.1 | 2026-11-30 | Se explicita en voz que tres análisis responden a observaciones del equipo docente sobre el pre-informe 02, que el sesgo por rol responde a otra de ellas y que la priorización de los próximos pasos fue una recomendación. El costo de la extensión se dice completo, pilotos más corridas: USD 70,93. | Pedido del equipo antes de grabar: que se note cómo se incorporó la retroalimentación y que el costo incluya los pilotos. La cifra queda registrada en el avance 18 v2.2. |
| 1.2 | 2026-11-30 | Las láminas 17, 18 y 20 pasan de «pendiente de exportar» a usar las figuras `final-extraccion-por-modelo`, `final-recall-necesario` y `final-sesgo-por-rol`, exportadas por el notebook 41. Solo cambia la redacción de las fichas de lámina y de la trazabilidad; no cambian el guion hablado ni las cifras. | Las figuras ya existen y se comprobaron contra los avances 18, 19 y 21. |
| 1.3 | 2026-11-30 | Propuesta de precisiones sobre C3, las comparaciones y la proyección lineal, el alcance del juez, la citación y el cierre. Se incorpora una propuesta de foco para AFG3 y se redistribuyen los tiempos. | Complementar la presentación con los matices ya documentados en los avances y facilitar su revisión antes de grabar. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

## Qué pide el curso y dónde se cubre

Objetivo de la entrega según la pauta: integrar todo el trabajo de AFG2, desde la
contextualización del problema hasta los resultados, y demostrar que se aplicó la metodología
propuesta, se ejecutaron modelos adecuados y se analizaron críticamente los resultados, con
enfoque profesional y ético. Formato: video de 15 minutos como máximo; el equipo propone 14:30.
Las recomendaciones de la semana 8 piden contarlo como relato (problema → método → resultados →
reflexiones), no ocultar los resultados negativos sino explicarlos y conectarlos con ajustes
futuros, y apoyarse en gráficos y tablas.

La rúbrica tiene siete criterios de 0 a 2 puntos. La tabla resume el nivel de 2 puntos de cada
uno y la sección que lo cubre.

| Criterio (nivel de 2 puntos) | Dónde se cubre |
|---|---|
| 1. Contextualización: problema claramente formulado y contextualizado, con relevancia práctica y académica | Sección 1 (la pregunta y el corpus) y sección 2 (por qué se pierde una decisión; relevancia práctica: la memoria y los resúmenes fallan; relevancia académica: falta una medición controlada) |
| 2. Trabajos relacionados: al menos dos trabajos relevantes, con análisis de cómo se vinculan con el proyecto y lo complementan | Sección 3 (tres líneas de investigación, GraphRAG; detección de decisiones en AMI; auditoría de decisiones, cada uno con qué hace, qué toma el proyecto y qué vacío aborda) y sección 5 (LLM-as-a-judge, Zheng et al., como base del juez) |
| 3. Propuesta metodológica: organizada en fases, justificada por el problema y vinculada a la literatura | Sección 4 (cuatro condiciones, con C3 como respuesta al vacío de GraphRAG; cuatro fases OE1 a OE4; criterio D16 fijado antes; partición desarrollo/evaluación) |
| 4. Modelado de datos: modelos adecuados, con justificación, limitaciones, adecuación técnica, técnicas y librerías | Sección 5 (el *pipeline* como modelo; modelos por rol y por qué; *screen* del extractor, calibración del juez, *grid search* y ablación de C1; librerías; limitaciones) |
| 5. Resultados preliminares: resultados relevantes con métricas, visualizaciones y análisis inicial coherente | Secciones 6 a 8 (kappa, corrección por condición y por tipo, D16 como resultado negativo, control C3 y su alcance descriptivo, *precision*, *recall* y F1, atribución del error, tiempo, modelos de pago, brecha del extractor, sensibilidad al chequeo de suficiencia) |
| 6. Análisis ético y profesional: riesgos, sesgos y aplicabilidad abordados con claridad | Sección 9 (sesgo por rol con amplificación por rol, tres principios y marco NIST, errores persistidos, respuestas sin respaldo, privacidad y envío a terceros, aplicabilidad) y sección 10 (límites de generalización) |
| 7. Calidad: audio y video claros, visuales que apoyan el contenido técnico | Notas de grabación y plan de láminas (una idea por lámina, título como conclusión, figuras legibles, colores fijos por condición, marco de cámara reservado) |

> **Nota sobre la rúbrica.** La versión vigente de la rúbrica suma 14 puntos (siete criterios de 0 a
> 2). Una copia anterior del material del curso decía 12; el guion cubre los siete criterios.

## Reparto de tiempos

| Bloque | Persona | Palabras | Tiempo previsto | Mensaje central |
|---|---|---|---|---|
| 1 | Jason | 374 | 0:00 – 3:25 | Problema, corpus y tres líneas de investigación |
| 2 | Germán | 459 | 3:25 – 7:25 | Condiciones, fases, modelos y límites |
| 3 | Gustavo | 526 | 7:25 – 11:35 | Resultados formales y lecturas posteriores, con su incertidumbre |
| 4 | Jason | 367 | 11:35 – 14:30 | Ética, límites, propuesta de foco para AFG3 y cierre |

El conteo corresponde al texto hablado, con las cifras decimales contadas como una palabra.
El plan propone 14:30 y deja margen hasta los 15:00 de la pauta. La lectura cronometrada
permitirá comprobar pausas, transiciones y la explicación de los gráficos. La lámina 17
cuenta con 35 segundos y la 18 con otros 35 para acompañar los análisis nuevos.

## Notas de grabación

- El texto está escrito para decirse, no para leerse. Frases cortas, una idea por oración.
- En el texto hablado cada presentador dice «yo» y «nosotros»: es la excepción a la regla
  impersonal del repositorio, que sigue valiendo para las partes escritas de este documento.
- Cada bloque abre nombrando a quien habla (la primera vez, solo con el nombre de pila) y cierra
  pasando el turno. La lámina 1 muestra los nombres completos: Jason Sepúlveda, Germán Vega y
  Gustavo Martínez.
- Los nombres de técnicas y métricas se dicen en inglés tal como son y no se traducen: RAG,
  *baseline*, *ground truth*, kappa de Cohen, *bootstrap*, *embeddings*, *pipeline*, *screen*,
  *grid search*, LLM-as-a-judge, *precision*, *recall* y F1. τ se dice «tau»; `qwen3:8b`, «quen
  tres, ocho be»; `gpt-oss:20b`, «yi pi ti oss, veinte be»; `bge-m3`, «be ge e eme tres». Cada uno
  se explica en palabras corrientes en la misma oración en que aparece por primera vez.
- Las citas entre comillas angulares que empiezan con ▶ no se dicen: marcan el momento en que
  cambia la lámina, con su título (la conclusión), la imagen y el texto mínimo en pantalla.
- **Marco de cámara.** Todas las láminas reservan a la derecha un recuadro 16:9 para la cámara de
  quien habla; el contenido va en la zona izquierda. Las figuras se escalan a esa zona y se
  comprueba que sus rótulos se lean al tamaño del video.
- **Colores fijos por condición** en todas las láminas: C0 gris, C1 azul, C2 naranja y C3 verde.
- Los gráficos parten de cero y llevan como título la conclusión, no la variable.
- Las láminas 17, 18 y 20 usan figuras exportadas por el
  [notebook 41](../../notebooks/41-jss-figuras-video-final.ipynb) a `docs/entregables/figuras/`
  (`final-extraccion-por-modelo.png`, `final-recall-necesario.png` y `final-sesgo-por-rol.png`, cada
  una con su variante `-sin-titulo`, para la lámina que ya lleva el título). Recalculan las cifras
  de los notebooks 33, 39 y 38 y se comprobaron contra los avances 18, 21 y 19.
- Las láminas de cifras muestran cada métrica una sola vez. Los intervalos van en pantalla aunque
  no siempre se digan.
- Actualizar las notas de la presentación con el texto hablado y los tiempos del plan de láminas
  antes de grabar.
- Cronometrar un ensayo completo antes de grabar. Si pasa de 14:30, aplicar la lista de recortes
  de más abajo, en orden.
- Todas las cifras salen de los avances y notebooks citados en la tabla de trazabilidad. Las
  mediciones formales cubren once series de evaluación con un modelo local y tres repeticiones;
  los análisis de los avances 18 a 21 son descriptivos y posteriores al uso de esas series.

---

## Bloque 1 — Jason (0:00 – 3:25)

### Sección 1 — La pregunta (0:00 – 0:45)

> **▶ Lámina 1 — se muestra al empezar.**
>
> Título: «Compilar o recuperar: una medición controlada del valor de una base persistente de decisiones frente a un RAG convencional». Visual: solo texto. Texto en pantalla: Jason Sepúlveda · Germán Vega · Gustavo Martínez · MDS 3060, Actividad Final de Graduación II · Pontificia Universidad Católica de Chile. Abajo, la pregunta: «¿Conviene construir una base de decisiones o basta con buscar en las transcripciones?». Sin cifras.

Hola, soy **Jason**. Junto a Germán y Gustavo presentamos el cierre de AFG2. Nuestra pregunta es cómo recuperar las decisiones de un equipo y seguir sus cambios entre reuniones. ¿Conviene construir una base de decisiones o basta con buscar en las transcripciones? Con el modelo local pequeño que evaluamos, la búsqueda de texto obtiene mejores respuestas. Un control con referencia humana muestra el potencial de la base, y los análisis posteriores ayudan a identificar qué limita su construcción y consulta. Presentamos el problema, el método, los resultados y sus implicaciones.

### Sección 2 — El problema y su relevancia (0:45 – 2:00)

> **▶ Lámina 2 — se muestra al decir «Trabajamos con el corpus AMI».**
>
> Título (conclusión): «Una decisión no está en un solo lugar, y su cambio no queda escrito». Visual: una serie de cuatro reuniones en línea (a → b → c → d); una decisión repartida en varios turnos en la reunión c y su revisión en la d, unidas por una flecha punteada con el rótulo «no está escrita en ninguna transcripción». Texto en pantalla: «Corpus AMI · público, CC BY 4.0 · equipos de 4 personas · series de 4 reuniones».
>
> **▶ Lámina 3 — se muestra al decir «La relevancia académica».**
>
> Título (conclusión): «Qué compara la medición controlada». Visual: tres casillas. Texto en pantalla: 1 cuánto vale una base de decisiones frente a un RAG · 2 cuánto cuestan los errores de construirla con una máquina · 3 cuánto aporta registrar la evolución. Pie: «AMI tiene una capa para enlazar decisiones: 47 archivos, 288 decisiones, 0 enlaces».

Trabajamos con el corpus **AMI**, que contiene unas cien horas de reuniones públicas. Usamos su escenario de diseño, donde cuatro participantes asumen roles y desarrollan un control remoto en una **serie** de cuatro reuniones. Una decisión puede quedar repartida entre una propuesta, una objeción y un acuerdo implícito. Su revisión en otra reunión exige reconstruir el vínculo. Esto importa en la práctica porque quien consulta después depende de la memoria o de un resumen. En nuestros datos hay incluso un resumen oficial que contradice a su transcripción.

La relevancia académica está en medir por separado el rendimiento de una base frente al RAG, la pérdida asociada a construirla automáticamente y su utilidad para seguir la evolución de decisiones. La capa de AMI prevista para enlazarlas contiene decisiones, pero ningún enlace.

### Sección 3 — Trabajos relacionados (2:00 – 3:25)

> **▶ Lámina 4 — se muestra al decir «Nos apoyamos en tres líneas de investigación».**
>
> Título (conclusión): «Tres líneas de investigación y su vínculo con el proyecto». Visual: tabla de tres filas y tres columnas (qué hace · qué toma el proyecto · qué vacío aborda). Texto en pantalla:
>
> | Trabajo | Qué hace | Qué toma el proyecto | Qué vacío aborda |
> |---|---|---|---|
> | Edge et al. (2024), GraphRAG [*preprint*] | Índice estructurado antes de consultar | La idea de la condición C2 | Observar el efecto de sustituir decisiones y relaciones en C3 |
> | Hsueh y Moore (2007); Fernández et al. (2008) | Detectan decisiones en AMI; entre sí, kappa negativo | Medir el acuerdo, no suponerlo | Seguir decisiones entre reuniones |
> | Murray et al. (2009), auditoría de decisiones | Personas reconstruyen la historia de una decisión | La serie completa como unidad | Una referencia reutilizable y medir a la máquina |

Nos apoyamos en **tres líneas de investigación**. **GraphRAG**, de Edge y colegas, propone construir un índice estructurado antes de consultar. Tomamos esa idea para C2 y añadimos un control, C3, que permite observar qué ocurre al sustituir las decisiones y relaciones automáticas por una referencia humana. C3 frente al RAG es una comparación descriptiva de sistemas completos. El trabajo de GraphRAG citado es un *preprint*. La segunda línea es la detección de decisiones en AMI. Hsueh y Moore, y Fernández y colegas, anotaron estas reuniones con criterios cuyo acuerdo entre sí fue negativo. El **kappa de Cohen** mide el acuerdo descontando el esperable por azar. Ese antecedente justifica medir la confiabilidad de nuestra referencia. La tercera línea es Murray y colegas, que estudiaron cómo las personas reconstruyen la historia de una decisión leyendo una serie completa. Nuestro aporte incluye una referencia reutilizable y la medición del seguimiento automático. Le paso la palabra a Germán.

---

## Bloque 2 — Germán (3:25 – 7:25)

### Sección 4 — Metodología en fases (3:25 – 5:20)

> **▶ Lámina 5 — se muestra al decir «Comparamos cuatro condiciones».**
>
> Título (conclusión): «C3 mide el cambio al incorporar decisiones y relaciones humanas». Visual: tabla de cuatro filas con el color de cada condición. Texto en pantalla: C0 sin ayuda (piso) · C1 RAG convencional (*baseline*) · C2 base automática (OpenKOS) · C3 la misma base con decisiones y relaciones de referencia humana (control). Pie: «El mismo modelo responde en las cuatro».
>
> **▶ Lámina 6 — se muestra al decir «El trabajo tiene cuatro fases».**
>
> Título (conclusión): «Cuatro fases, y cada una necesita la anterior». Visual: tira de cuatro casillas con flechas. Texto en pantalla: Fase 1 · OE1 referencia humana (*ground truth*) → Fase 2 · OE2 extracción (Experimento A) → Fase 3 · OE3 respuestas (Experimento B) → Fase 4 · OE4 atribución del error. Debajo de la fase 3: «99 preguntas · E1 hecho puntual · E2 estado vigente · E3 evolución · E4 sin respuesta».
>
> **▶ Lámina 7 — se muestra al decir «Antes de evaluar».**
>
> Título (conclusión): «El criterio de éxito se fijó antes de evaluar». Visual: `modelos-particion-desarrollo-evaluacion.png` (3 series de desarrollo y 11 de evaluación). Texto en pantalla: «D16: C2 − C1 en E3, intervalo *bootstrap* de 95 % entero sobre 0». Pie: «Evaluación intacta hasta congelar todo».

Gracias, Jason. Soy **Germán**. Comparamos **cuatro condiciones** con las mismas preguntas y el mismo generador. **C0** responde sin material de apoyo. **C1** es el **RAG**, generación aumentada por recuperación, que recupera fragmentos de transcripción y responde con ellos. **C2** usa **OpenKOS** para extraer decisiones y guardarlas con sus relaciones. **C3** sustituye esas decisiones y relaciones por la referencia humana, conservando el código de consulta y el resto de la base. La brecha entre C3 y C2 mide el cambio observado con esa sustitución. Cuando hablamos del costo de los errores, nos referimos aquí a pérdida de corrección.

El trabajo tiene **cuatro fases**, una por objetivo. **OE1** construye la referencia humana o *ground truth*. **OE2**, el Experimento A, mide cuánto encuentra la extracción. **OE3**, el Experimento B, compara las respuestas a 99 preguntas de cuatro tipos, hecho puntual, estado vigente, evolución y preguntas sin respuesta. **OE4** atribuye los errores de C2 a extracción, recuperación o síntesis.

Antes de evaluar fijamos **D16**, el criterio principal. En evolución, C2 debe superar a C1 con un intervalo de confianza de 95 % de la diferencia entero sobre cero. Usamos **bootstrap**, que recalcula sobre remuestras de preguntas. Las 14 series se dividieron en 3 de desarrollo, para ajustar, y 11 de evaluación, reservadas hasta congelar las decisiones.

### Sección 5 — Modelado de datos (5:20 – 7:25)

> **▶ Lámina 8 — se muestra al decir «Usamos modelos ya entrenados».**
>
> Título (conclusión): «No entrenamos: el modelo es el *pipeline* de cada condición». Visual: tabla de modelos por rol. Texto en pantalla:
>
> | Rol | Modelo | ¿Cómo se eligió? |
> |---|---|---|
> | Generador de respuestas (C0 a C3) | `qwen3:8b` | Modelo compartido, local |
> | Extractor de C2 | `qwen3:8b` (OpenKOS) | *Screen* de 4 modelos |
> | *Embeddings* | `bge-m3` | Heredado de OpenKOS, fiable en textos largos |
> | Verificación de suficiencia (solo C2 y C3) | `gemma4:26b-a4b` | Lo trae OpenKOS |
> | Juez (LLM-as-a-judge) | `gpt-oss:20b` | Calibración inicial en desarrollo · 42 respuestas · kappa 0,951 |
>
> Pie: «Corrida formal local con Ollama · extensión de pago identificada por separado».
>
> **▶ Lámina 9 — se muestra al decir «El extractor formal».**
>
> Título (conclusión): «El modelo más grande extrae mejor, pero cuesta hasta 3,6 veces el tiempo». Visual: `modelos-screen-extraccion-f1-costo.png` (F1 frente a tiempo de los cuatro extractores). Texto en pantalla: «Regla fijada antes · 2 series de desarrollo · decidido: `qwen3:8b`, el de OpenKOS».
>
> **▶ Lámina 10 — se muestra al decir «C1 se ajustó mediante grid search».**
>
> Título (conclusión): «Ajuste de C1 y límites del modelado». Visual: `modelos-ablacion-recuperacion.png` a la izquierda (léxico 31,4 %, denso 45,6 %, híbrido 52,0 % de la evidencia). Texto en pantalla: «*Grid search*: 32 configuraciones» · librerías: Ollama · OpenKOS 0.7.0 · sentence-transformers · scikit-learn · scipy · pandas. Recuadro «Límites»: un solo modelo pequeño · modelo y diseño confundidos · C1 sin verificación de suficiencia.

Usamos modelos ya entrenados, con ejecución local mediante **Ollama** como requisito de diseño para organizaciones con restricciones de confidencialidad. El modelo experimental es el **pipeline**, del texto a la respuesta. **qwen3:8b** redacta las respuestas de todas las condiciones. **bge-m3** produce los **embeddings**, representaciones numéricas para comparar textos. En C2 y C3, **gemma4:26b-a4b** verifica si el contexto alcanza para responder. **gpt-oss:20b** evalúa las respuestas mediante **LLM-as-a-judge**, siguiendo los antecedentes de Zheng y colegas. Se eligió una familia distinta de Qwen para reducir el riesgo de preferencia por respuestas propias. Su calibración inicial, sobre 42 respuestas de desarrollo, dio kappa 0,951. La validación formal y la del chequeo relajado se presentan por separado.

El extractor formal también es **qwen3:8b**. Un **screen** comparó cuatro modelos en desarrollo con reglas previas. El más grande mejoraba el **F1**, que combina cuántas decisiones acierta y cuántas encuentra, entre 0,17 y 0,18, con hasta 3,6 veces el tiempo. Se mantuvo el modelo que traía OpenKOS.

C1 se ajustó mediante **grid search**, que compara las combinaciones de una grilla, sobre 32 configuraciones. La búsqueda híbrida, léxica y por embeddings, entregó el 52 % de la evidencia, frente a 31 % y 46 % de sus componentes. Una **ablación** mide ese aporte quitando piezas. Usamos **Ollama, OpenKOS, sentence-transformers, scikit-learn, scipy y pandas**. En la corrida formal se evaluó un modelo pequeño y su efecto quedó confundido con el diseño de OpenKOS. Además, la verificación de suficiencia se aplica en C2 y C3. Gustavo presenta los resultados.

---

## Bloque 3 — Gustavo (7:25 – 11:35)

### Sección 6 — Referencia y comparación (7:25 – 8:40)

> **▶ Lámina 11 — se muestra al decir «Primero, la referencia».**
>
> Título (conclusión): «La referencia humana es confiable donde se midió». Visual: `resultados-oe1-kappa.png` (kappa de existencia y de tipo sobre las bandas de Landis y Koch). Texto en pantalla: «14 series · 358 decisiones · 46 relaciones». Pie: «7 de 11 series de evaluación anotadas por una sola persona».
>
> **▶ Lámina 12 — se muestra al decir «Ahora OE3».**
>
> Título (conclusión): «La base automática responde peor que buscar en el texto». Visual: `resultados-oe3-total.png` (corrección total: C0 0,16 · C1 0,72 · C2 0,49 · C3 0,80). Pie: «99 preguntas, incluidas las de E4, donde abstenerse puede ser correcto · mismo modelo · juez contrastado con revisión humana: kappa 0,807».
>
> **▶ Lámina 13 — se muestra al decir «En evolución».**
>
> Título (conclusión): «En evolución la brecha crece y el criterio principal no se respalda». Visual: `resultados-oe3-por-tipo.png` (hecho puntual, estado vigente y evolución para C1, C2 y C3). Texto en pantalla: «D16: C2 − C1 en evolución = −0,38 (intervalo de 95 %: −0,61 a −0,14)». Pie: «Resultado negativo, con dirección contraria».

Gracias, Germán. Soy **Gustavo**. Primero, la referencia, OE1. Tenemos **14 series, 358 decisiones y 46 relaciones**. Dos personas anotaron cuatro series de control. El kappa fue **0,783** para existencia de relación y **0,554** para su tipo, acuerdos sustancial y moderado. En 7 de las 11 series de evaluación anotó una sola persona.

Ahora **OE3**. La corrección total fue **0,16 en C0, 0,72 en C1, 0,49 en C2 y 0,80 en C3**. Incluye las preguntas sin respuesta, donde abstenerse es correcto. La validación formal del juez dio kappa **0,807** en corrección. C1 obtiene mejores respuestas que C2 en este montaje.

En evolución, C2 obtiene **0,17**, frente a **0,54** de C1. D16 da una diferencia de **menos 0,38**, con intervalo de menos 0,61 a menos 0,14, entero bajo cero. El criterio principal queda sin respaldo y con dirección contraria a la esperada. Este resultado negativo es parte del aporte de la medición.

### Sección 7 — Dónde se pierde el valor (8:40 – 9:50)

> **▶ Lámina 14 — se muestra al decir «En el control C3».**
>
> Título (conclusión): «C3 muestra el potencial de consultar decisiones y relaciones de referencia». Visual: diagrama de dos filas, C2 y C3, con la misma caja «código de consulta» y distintas cajas «decisiones y relaciones» (extracción automática / referencia humana). Cifra de apoyo: «Evolución · 0,17 → 0,71».
>
> **▶ Lámina 15 — se muestra al decir «La extracción formal».**
>
> Título (conclusión): «La máquina encuentra 3 de cada 10 decisiones». Visual: `resultados-oe2-embudo.png` (100 decisiones de referencia frente a 31 encontradas), con las métricas en la columna lateral. Texto en pantalla: «*Precision* 0,149 · *recall* 0,308 · F1 0,201 (τ = 0,70)». Apoyo en pantalla: «Enlaces recuperados 11/111 oportunidades acumuladas en tres repeticiones · con ambos extremos disponibles, 11/24». Pie: «Regla de alineamiento validada por una persona · 0,825 (criterio 0,80)».
>
> **▶ Lámina 16 — se muestra al decir «En OE4».**
>
> Título (conclusión): «Casi la mitad de los errores nace al extraer». Visual: `resultados-oe4-causas.png` (extracción 21, recuperación 11, síntesis 11, de 43 respuestas incorrectas). Pie: «Tiempo de pared en el Mac M4 Pro de 48 GB de la corrida formal · C2 15,3 s · C1 5,7 s».

En el control C3, al sustituir decisiones y relaciones por la referencia humana, la corrección en evolución pasa de **0,17 a 0,71**. Esto muestra el potencial de consultar esa información de referencia. La comparación de C3 frente a C1 es descriptiva.

La extracción formal encuentra unas 31 de cada 100 decisiones de referencia. Su **recall** es **0,308**, la **precision**, la proporción de lo extraído que coincide con la referencia, es **0,149** y el **F1**, **0,201**. Con el umbral de similitud tau de **0,70**, la regla de alineamiento obtuvo una concordancia humana de **0,825**, sobre el criterio de 0,80. Los enlaces recuperados fueron **11 en 111 oportunidades**, acumuladas en tres repeticiones. Cuando ambas decisiones estaban disponibles, recuperó 11 de 24.

En **OE4**, de 43 respuestas incorrectas de C2 en hechos puntuales, **21** se atribuyen a extracción, 11 a recuperación y 11 a síntesis. En el equipo local de la corrida formal, una consulta de C2 tarda **15,3 segundos**, frente a **5,7** de C1.

### Sección 8 — Tres análisis posteriores (9:50 – 11:35)

> **▶ Lámina 17 — se muestra al decir «Tras el preinforme».**
>
> Título (conclusión): «Extractores más capaces encuentran más decisiones». Visual: `final-extraccion-por-modelo-sin-titulo.png` (*recall* y F1 de los seis modelos y de las dos líneas base, con los cuatro que mejoran marcados); respaldo: la tabla del avance 18, sección 3. Texto en pantalla: «4 de 6 mejoran (regla fijada antes) · mejor *recall* 0,71 frente a 0,31 · costo calculado por tokens y tarifas, pilotos y corridas: USD 70,93». Pie: «Descriptivo: las series de evaluación ya se habían usado».
>
> **▶ Lámina 18 — se muestra al decir «Para estimar cuánto tendría que mejorar».**
>
> Título (conclusión): «Proyección lineal y respuestas observadas con los nuevos extractores». Visual: `final-recall-necesario-sin-titulo.png` (*recall* necesario en E3, 0,79 con intervalo de 0,52 a 0,96, frente a la corrida formal, 0,31, y a cada modelo de pago, el mejor 0,71). Texto en pantalla: «C1 formal 0,54 · C1 actual 0,43. Ningún extractor demuestra superar a C1 actual. Medias de C2 en E3 de 0,17 a 0,38, con intervalos que en su mayoría incluyen el empate». Pie: «Proyección exploratoria entre dos condiciones formales · recall global fijo · intervalo condicionado al supuesto lineal».
>
> **▶ Lámina 19 — se muestra al decir «También tratamos la suficiencia».**
>
> Título (conclusión): «Relajar la verificación de suficiencia: lectura no concluyente». Visual: tabla de dos filas. Texto en pantalla:
>
> | Condición | Corrección | Respuestas sin respaldo | Veredicto de la regla |
> |---|---|---|---|
> | C2 | +18,0 puntos | +34,7 puntos | Cambia abstenciones por respuestas sin respaldo, no concluyente |
> | C3 | +6,3 puntos | +7,7 puntos (límite inferior 0) | Mejora estimada en el borde, no concluyente |
>
> Pie: «Estimaciones del juez en E1 a E3, 74 preguntas y tres repeticiones. Verificación humana del juez, 60 respuestas: kappa 0,500 en corrección (umbral 0,70) → ambos veredictos no concluyentes».

Tras el preinforme ampliamos el análisis para recoger las observaciones docentes. Probamos seis extractores de pago de OpenAI, Anthropic y Google. **Cuatro mejoran** la extracción según la regla previa, y el mejor recall llega a **0,71**, frente a **0,31** formal. El costo calculado por tokens y tarifas, incluyendo pilotos y corridas, fue **70,93 dólares**. Esta extensión es descriptiva.

Para estimar cuánto tendría que mejorar la extracción, trazamos una recta entre C2 y C3 formales. Proyecta un recall de **0,79**, con intervalo de **0,52 a 0,96**, bajo ese supuesto. Después medimos respuestas con los nuevos extractores y C1 de la infraestructura actual. Ninguno demuestra superar a C1. Las medias de C2 van de **0,17 a 0,38**, frente a **0,43**, y la mayoría de los intervalos incluye el empate. La proyección orienta, pero mejorar la extracción todavía fue insuficiente para demostrar una ventaja.

También tratamos la suficiencia como parámetro. En las **74 preguntas de E1 a E3**, según el juez, apagar el chequeo aumenta la corrección de C2 en **18 puntos** y las respuestas sin respaldo en **34,7**. En C3, los aumentos son **6,3 y 7,7 puntos**. Ambas lecturas son **no concluyentes**. La verificación humana de 60 respuestas dio kappa **0,500** en corrección, bajo el umbral de 0,70. Jason sigue con la ética y el cierre.

---

## Bloque 4 — Jason (11:35 – 14:30)

### Sección 9 — Análisis ético y profesional (11:35 – 13:25)

> **▶ Lámina 20 — se muestra al decir «Vuelvo yo, con el análisis ético».**
>
> Título (conclusión): «La extracción pierde una proporción mayor de decisiones del diseñador de interfaz». Visual: `final-sesgo-por-rol-sin-titulo.png` (índice de amplificación por rol con su intervalo de 95 % y la referencia en 1). Texto en pantalla, como respaldo o apoyo de la figura:
>
> | Rol | En la referencia | En lo recuperado | Amplificación (intervalo de 95 %) | Lectura |
> |---|---|---|---|---|
> | Jefe de proyecto (PM) | 46,3 % | 53,9 % | 1,16 (1,02 a 1,30) | Amplifica, frágil |
> | Experto en marketing (ME) | 18,9 % | 17,2 % | 0,91 (0,66 a 1,16) | Hereda |
> | Diseñador de interfaz (UI) | 15,1 % | 6,5 % | 0,43 (0,23 a 0,66) | Subrepresenta, lo más firme |
> | Diseñador industrial (ID) | 19,7 % | 22,4 % | 1,14 (0,88 a 1,42) | Hereda |
>
> Pie: «Amplificación por rol = proporción en lo recuperado ÷ proporción en la referencia · 1 = refleja la fuente · métrica fijada antes de los datos».
>
> **▶ Lámina 21 — se muestra al decir «La responsabilidad».**
>
> Título (conclusión): «Responsabilidad, transparencia y privacidad en este montaje». Visual: tres columnas con un ícono cada una. Texto en pantalla: Responsabilidad · un error extraído se lee en cada consulta → OE4 · Transparencia · falla de citación cuando falta una cita válida · lectura del chequeo no concluyente · Privacidad · corpus público y anonimizado; ejecución local como requisito; extensión de pago declarada. Pie: «Marco: NIST AI RMF 1.0, funciones *Measure* y *Manage*».

Vuelvo yo, con el análisis ético. Nos apoyamos en transparencia, justicia y responsabilidad, y en el marco NIST. Una observación docente pidió combinar el peso de los roles en la fuente y en lo recuperado. La **amplificación por rol** divide su proporción entre las decisiones recuperadas por su proporción en la referencia. Con valor uno, el peso coincide. El jefe de proyecto pasa de **46,3 % a 53,9 %**, una razón de **1,16**. Es un indicio frágil que desaparece en los análisis más exigentes. El diseñador de interfaz pasa de **15,1 % a 6,5 %**, una razón de **0,43**. Su subrepresentación se mantiene en dos de tres sensibilidades. Estos resultados describen una pérdida desigual entre roles en la extracción evaluada.

La responsabilidad se vincula a OE4, porque un error persistido puede reaparecer en consultas posteriores. Para la transparencia distinguimos corrección, respaldo y citación. Una respuesta correcta sin cita válida falla en citación. La lectura del chequeo relajado conserva su carácter no concluyente. En privacidad, el proyecto adopta ejecución local para el entorno confidencial considerado. La extensión de pago utilizó transcripciones públicas de AMI y declaró su envío a terceros. El juicio profesional es acotar la recomendación a la evidencia de este montaje y publicar resultados agregados.

### Sección 10 — Limitaciones, próximos pasos y cierre (13:25 – 14:30)

> **▶ Lámina 22 — se muestra al decir «Las limitaciones».**
>
> Título (conclusión): «Las cifras describen este caso y no se generalizan». Visual: lista de cuatro viñetas cortas. Texto en pantalla: un modelo local pequeño y una corrida formal, con tres repeticiones · 99 preguntas, intervalos amplios · un corpus en inglés, con un escenario de diseño · juez confiable en corrección formal, no en evidencia ni en H4.
>
> **▶ Lámina 23 — se muestra al decir «Como propuesta para AFG3».**
>
> Título (conclusión): «Propuesta de foco para AFG3, sujeta al acuerdo del equipo». Visual: tres casillas numeradas. Texto en pantalla: foco propuesto, diagnóstico de recuperación, suficiencia y respuesta de OpenKOS · soporte, evaluación confiable de respuestas nuevas · líneas complementarias, H4 y ampliación de la referencia. Motivación: C2 se abstiene en 53 % a 72 % de las preguntas de evolución. Pie: «Propuesta complementaria para discutir en el issue #341 · pendiente del acuerdo del equipo».
>
> **▶ Lámina 24 — se muestra al decir «Volviendo a la pregunta inicial».**
>
> Título (conclusión): «Potencial del control y desafíos de la construcción y consulta automáticas». Visual: la pregunta de la lámina 1 y dos cifras grandes. Texto en pantalla: «Corrida formal · C1 RAG 0,72 · C2 automática 0,49 · C3 referencia humana 0,80. Total de 99 preguntas, incluidas las de E4. C3 frente a C1 es descriptivo».

Las limitaciones incluyen un modelo local pequeño en la corrida formal, tres repeticiones y 99 preguntas con intervalos amplios. AMI aporta un escenario de diseño en inglés. El juez alcanzó el criterio en corrección formal, con limitaciones específicas en C0, pero quedó bajo el umbral en evidencia y en el chequeo relajado. H4 sigue sin una evaluación confiable.

Como propuesta para AFG3, sugerimos concentrar el diagnóstico en recuperación, suficiencia y respuesta de OpenKOS. C2 se abstiene entre el **53 % y el 72 %** en evolución, según el extractor. Una evaluación confiable de las nuevas respuestas serviría de soporte para probar cambios controlados. H4 y la ampliación de la referencia quedarían como líneas complementarias. Esta priorización se propone para revisión y acuerdo del equipo.

Volviendo a la pregunta inicial, en la corrida formal C1 obtiene **0,72**, C2 **0,49** y C3 **0,80**. El control muestra potencial con referencia humana. La extracción y las etapas posteriores siguen planteando desafíos. Gracias por su atención.

---

## Lista de recortes

Se sugieren estos recortes para el ensayo, según la fluidez de cada presentador.

Si un ensayo pasa de 14:30, recortar en este orden y volver a cronometrar después de cada paso.
Nunca se recortan los objetivos, las explicaciones de las métricas, el bloque de ética, el costo total ni las menciones a la retroalimentación del equipo docente.

| Orden | Qué se podría abreviar | Sección | Apoyo que permanece en pantalla |
|---|---|---|---|
| 1 | La mención oral de los tiempos de consulta | 7 | Lámina 16, tiempo y hardware |
| 2 | El detalle oral de la ablación de C1 | 5 | Lámina 10, tres canales y sus resultados |
| 3 | Los extremos del intervalo dichos en voz | 6 y 8 | Láminas 13 y 18, intervalo y alcance |
| 4 | El ejemplo del resumen que contradice la transcripción | 2 | La motivación práctica del problema |

Conviene conservar en voz los objetivos, la explicación de las métricas, el alcance de C3,
la incertidumbre de los análisis posteriores, el costo calculado y la propuesta de continuidad.

---

## Trazabilidad de las cifras dichas en cámara

Cada fila lista una cifra, dónde se dice y su fuente. Las series son de evaluación salvo que se
indique otra cosa: ninguna fila contiene texto de decisiones, transcripciones, preguntas ni
respuestas.

| Sección | Palabras | Cifra o dato | Fuente |
|---|---|---|---|
| 1 | 90 | Sin cifras; la pregunta y el adelanto de la respuesta | 13, «En una página»; pre-informe 02, título |
| 2 | 130 | AMI completo de unas cien horas; subconjunto de escenario de diseño, cuatro participantes con roles y series de cuatro reuniones, CC BY 4.0 | 02, §1 y §2 |
| 2 |  | Resumen oficial que contradice a su transcripción (serie de desarrollo; no se dice el contenido) | 01, «Una historia que ocurre en cualquier organización»; 05, §1 |
| 2 |  | Qué compara la medición controlada | 01, §5 |
| 2 |  | Capa de enlace de AMI: 47 archivos, 288 decisiones, 0 enlaces (solo en pantalla) | 01, §4 |
| 3 | 154 | GraphRAG (Edge et al., 2024, *preprint*), una de tres líneas de investigación; alcance de C3 conforme al ADR 0013 | 04, «Trabajos relacionados», primer grupo; 01, §2 |
| 3 |  | Hsueh y Moore (2007a) y Fernández et al. (2008): kappa negativo entre ambos | 04, «Trabajos relacionados», segundo grupo; 01, §3 |
| 3 |  | Murray et al. (2009): auditoría de decisiones sin datos reutilizables | 04, «Trabajos relacionados», tercer grupo |
| 4 | 212 | Cuatro condiciones C0 a C3; C3 con decisiones y relaciones humanas, el mismo código de consulta y el resto de la base de C2 | 06, «El experimento en una página»; 13, §1 |
| 4 |  | Cuatro fases, una por objetivo (OE1 a OE4); 99 preguntas en cuatro estratos | 06, «El experimento en una página»; 03, OE3 (v5.1: 25 por estrato, 24 en E3); 13, §7 |
| 4 |  | D16: diferencia pareada C2 − C1 en E3, intervalo *bootstrap* de 95 % entero sobre 0 | 08, §6 |
| 4 |  | 14 series: 3 de desarrollo y 11 de evaluación; `modelos-particion-desarrollo-evaluacion.png` | 02, §4.3; 09, §4 |
| 5 | 247 | Nada se entrena; el *pipeline* como modelo; ejecución local con Ollama | 09, §1 |
| 5 |  | Modelos por rol: `qwen3:8b`, `bge-m3`, `gemma4:26b-a4b`, `gpt-oss:20b` | 09, §6 (tabla de roles) y §6.1 |
| 5 |  | *Screen* de cuatro extractores: `qwen3.6:27b` gana 0,17 a 0,18 de F1 y tarda 1,8 a 3,6 veces más; decidido `qwen3:8b` (ADR 0015); `modelos-screen-extraccion-f1-costo.png` | 09, §6.2 |
| 5 |  | Juez: familia distinta de Qwen, 42 respuestas etiquetadas a mano, kappa 0,951; Zheng et al. (2023), Wang et al. (2024), Panickssery et al. (2024) | 09, §6.3; 04, «Trabajos relacionados», cuarto grupo |
| 5 |  | *Grid search* de 32 configuraciones; ablación: híbrido 52,0 %, denso 45,6 %, léxico 31,4 % de la evidencia; `modelos-ablacion-recuperacion.png` | 09, §7.1 y §7.2 (historial v10.0) |
| 5 |  | Librerías: Ollama, OpenKOS 0.7.0, sentence-transformers, scikit-learn, scipy, pandas | `pyproject.toml` (dependencias y extras `instrument`, `llm` y `embeddings`); 06-jss-guion-video-afg2-semana4, lámina 13 |
| 5 |  | Límites: un modelo pequeño confundido con el diseño de OpenKOS; C1 sin verificación de suficiencia | 13, §4 punto 2 y §7; 09, §6.5 (limitación declarada) |
| 6 | 150 | 14 series, 358 decisiones, 46 relaciones; kappa 0,783 (existencia) y 0,554 (tipo); 7 de 11 series con un solo anotador; `resultados-oe1-kappa.png` | 13, §2 y §2.1; 10 |
| 6 |  | Corrección total: C0 0,16 · C1 0,72 · C2 0,49 · C3 0,80; `resultados-oe3-total.png` | 13, §2.3 |
| 6 |  | Kappa del juez en corrección frente a revisión humana: 0,807 | 12, §4.1; 13, §7 |
| 6 |  | Evolución: C1 0,54, C2 0,17; `resultados-oe3-por-tipo.png` | 13, §2.3 |
| 6 |  | D16: −0,38, intervalo de 95 % de −0,61 a −0,14 | 13, §3; 12, §3.2 |
| 7 | 162 | Evolución 0,17 → 0,71 al sustituir decisiones y relaciones, con el mismo código de consulta | 13, §4 punto 1 |
| 7 |  | Enlaces 11/111 oportunidades acumuladas en tres repeticiones y 11/24 con ambos extremos disponibles; 31 de cada 100; *recall* 0,308, *precision* 0,149, F1 0,201, τ = 0,70; concordancia de la regla de alineamiento 0,825 frente a 0,80; `resultados-oe2-embudo.png` | 13, §2 (OE2) y §2.2; nb. 28, §3.1 |
| 7 |  | OE4: 21, 11 y 11 de 43 respuestas incorrectas en hechos puntuales; `resultados-oe4-causas.png` | 13, §2 (OE4) y §2.4 |
| 7 |  | 15,3 s por consulta a la base frente a 5,7 s al RAG | 13, §5 |
| 8 | 214 | Seis modelos de pago; 4 de 6 mejoran con la regla del ADR 0026; mejor *recall* 0,71 frente a 0,31; USD 70,93 calculados por tokens y tarifas, pilotos USD 2,58 más corridas completas USD 68,35 | 18 (v2.3), «En una página» y §3; 15 a 17, §3; nb. 33, §5 y §6 |
| 8 |  | Proyección lineal formal en E3 de 0,787 (dicho 0,79), intervalo de 0,52 a 0,96, con recall global fijo | 21, §3 y «En una página»; nb. 39, §3 |
| 8 |  | Medias de C2 entre 0,17 y 0,38 frente a C1 actual 0,43; mayoría de intervalos incluye el empate. La proyección usa C1 formal 0,54 | 21, §6; 18, §7; nb. 33, §8 |
| 8 |  | Según el juez, chequeo apagado sobre 74 preguntas E1 a E3: C2 +18,0 y +34,7 puntos; C3 +6,3 y +7,7. Lectura no concluyente | 20, §3.1 y §3.2; nb. 40, §3 |
| 8 |  | Verificación humana del juez: 60 respuestas, kappa 0,500 en corrección, umbral 0,70; veredictos no concluyentes; la corrida formal sigue siendo la referencia | 20, §4 y §5 (v2.1); 22, §3; nb. 40, §7 |
| 9 | 206 | Tres principios y NIST AI RMF 1.0 (*Measure* y *Manage*) | 05, «Por qué tres principios» y §3 |
| 9 |  | Amplificación por rol fijada antes de los datos; PM 46,3 % → 53,9 %, razón 1,16 (1,02 a 1,30), frágil; UI 15,1 % → 6,5 %, razón 0,43 (0,23 a 0,66), lo más firme; ME y ID en pantalla | 19, «En una página», §3.1 y §3.2; 05, §2; nb. 38, §3 y §4 |
| 9 |  | Error persistido medido en OE4; ausencia de cita válida como falla de citación, corrección y respaldo evaluados por separado | 05, §1 y §3; 08, §4.4; ADR 0009 |
| 9 |  | Corpus público y anonimizado; requisito local para el entorno confidencial considerado; envío a terceros declarado para la extensión de pago | 05, «Aclaración necesaria sobre privacidad»; 18, §9 |
| 9 |  | No respaldan reemplazar la búsqueda de texto por una base automática con un modelo pequeño | 13, §6 |
| 10 | 161 | Un modelo pequeño, una corrida formal, tres repeticiones, 99 preguntas, corpus en inglés, juez no confiable en evidencia (0,438) ni en H4 | 13, §7 y §3 |
| 10 |  | C2 se abstiene en 53 % a 72 % de las preguntas de E3 según el extractor | 21, §8; 18, §7 |
| 10 |  | Foco propuesto para discusión, recuperación, suficiencia y respuesta de OpenKOS con evaluación confiable; H4 y ampliación de referencia como líneas complementarias; pendiente del acuerdo del equipo (issue #341) | 13, §8; 21, §8; 22, §3; propuesta del avance 23 |
| 10 |  | C1 0,72, C2 0,49 y C3 0,80 (lámina 24), total de 99 preguntas incluidas las de E4; C3 frente a C1 descriptivo | 13, «En una página» |

Las fuentes se citan por número de avance (01 = `docs/avances/01-jss-problema.md`, 02 =
`02-jss-fuente-de-datos.md`, 04 = `04-jss-bibliografia.md`, 05 = `05-jss-aspectos-eticos.md`, 06 =
`06-jss-metodologia.md`, 08 = `08-jss-metricas-y-criterio-de-exito.md`, 09 =
`09-jss-modelos-y-justificacion.md`, 10 = `10-jss-confiabilidad-de-la-referencia.md`, 12 =
`12-jss-resultados-experimento-b.md`, 13 = `13-jss-conclusiones.md`, 18 =
`18-jss-extension-modelos-de-pago.md`, 19 = `19-jss-sesgo-por-rol.md`, 20 =
`20-jss-sensibilidad-suficiencia.md`, 21 = `21-jss-brecha-del-extractor.md`, 22 =
`22-jss-retroalimentacion-preinforme-02.md`), sección y notebook (nb.).

## Plan de láminas

La [propuesta de revisión del avance 23](../avances/23-gm-propuesta-presentacion-final.md)
reúne los ajustes sugeridos para trasladar este guion a la PPT y el aporte de cada uno.

Esta tabla guía la construcción de la presentación y sus notas. Una idea por lámina, con la
título que identifique el análisis o su resultado, el mínimo de texto y el marco de cámara a la derecha.

| N.º | Título (conclusión) | Visual | Presenta | Tiempo |
|---|---|---|---|---|
| 1 | Compilar o recuperar (título del proyecto) | Texto: título, nombres completos, curso y la pregunta | Jason | 0:00 – 0:45 |
| 2 | Una decisión no está en un solo lugar, y su cambio no queda escrito | Diagrama de una serie de cuatro reuniones | Jason | 0:45 – 1:35 |
| 3 | Qué compara la medición controlada | Tres casillas | Jason | 1:35 – 2:00 |
| 4 | Tres líneas de investigación y su vínculo con el proyecto | Tabla de tres líneas de investigación | Jason | 2:00 – 3:25 |
| 5 | C3 mide el cambio al incorporar decisiones y relaciones humanas | Tabla C0 a C3 con colores | Germán | 3:25 – 4:15 |
| 6 | Cuatro fases, y cada una necesita la anterior | Tira de cuatro fases OE1 a OE4 | Germán | 4:15 – 4:50 |
| 7 | El criterio de éxito se fijó antes de evaluar | `modelos-particion-desarrollo-evaluacion.png` y D16 | Germán | 4:50 – 5:20 |
| 8 | No entrenamos: el modelo es el *pipeline* de cada condición | Tabla de modelos por rol | Germán | 5:20 – 6:25 |
| 9 | El modelo más grande extrae mejor, pero cuesta hasta 3,6 veces el tiempo | `modelos-screen-extraccion-f1-costo.png` | Germán | 6:25 – 6:45 |
| 10 | Ajuste de C1 y límites del modelado | `modelos-ablacion-recuperacion.png`, librerías y límites | Germán | 6:45 – 7:25 |
| 11 | La referencia humana es confiable donde se midió | `resultados-oe1-kappa.png` | Gustavo | 7:25 – 7:50 |
| 12 | La base automática responde peor que buscar en el texto | `resultados-oe3-total.png` | Gustavo | 7:50 – 8:15 |
| 13 | En evolución la brecha crece y el criterio principal no se respalda | `resultados-oe3-por-tipo.png` y D16 | Gustavo | 8:15 – 8:40 |
| 14 | C3 muestra el potencial de consultar decisiones y relaciones de referencia | Diagrama C2 y C3, con decisiones y relaciones | Gustavo | 8:40 – 9:00 |
| 15 | La máquina encuentra 3 de cada 10 decisiones | `resultados-oe2-embudo.png` | Gustavo | 9:00 – 9:35 |
| 16 | Casi la mitad de los errores nace al extraer | `resultados-oe4-causas.png` | Gustavo | 9:35 – 9:50 |
| 17 | Extractores más capaces encuentran más decisiones | `final-extraccion-por-modelo.png` (notebook 41) | Gustavo | 9:50 – 10:25 |
| 18 | Proyección lineal y respuestas observadas con los nuevos extractores | `final-recall-necesario.png` (notebook 41) | Gustavo | 10:25 – 11:00 |
| 19 | Relajar la verificación de suficiencia: lectura no concluyente | Tabla de dos filas y kappa del juez | Gustavo | 11:00 – 11:35 |
| 20 | La extracción pierde una proporción mayor de decisiones del diseñador de interfaz | `final-sesgo-por-rol.png` (notebook 41) y tabla de cuatro roles | Jason | 11:35 – 12:40 |
| 21 | Responsabilidad, transparencia y privacidad en este montaje | Tres columnas: responsabilidad, transparencia, privacidad | Jason | 12:40 – 13:25 |
| 22 | Las cifras describen este caso y no se generalizan | Lista de limitaciones | Jason | 13:25 – 13:45 |
| 23 | Propuesta de foco para AFG3, sujeta al acuerdo del equipo | Foco propuesto, evaluación de soporte y líneas complementarias | Jason | 13:45 – 14:10 |
| 24 | Potencial del control y desafíos de la construcción y consulta automáticas | Pregunta inicial y C1, C2 y C3 | Jason | 14:10 – 14:30 |
