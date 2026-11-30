# Guion — Presentación final de AFG2, semana 8: del problema a los resultados

| | |
|---|---|
| **Entrega** | Presentación final de AFG2 (semana 8), en video, evaluada solo por el equipo docente |
| **Fecha de envío** | Pendiente |
| **Versión** | 1.2 |
| **Construido desde** | `docs/avances/01-jss-problema.md` v1.4 · `02-jss-fuente-de-datos.md` v1.6 · `03-jss-objetivos.md` v6.0 · `04-jss-bibliografia.md` v1.7 (trabajos relacionados) · `05-jss-aspectos-eticos.md` v2.4 · `06-jss-metodologia.md` v11.1 · `08-jss-metricas-y-criterio-de-exito.md` v9.0 · `09-jss-modelos-y-justificacion.md` v13.0 · `10-jss-confiabilidad-de-la-referencia.md` v2.0 · `11-jss-resultados-experimento-a.md` v1.1 · `12-jss-resultados-experimento-b.md` v1.2 · `13-jss-conclusiones.md` v1.2 (fuente principal de las cifras formales) · `18-jss-extension-modelos-de-pago.md` v2.1 · `19-jss-sesgo-por-rol.md` v1.1 · `20-jss-sensibilidad-suficiencia.md` v2.0 · `21-jss-brecha-del-extractor.md` v1.1 · `22-jss-retroalimentacion-preinforme-02.md` v1.1 · `docs/avances/informes/02-jss-pre-informe.md` v1.4 (título y encuadre para un lector externo; solo lectura) · `07-jss-guion-video-afg2-semana7.md` v1.3 (continuidad con el video #3) · figuras de `docs/entregables/figuras/` (las `final-*` del notebook 41) |
| **Duración objetivo** | 14:00 (máximo de la rúbrica: 15:00) |
| **Formato** | Tres presentadores en cuatro bloques consecutivos, en este orden: Jason, Germán, Gustavo, Jason. El plan de láminas sirve de referencia para construir las diapositivas de apoyo, que se hacen fuera del repositorio |
| **Extensión hablada** | 1.961 palabras, repartidas en 465 + 546 + 528 + 422. A 145 palabras por minuto son 13:31 y a 140, 14:00. Hay que grabar a 145 palabras por minuto o más; si un ensayo pasa de 14:00, aplicar la lista de recortes |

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

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

## Qué pide el curso y dónde se cubre

Objetivo de la entrega según la pauta: integrar todo el trabajo de AFG2, desde la
contextualización del problema hasta los resultados, y demostrar que se aplicó la metodología
propuesta, se ejecutaron modelos adecuados y se analizaron críticamente los resultados, con
enfoque profesional y ético. Formato: video de 15 minutos como máximo; el equipo se fija 14:00.
Las recomendaciones de la semana 8 piden contarlo como relato (problema → método → resultados →
reflexiones), no ocultar los resultados negativos sino explicarlos y conectarlos con ajustes
futuros, y apoyarse en gráficos y tablas.

La rúbrica tiene siete criterios de 0 a 2 puntos. La tabla resume el nivel de 2 puntos de cada
uno y la sección que lo cubre.

| Criterio (nivel de 2 puntos) | Dónde se cubre |
|---|---|
| 1. Contextualización: problema claramente formulado y contextualizado, con relevancia práctica y académica | Sección 1 (la pregunta y el corpus) y sección 2 (por qué se pierde una decisión; relevancia práctica: la memoria y los resúmenes fallan; relevancia académica: falta una medición controlada) |
| 2. Trabajos relacionados: al menos dos trabajos relevantes, con análisis de cómo se vinculan con el proyecto y lo complementan | Sección 3 (tres trabajos: GraphRAG; detección de decisiones en AMI; auditoría de decisiones, cada uno con qué hace, qué toma el proyecto y qué vacío aborda) y sección 5 (LLM-as-a-judge, Zheng et al., como base del juez) |
| 3. Propuesta metodológica: organizada en fases, justificada por el problema y vinculada a la literatura | Sección 4 (cuatro condiciones, con C3 como respuesta al vacío de GraphRAG; cuatro fases OE1 a OE4; criterio D16 fijado antes; partición desarrollo/evaluación) |
| 4. Modelado de datos: modelos adecuados, con justificación, limitaciones, adecuación técnica, técnicas y librerías | Sección 5 (el *pipeline* como modelo; modelos por rol y por qué; *screen* del extractor, calibración del juez, *grid search* y ablación de C1; librerías; limitaciones) |
| 5. Resultados preliminares: resultados relevantes con métricas, visualizaciones y análisis inicial coherente | Secciones 6 a 8 (kappa, corrección por condición y por tipo, D16 como resultado negativo, control C3, *precision*, *recall* y F1, atribución del error, tiempo, modelos de pago, brecha del extractor, sensibilidad al chequeo de suficiencia) |
| 6. Análisis ético y profesional: riesgos, sesgos y aplicabilidad abordados con claridad | Sección 9 (sesgo por rol con amplificación por rol, tres principios y marco NIST, errores persistidos, respuestas sin respaldo, privacidad y envío a terceros, aplicabilidad) y sección 10 (límites de generalización) |
| 7. Calidad: audio y video claros, visuales que apoyan el contenido técnico | Notas de grabación y plan de láminas (una idea por lámina, título como conclusión, figuras legibles, colores fijos por condición, marco de cámara reservado) |

> **Nota sobre la rúbrica.** La versión vigente de la rúbrica suma 14 puntos (siete criterios de 0 a
> 2). Una copia anterior del material del curso decía 12; el guion cubre los siete criterios.

## Reparto de tiempos

| Bloque | Persona | Palabras | Tiempo previsto | Mensaje central |
|---|---|---|---|---|
| 1 La pregunta (0:00 – 0:50), 2 El problema y su relevancia (0:50 – 2:00) y 3 Trabajos relacionados (2:00 – 3:25) | Jason | 465 | 0:00 – 3:25 | Las decisiones y sus cambios quedan enterrados en el texto; falta una medición controlada; tres trabajos y el vacío que aborda el proyecto frente a cada uno |
| 4 Metodología en fases (3:25 – 5:20) y 5 Modelado de datos (5:20 – 7:25) | Germán | 546 | 3:25 – 7:25 | Cuatro condiciones, cuatro fases y un criterio fijado antes; el *pipeline* como modelo, modelos por rol con su justificación, librerías y límites |
| 6 Referencia y comparación (7:25 – 8:40), 7 Dónde se pierde el valor (8:40 – 9:40) y 8 Tres análisis posteriores (9:40 – 11:10) | Gustavo | 528 | 7:25 – 11:10 | Referencia confiable; la base automática responde peor que el texto y D16 no se respalda; el control C3 ubica la pérdida en la extracción; extractores de pago, brecha del extractor y chequeo de suficiencia (no concluyente) |
| 9 Análisis ético y profesional (11:10 – 13:00) y 10 Limitaciones, próximos pasos y cierre (13:00 – 14:00) | Jason | 422 | 11:10 – 14:00 | El sistema hereda la jerarquía y subrepresenta al diseñador de interfaz; riesgos, privacidad y aplicabilidad; límites, líneas abiertas y cierre |

Reparto por persona: Jason 465 + 422 = 887 palabras, Germán 546, Gustavo 528. Gustavo pasa de la
parte más corta del video #3 (218 palabras) a un bloque completo de resultados, con los tres
análisis posteriores al pre-informe 02. Las palabras por
sección están en la tabla de trazabilidad.

**Cómo se contó.** Se cuentan las palabras de las líneas de texto hablado de cada bloque, es decir,
las que no empiezan con `>` (indicaciones de lámina) ni con `#` (títulos). Las cifras con coma
decimal cuentan como una palabra y las negritas no alteran el conteo. La duración se calcula como
palabras ÷ 145 y palabras ÷ 140; la diferencia con 14:00 queda para pausas y cambios de lámina.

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
- Cronometrar un ensayo completo antes de grabar. Si pasa de 14:00, aplicar la lista de recortes
  de más abajo, en orden.
- Todas las cifras salen de los avances y notebooks citados en la tabla de trazabilidad. Las
  mediciones formales cubren once series de evaluación con un modelo local y tres repeticiones;
  los análisis de los avances 18 a 21 son descriptivos y posteriores al uso de esas series.

---

## Bloque 1 — Jason (0:00 – 3:25)

### Sección 1 — La pregunta (0:00 – 0:50)

> **▶ Lámina 1 — se muestra al empezar.**
>
> Título: «Compilar o recuperar: una medición controlada del valor de una base persistente de decisiones frente a un RAG convencional». Visual: solo texto. Texto en pantalla: Jason Sepúlveda · Germán Vega · Gustavo Martínez · MDS 3060, Actividad Final de Graduación II · Pontificia Universidad Católica de Chile. Abajo, la pregunta: «¿Conviene construir una base de decisiones o basta con buscar en las transcripciones?». Sin cifras.

Hola, soy **Jason**. Junto a Germán y Gustavo presentamos el cierre de AFG2 de nuestro proyecto. Hoy casi toda reunión se graba y se transcribe, pero las decisiones, y cómo cambian de una reunión a otra, quedan enterradas en texto conversacional. Nuestra pregunta es: para saber qué decidió un equipo y cómo cambió esa decisión, ¿conviene que una máquina construya una base de decisiones, o basta con buscar en las transcripciones? Adelanto la respuesta: con un modelo local pequeño, buscar en el texto gana. Pero un experimento de control mostró dónde se pierde el valor. Eso contamos hoy: el problema, el método, los resultados y lo que significan.

### Sección 2 — El problema y su relevancia (0:50 – 2:00)

> **▶ Lámina 2 — se muestra al decir «Trabajamos con el corpus AMI».**
>
> Título (conclusión): «Una decisión no está en un solo lugar, y su cambio no queda escrito». Visual: una serie de cuatro reuniones en línea (a → b → c → d); una decisión repartida en varios turnos en la reunión c y su revisión en la d, unidas por una flecha punteada con el rótulo «no está escrita en ninguna transcripción». Texto en pantalla: «Corpus AMI · público, CC BY 4.0 · equipos de 4 personas · series de 4 reuniones».
>
> **▶ Lámina 3 — se muestra al decir «Falta una medición controlada».**
>
> Título (conclusión): «Falta una medición controlada que separe tres cosas». Visual: tres casillas. Texto en pantalla: 1 cuánto vale una base de decisiones frente a un RAG · 2 cuánto cuestan los errores de construirla con una máquina · 3 cuánto aporta registrar la evolución. Pie: «AMI tiene una capa para enlazar decisiones: 47 archivos, 288 decisiones, 0 enlaces».

Trabajamos con el corpus **AMI**: unas cien horas de reuniones reales y públicas, en las que equipos de cuatro personas diseñan un control remoto a lo largo de una **serie** de cuatro reuniones. Ahí se ve el problema. Una decisión rara vez cabe en un turno: alguien propone, otro objeta y el acuerdo queda implícito. Y cuando el equipo la revisa en la reunión siguiente, ninguna transcripción dice que esa conversación cambia la anterior. La relevancia práctica es directa: quien pregunta meses después qué se decidió termina confiando en la memoria de alguien o en un resumen, y en nuestros datos hay un resumen oficial que contradice a su transcripción. La relevancia académica: **falta una medición controlada** que separe tres cosas. Cuánto vale una base de decisiones frente a un RAG, cuánto cuestan los errores de construirla con una máquina y cuánto aporta registrar la evolución. Incluso la capa de AMI pensada para enlazar decisiones no trae ningún enlace.

### Sección 3 — Trabajos relacionados (2:00 – 3:25)

> **▶ Lámina 4 — se muestra al decir «Nos apoyamos en tres trabajos».**
>
> Título (conclusión): «Tres trabajos cercanos, tres vacíos que el proyecto aborda». Visual: tabla de tres filas y tres columnas (qué hace · qué toma el proyecto · qué vacío aborda). Texto en pantalla:
>
> | Trabajo | Qué hace | Qué toma el proyecto | Qué vacío aborda |
> |---|---|---|---|
> | Edge et al. (2024), GraphRAG [*preprint*] | Índice estructurado antes de consultar | La idea de la condición C2 | Separar estructura y modelo: control C3 |
> | Hsueh y Moore (2007); Fernández et al. (2008) | Detectan decisiones en AMI; entre sí, kappa negativo | Medir el acuerdo, no suponerlo | Seguir decisiones entre reuniones |
> | Murray et al. (2009), auditoría de decisiones | Personas reconstruyen la historia de una decisión | La serie completa como unidad | Una referencia reutilizable y medir a la máquina |

Nos apoyamos en tres trabajos. El primero es **GraphRAG**, de Edge y colegas, 2024: construir primero un índice estructurado y consultarlo después, en vez de buscar fragmentos. Es la idea más cercana a la nuestra, nuestra condición C2. Pero sus evaluaciones comparan sistemas completos, y no se sabe si la mejora viene de la estructura o del modelo que la construyó. Además, es un *preprint*, sin revisión por pares. Nosotros agregamos un control que separa ambas cosas. El segundo: Hsueh y Moore, 2007, y Fernández y colegas, 2008, detectaron decisiones en estas mismas reuniones. Comparadas, sus marcas tienen un **kappa de Cohen** negativo; el kappa mide el acuerdo descontando el que se daría por azar, y negativo es peor que el azar. De ahí tomamos una regla: ninguna etiqueta se da por buena sin medir el acuerdo. Y ellos reconocen decisiones, pero no las siguen entre reuniones. El tercero: Murray y colegas, 2009, pidieron a personas reconstruir la historia de una decisión leyendo una serie completa. Mostraron que la tarea es real y difícil, pero no dejaron datos reutilizables. Nosotros construimos esa referencia y medimos si una máquina puede hacer el seguimiento. Le paso la palabra a Germán.

---

## Bloque 2 — Germán (3:25 – 7:25)

### Sección 4 — Metodología en fases (3:25 – 5:20)

> **▶ Lámina 5 — se muestra al decir «Comparamos cuatro condiciones».**
>
> Título (conclusión): «La distancia entre C3 y C2 aísla el costo de la extracción». Visual: tabla de cuatro filas con el color de cada condición. Texto en pantalla: C0 sin ayuda (piso) · C1 RAG convencional (*baseline*) · C2 base automática (OpenKOS) · C3 la misma base con decisiones de la referencia humana (control). Pie: «El mismo modelo responde en las cuatro».
>
> **▶ Lámina 6 — se muestra al decir «El trabajo tiene cuatro fases».**
>
> Título (conclusión): «Cuatro fases, y cada una necesita la anterior». Visual: tira de cuatro casillas con flechas. Texto en pantalla: Fase 1 · OE1 referencia humana (*ground truth*) → Fase 2 · OE2 extracción (Experimento A) → Fase 3 · OE3 respuestas (Experimento B) → Fase 4 · OE4 atribución del error. Debajo de la fase 3: «99 preguntas · E1 hecho puntual · E2 estado vigente · E3 evolución · E4 sin respuesta».
>
> **▶ Lámina 7 — se muestra al decir «Antes de mirar resultados».**
>
> Título (conclusión): «El criterio de éxito se fijó antes de evaluar». Visual: `modelos-particion-desarrollo-evaluacion.png` (3 series de desarrollo y 11 de evaluación). Texto en pantalla: «D16: C2 − C1 en E3, intervalo *bootstrap* de 95 % entero sobre 0». Pie: «Evaluación intacta hasta congelar todo».

Gracias, Jason. Soy **Germán**. Comparamos **cuatro condiciones**, que responden las mismas preguntas con el mismo modelo. **C0**, sin ayuda: el modelo responde solo con lo que sabe; es el piso. **C1**, la línea base o *baseline*: un **RAG**, recuperación aumentada por generación, que busca los fragmentos de transcripción más parecidos a la pregunta y responde con ellos. **C2**, la propuesta: el sistema **OpenKOS** extrae las decisiones de las transcripciones y las guarda en una base con sus relaciones. **C3**, el control: la misma base y el mismo código de consulta, pero con las decisiones de la referencia humana. La distancia entre C3 y C2 mide cuánto cuestan los errores de extracción. Es nuestra respuesta al vacío de GraphRAG.

El trabajo tiene **cuatro fases**, una por objetivo, y cada una necesita la anterior. **OE1**: personas construyen la referencia, el *ground truth*, con las decisiones y sus relaciones entre reuniones. **OE2**, el Experimento A: cuánto de esa referencia encuentra la máquina. **OE3**, el Experimento B: qué condición responde mejor 99 preguntas de cuatro tipos: un hecho puntual, el estado vigente, la evolución de una decisión y preguntas sin respuesta. **OE4**: cuando C2 falla, en qué etapa nació el error.

Antes de mirar resultados fijamos el criterio principal, **D16**: en las preguntas de evolución, C2 debe superar a C1, con un intervalo de confianza de 95 % de la diferencia entero sobre cero. El intervalo se calcula con **bootstrap**, que repite el cálculo sobre remuestras de las preguntas. Las 14 series se separaron en 3 de desarrollo, para ajustar, y 11 de evaluación, intactas hasta congelar todo.

### Sección 5 — Modelado de datos (5:20 – 7:25)

> **▶ Lámina 8 — se muestra al decir «No entrenamos ningún modelo».**
>
> Título (conclusión): «No entrenamos: el modelo es el *pipeline* de cada condición». Visual: tabla de modelos por rol. Texto en pantalla:
>
> | Rol | Modelo | ¿Cómo se eligió? |
> |---|---|---|
> | Generador de respuestas (C0 a C3) | `qwen3:8b` | Modelo compartido, local |
> | Extractor de C2 | `qwen3:8b` (OpenKOS) | *Screen* de 4 modelos |
> | *Embeddings* | `bge-m3` | Heredado de OpenKOS, fiable en textos largos |
> | Verificación de suficiencia (solo C2 y C3) | `gemma4:26b-a4b` | Lo trae OpenKOS |
> | Juez (LLM-as-a-judge) | `gpt-oss:20b` | Calibración de 3 candidatos · kappa 0,951 |
>
> Pie: «Todo corre en local con Ollama».
>
> **▶ Lámina 9 — se muestra al decir «Lo elegimos con un screen».**
>
> Título (conclusión): «El modelo más grande extrae mejor, pero cuesta hasta 3,6 veces el tiempo». Visual: `modelos-screen-extraccion-f1-costo.png` (F1 frente a tiempo de los cuatro extractores). Texto en pantalla: «Regla fijada antes · 2 series de desarrollo · decidido: `qwen3:8b`, el de OpenKOS».
>
> **▶ Lámina 10 — se muestra al decir «C1 se ajustó con un grid search».**
>
> Título (conclusión): «C1 se ajustó con honestidad, y el modelado tiene límites declarados». Visual: `modelos-ablacion-recuperacion.png` a la izquierda (léxico 31,4 %, denso 45,6 %, híbrido 52,0 % de la evidencia). Texto en pantalla: «*Grid search*: 32 configuraciones» · librerías: Ollama · OpenKOS 0.7.0 · sentence-transformers · scikit-learn · scipy · pandas. Recuadro «Límites»: un solo modelo pequeño · modelo y diseño confundidos · C1 sin verificación de suficiencia.

No entrenamos ningún modelo. Usamos **LLM**, modelos de lenguaje ya entrenados, que corren en local con **Ollama**, porque una organización real no enviaría sus reuniones a terceros. El «modelo» es el *pipeline* de cada condición, del texto a la respuesta. Sus piezas tienen roles. **qwen3:8b** redacta las respuestas en todas las condiciones. Los **embeddings**, números que miden qué tan parecidos son dos textos, los da **bge-m3**. Solo en C2 y C3, una **verificación de suficiencia** revisa si el contexto alcanza; si no, el sistema se abstiene. Y **gpt-oss:20b** califica cada respuesta: es la técnica **LLM-as-a-judge**, validada por Zheng y colegas. Como un modelo tiende a favorecer sus propias respuestas, elegimos un juez de otra familia y lo calibramos con 42 respuestas etiquetadas a mano, con un kappa de 0,951. El extractor de C2 también es qwen3:8b. Lo elegimos con un *screen*, una comparación de cuatro modelos con reglas fijadas antes. Uno más grande mejoraba el F1, que combina cuántas decisiones acierta y cuántas encuentra, entre 0,17 y 0,18, pero tardaba hasta 3,6 veces más y no es el modelo de OpenKOS.

C1 se ajustó con un *grid search*, que prueba todas las combinaciones de una grilla, 32 configuraciones de fragmentos. Y su búsqueda híbrida, por palabras y por *embeddings*, ganó una ablación, que quita piezas para ver cuánto aportan: entrega el 52 % de la evidencia, frente a 31 % y 46 %. Las librerías: **Ollama**, **OpenKOS**, **sentence-transformers**, **scikit-learn**, **scipy** y **pandas**.

Los límites del modelado: un solo modelo pequeño, cuyo efecto no se separa del diseño de OpenKOS, y una diferencia entre C1 y C2 en la etapa de respuesta, porque solo C2 verifica la suficiencia. Gustavo sigue con los resultados.

---

## Bloque 3 — Gustavo (7:25 – 11:10)

### Sección 6 — Referencia y comparación (7:25 – 8:40)

> **▶ Lámina 11 — se muestra al decir «Primero, la referencia».**
>
> Título (conclusión): «La referencia humana es confiable donde se midió». Visual: `resultados-oe1-kappa.png` (kappa de existencia y de tipo sobre las bandas de Landis y Koch). Texto en pantalla: «14 series · 358 decisiones · 46 relaciones». Pie: «7 de 11 series de evaluación anotadas por una sola persona».
>
> **▶ Lámina 12 — se muestra al decir «Ahora OE3».**
>
> Título (conclusión): «La base automática responde peor que buscar en el texto». Visual: `resultados-oe3-total.png` (corrección total: C0 0,16 · C1 0,72 · C2 0,49 · C3 0,80). Pie: «99 preguntas, mismo modelo · juez contrastado con revisión humana: kappa 0,807».
>
> **▶ Lámina 13 — se muestra al decir «En las preguntas de evolución».**
>
> Título (conclusión): «En evolución la brecha crece y el criterio principal no se respalda». Visual: `resultados-oe3-por-tipo.png` (hecho puntual, estado vigente y evolución para C1, C2 y C3). Texto en pantalla: «D16: C2 − C1 en evolución = −0,38 (intervalo de 95 %: −0,61 a −0,14)». Pie: «Resultado negativo, con dirección contraria».

Gracias, Germán. Soy **Gustavo**. Primero, la referencia, OE1: **14 series, 358 decisiones y 46 relaciones**. Dos personas anotaron por separado cuatro series de control. En si existe una relación entre dos decisiones, el kappa fue **0,783**, un acuerdo sustancial; en el tipo de relación, **0,554**, moderado. La limitación: en 7 de las 11 series de evaluación anotó una sola persona.

Ahora **OE3**, la comparación. Esta es la proporción de respuestas correctas: C0, **0,16**; C1, **0,72**; C2, **0,49**; y C3, **0,80**. Frente a revisión humana, el juez obtuvo un kappa de 0,807 en corrección. La base automática responde peor que buscar en el texto. En las preguntas de evolución, donde la base debía lucirse, C2 cae a **0,17**, frente a 0,54 de C1. D16 da una diferencia de **menos 0,38**, con un intervalo de menos 0,61 a menos 0,14, entero bajo cero. El criterio no se respalda, y la dirección es la contraria. Es un resultado negativo y lo reportamos como tal.

### Sección 7 — Dónde se pierde el valor (8:40 – 9:40)

> **▶ Lámina 14 — se muestra al decir «¿Dónde se pierde?».**
>
> Título (conclusión): «Con decisiones de referencia, la misma base supera al texto». Visual: diagrama de dos filas, C2 y C3, con la misma caja «código de consulta» y distintas cajas «decisiones» (extracción automática / referencia humana). Cifra de apoyo: «Evolución · 0,17 → 0,71».
>
> **▶ Lámina 15 — se muestra al decir «El problema es obtenerlas».**
>
> Título (conclusión): «La máquina encuentra 3 de cada 10 decisiones». Visual: `resultados-oe2-embudo.png` (100 decisiones de referencia frente a 31 encontradas), con las métricas en la columna lateral. Texto en pantalla: «*Precision* 0,149 · *recall* 0,308 · F1 0,201 (τ = 0,70)». Pie: «Regla de alineamiento validada por una persona · 0,825 (criterio 0,80)».
>
> **▶ Lámina 16 — se muestra al decir «Y en OE4».**
>
> Título (conclusión): «Casi la mitad de los errores nace al extraer». Visual: `resultados-oe4-causas.png` (extracción 21, recuperación 11, síntesis 11, de 43 respuestas incorrectas). Pie: «Consulta a la base 15,3 s · al RAG 5,7 s».

¿Dónde se pierde? C3 usa el mismo código que C2, pero con las decisiones de referencia, y en evolución sube de 0,17 a **0,71**. La idea de la base funciona cuando las decisiones son buenas. El problema es obtenerlas. En OE2, de cada 100 decisiones de referencia, la máquina encuentra unas 31: el ***recall***, la proporción encontrada, es **0,308**. La ***precision***, la proporción de lo extraído que coincide con la referencia, es 0,149, y el F1, 0,201. Dos decisiones cuentan como la misma si su similitud supera un umbral, tau, de 0,70, y una persona validó esa regla con una concordancia de 0,825. Y en OE4, de 43 respuestas incorrectas de C2 en hechos puntuales, **21** nacen en la extracción, 11 en la recuperación y 11 al redactar. Además, consultar la base tarda 15,3 segundos y el RAG, 5,7.

### Sección 8 — Tres análisis posteriores (9:40 – 11:10)

> **▶ Lámina 17 — se muestra al decir «Primero, si un extractor más capaz».**
>
> Título (conclusión): «Extractores más capaces encuentran más decisiones». Visual: `final-extraccion-por-modelo-sin-titulo.png` (*recall* y F1 de los seis modelos y de las dos líneas base, con los cuatro que mejoran marcados); respaldo: la tabla del avance 18, sección 3. Texto en pantalla: «4 de 6 mejoran (regla fijada antes) · mejor *recall* 0,71 frente a 0,31 · pilotos y corridas: USD 70,93». Pie: «Descriptivo: las series de evaluación ya se habían usado».
>
> **▶ Lámina 18 — se muestra al decir «Segundo, cuánto debería mejorar».**
>
> Título (conclusión): «Para alcanzar a C1, la extracción tendría que más que duplicarse». Visual: `final-recall-necesario-sin-titulo.png` (*recall* necesario en E3, 0,79 con intervalo de 0,52 a 0,96, frente a la corrida formal, 0,31, y a cada modelo de pago, el mejor 0,71). Texto en pantalla: «Con respuestas reales, ningún extractor alcanza a C1: C2 entre 0,17 y 0,38 en evolución, C1 0,43». Pie: «Cota optimista, no prerregistrada».
>
> **▶ Lámina 19 — se muestra al decir «Tercero, tratamos la verificación de suficiencia».**
>
> Título (conclusión): «Relajar la verificación de suficiencia: lectura no concluyente». Visual: tabla de dos filas. Texto en pantalla:
>
> | Condición | Corrección | Respuestas sin respaldo | Veredicto de la regla |
> |---|---|---|---|
> | C2 | +18,0 puntos | +34,7 puntos | Cambia abstenciones por respuestas sin respaldo |
> | C3 | +6,3 puntos | +7,7 puntos (límite inferior 0) | Mejora, en el borde |
>
> Pie: «Verificación humana del juez, 60 respuestas: kappa 0,500 en corrección (umbral 0,70) → ambos veredictos no concluyentes».

El pre-informe recibió cuatro observaciones del equipo docente. Tres las respondimos con análisis nuevos, todos descriptivos, y la cuarta, priorizar los próximos pasos, la estamos acordando. Primero, si un extractor más capaz arregla ese eslabón. Repetimos la extracción con seis modelos de pago, de OpenAI, Anthropic y Google. Cuatro mejoran según una regla fijada antes, y el mejor encuentra **0,71** de las decisiones. Con un piloto previo por modelo y las seis corridas completas, el costo total fue de **70,93 dólares**. Segundo, cuánto debería mejorar la extracción para que C2 alcance a C1 en evolución. Una estimación lineal pide un *recall* de **0,79**, con un intervalo de 0,52 a 0,96: más del doble del actual, y es una cota optimista. Ningún modelo de pago llega, y cuando C2 responde con cada uno, ninguno alcanza a C1. Extraer más ayuda, pero no basta. Tercero, tratamos la verificación de suficiencia como un parámetro. Al apagarla, C2 acierta 18 puntos más, pero sus respuestas sin respaldo suben 34,7 puntos: cambia abstenciones por respuestas sin respaldo. En C3 la mejora queda justo en el borde de la regla. Ambas lecturas son **no concluyentes**: en una verificación humana de 60 respuestas, el juez obtuvo un kappa de 0,500 en corrección, bajo el umbral de 0,70. La medición de referencia sigue siendo la corrida formal. Jason cierra con la ética y lo que sigue.

---

## Bloque 4 — Jason (11:10 – 14:00)

### Sección 9 — Análisis ético y profesional (11:10 – 13:00)

> **▶ Lámina 20 — se muestra al decir «Vuelvo yo, con la ética».**
>
> Título (conclusión): «El sistema hereda la jerarquía y pierde más al diseñador de interfaz». Visual: `final-sesgo-por-rol-sin-titulo.png` (índice de amplificación por rol con su intervalo de 95 % y la referencia en 1). Texto en pantalla, como respaldo o apoyo de la figura:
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
> **▶ Lámina 21 — se muestra al decir «Responsabilidad».**
>
> Título (conclusión): «Cada riesgo ético se convirtió en algo que se mide». Visual: tres columnas con un ícono cada una. Texto en pantalla: Responsabilidad · un error extraído se lee en cada consulta → OE4 · Transparencia · respuesta sin fuente = falla → el chequeo relajado sube las respuestas sin respaldo · Privacidad · corpus público y anonimizado; ejecución local como requisito; extensión de pago declarada. Pie: «Marco: NIST AI RMF 1.0, funciones *Measure* y *Manage*».

Vuelvo yo, con la ética. Seguimos tres principios, transparencia, justicia y responsabilidad, con el marco de riesgos de NIST. Justicia, y aquí respondemos otra de esas observaciones: juntar el sesgo que ya trae el material con el que agrega el sistema. En estas reuniones, el jefe de proyecto respalda casi la mitad de las decisiones. La pregunta no es si el sistema recupera mucho de lo que dice, sino si lo favorece más que la fuente. Para eso definimos, antes de los datos, la **amplificación por rol**: la proporción de un rol en lo que el sistema recupera dividida por su proporción en la referencia, con un intervalo *bootstrap*. El jefe de proyecto pasa de 46,3 % a 53,9 %: una razón de **1,16**, una amplificación moderada y frágil, que desaparece con análisis más exigentes. El diseñador de interfaz cae de 15,1 % a 6,5 %: una razón de **0,43**, y es lo más firme. El sistema no crea la jerarquía, pero pierde de forma desigual a quienes deciden.

Responsabilidad: en una base, un error de extracción se escribe una vez y se lee en cada consulta; por eso lo medimos en OE4. Transparencia: una respuesta sin fuente cuenta como falla aunque sea correcta, y apagar la verificación de suficiencia aumenta ese riesgo. Privacidad: el corpus es público y anonimizado, pero una organización real exigiría ejecución local; en la extensión de pago enviamos transcripciones públicas a terceros, y lo declaramos.

En lo profesional, estos resultados no respaldan reemplazar la búsqueda en el texto por una base construida automáticamente con un modelo pequeño. Reportamos el resultado negativo tal cual, con reglas fijadas antes, y publicamos solo agregados.

### Sección 10 — Limitaciones, próximos pasos y cierre (13:00 – 14:00)

> **▶ Lámina 22 — se muestra al decir «Las limitaciones».**
>
> Título (conclusión): «Las cifras describen este caso y no se generalizan». Visual: lista de cuatro viñetas cortas. Texto en pantalla: un modelo local pequeño y una corrida formal, con tres repeticiones · 99 preguntas, intervalos amplios · un corpus en inglés, con un escenario de diseño · juez confiable en corrección formal, no en evidencia ni en H4.
>
> **▶ Lámina 23 — se muestra al decir «Vemos tres líneas abiertas».**
>
> Título (conclusión): «Tres líneas abiertas; la prioridad para AFG3 la acuerda el equipo». Visual: tres casillas numeradas. Texto en pantalla: 1 cambios al código abierto de OpenKOS (C2 se abstiene en 53 % a 72 % de las preguntas de evolución) · 2 un juez que pueda evaluar H4 · 3 por qué más decisiones no dan mejores respuestas. Pie: «Priorización para AFG3: pendiente del acuerdo del equipo».
>
> **▶ Lámina 24 — se muestra al decir «Volviendo a la pregunta inicial».**
>
> Título (conclusión): «Con buenas decisiones, la base responde mejor; obtenerlas automáticamente es el desafío». Visual: la pregunta de la lámina 1 y dos cifras grandes. Texto en pantalla: «Referencia humana · C3 0,80 · Extracción automática con un modelo pequeño · C2 0,49».

Las **limitaciones**: un solo modelo local pequeño y una sola corrida formal, con tres repeticiones; 99 preguntas, con intervalos amplios; un corpus en inglés, con un escenario de diseño; y un juez confiable en la corrección de la corrida formal, pero no para la evidencia ni para las respuestas desactualizadas, nuestra hipótesis H4. Vemos tres líneas abiertas. Primera, proponer cambios al código abierto de OpenKOS, porque aun con buenos extractores C2 se abstiene en más de la mitad de las preguntas de evolución. Segunda, un juez capaz de evaluar H4. Tercera, entender por qué más decisiones extraídas no se traducen en mejores respuestas. Como nos recomendó el equipo docente, vamos a priorizar entre ellas; esa prioridad para AFG3 la está acordando el equipo. Volviendo a la pregunta inicial: con buenas decisiones, la base responde mejor; obtenerlas automáticamente sigue siendo el desafío. Muchas gracias por su atención.

---

## Lista de recortes

Si un ensayo pasa de 14:00, recortar en este orden y volver a cronometrar después de cada paso.
Nunca se recortan los objetivos, las explicaciones de las métricas, el bloque de ética, el costo total ni las menciones a la retroalimentación del equipo docente.

| Orden | Qué se recorta | Sección | Ahorro aproximado |
|---|---|---|---|
| 1 | La frase del tiempo de consulta («Además, consultar la base tarda…»); la cifra queda en el pie de la lámina 16 | 7 | 11 palabras |
| 2 | La frase del *preprint* de GraphRAG; queda en la lámina 4 | 3 | 8 palabras |
| 3 | Las ablaciones de C1 («Y su búsqueda híbrida… frente a 31 % y 46 %»); quedan en la lámina 10 | 5 | 33 palabras |
| 4 | Los intervalos dichos en voz de D16 y de la brecha del extractor; quedan en pantalla | 6 y 8 | 18 palabras |
| 5 | La frase del resumen oficial que contradice a su transcripción | 2 | 13 palabras |

---

## Trazabilidad de las cifras dichas en cámara

Cada fila lista una cifra, dónde se dice y su fuente. Las series son de evaluación salvo que se
indique otra cosa: ninguna fila contiene texto de decisiones, transcripciones, preguntas ni
respuestas.

| Sección | Palabras | Cifra o dato | Fuente |
|---|---|---|---|
| 1 | 108 | Sin cifras; la pregunta y el adelanto de la respuesta | 13, «En una página»; pre-informe 02, título |
| 2 | 159 | AMI: unas cien horas, equipos de cuatro personas, series de cuatro reuniones, CC BY 4.0 | 02, §1 y §2 |
| 2 |  | Resumen oficial que contradice a su transcripción (serie de desarrollo; no se dice el contenido) | 01, «Una historia que ocurre en cualquier organización»; 05, §1 |
| 2 |  | Falta una medición controlada que separe tres cosas | 01, §5 |
| 2 |  | Capa de enlace de AMI: 47 archivos, 288 decisiones, 0 enlaces (solo en pantalla) | 01, §4 |
| 3 | 198 | GraphRAG (Edge et al., 2024, *preprint*): qué hace, qué toma el proyecto, qué vacío aborda | 04, «Trabajos relacionados», primer grupo; 01, §2 |
| 3 |  | Hsueh y Moore (2007a) y Fernández et al. (2008): kappa negativo entre ambos | 04, «Trabajos relacionados», segundo grupo; 01, §3 |
| 3 |  | Murray et al. (2009): auditoría de decisiones sin datos reutilizables | 04, «Trabajos relacionados», tercer grupo |
| 4 | 264 | Cuatro condiciones C0 a C3; C3 con el mismo código de consulta que C2 | 06, «El experimento en una página»; 13, §1 |
| 4 |  | Cuatro fases, una por objetivo (OE1 a OE4); 99 preguntas en cuatro estratos | 06, «El experimento en una página»; 03, OE3 (v5.1: 25 por estrato, 24 en E3); 13, §7 |
| 4 |  | D16: diferencia pareada C2 − C1 en E3, intervalo *bootstrap* de 95 % entero sobre 0 | 08, §6 |
| 4 |  | 14 series: 3 de desarrollo y 11 de evaluación; `modelos-particion-desarrollo-evaluacion.png` | 02, §4.3; 09, §4 |
| 5 | 282 | Nada se entrena; el *pipeline* como modelo; ejecución local con Ollama | 09, §1 |
| 5 |  | Modelos por rol: `qwen3:8b`, `bge-m3`, `gemma4:26b-a4b`, `gpt-oss:20b` | 09, §6 (tabla de roles) y §6.1 |
| 5 |  | *Screen* de cuatro extractores: `qwen3.6:27b` gana 0,17 a 0,18 de F1 y tarda 1,8 a 3,6 veces más; decidido `qwen3:8b` (ADR 0015); `modelos-screen-extraccion-f1-costo.png` | 09, §6.2 |
| 5 |  | Juez: familia distinta de Qwen, 42 respuestas etiquetadas a mano, kappa 0,951; Zheng et al. (2023), Wang et al. (2024), Panickssery et al. (2024) | 09, §6.3; 04, «Trabajos relacionados», cuarto grupo |
| 5 |  | *Grid search* de 32 configuraciones; ablación: híbrido 52,0 %, denso 45,6 %, léxico 31,4 % de la evidencia; `modelos-ablacion-recuperacion.png` | 09, §7.1 y §7.2 (historial v10.0) |
| 5 |  | Librerías: Ollama, OpenKOS 0.7.0, sentence-transformers, scikit-learn, scipy, pandas | `pyproject.toml` (dependencias y extras `instrument`, `llm` y `embeddings`); 06-jss-guion-video-afg2-semana4, lámina 13 |
| 5 |  | Límites: un modelo pequeño confundido con el diseño de OpenKOS; C1 sin verificación de suficiencia | 13, §4 punto 2 y §7; 09, §6.5 (limitación declarada) |
| 6 | 161 | 14 series, 358 decisiones, 46 relaciones; kappa 0,783 (existencia) y 0,554 (tipo); 7 de 11 series con un solo anotador; `resultados-oe1-kappa.png` | 13, §2 y §2.1; 10 |
| 6 |  | Corrección total: C0 0,16 · C1 0,72 · C2 0,49 · C3 0,80; `resultados-oe3-total.png` | 13, §2.3 |
| 6 |  | Kappa del juez en corrección frente a revisión humana: 0,807 | 12, §4.1; 13, §7 |
| 6 |  | Evolución: C1 0,54, C2 0,17; `resultados-oe3-por-tipo.png` | 13, §2.3 |
| 6 |  | D16: −0,38, intervalo de 95 % de −0,61 a −0,14 | 13, §3; 12, §3.2 |
| 7 | 139 | Evolución 0,17 → 0,71 con el mismo código de consulta | 13, §4 punto 1 |
| 7 |  | 31 de cada 100; *recall* 0,308, *precision* 0,149, F1 0,201, τ = 0,70; concordancia de la regla de alineamiento 0,825 frente a 0,80; `resultados-oe2-embudo.png` | 13, §2 (OE2) y §2.2 |
| 7 |  | OE4: 21, 11 y 11 de 43 respuestas incorrectas en hechos puntuales; `resultados-oe4-causas.png` | 13, §2 (OE4) y §2.4 |
| 7 |  | 15,3 s por consulta a la base frente a 5,7 s al RAG | 13, §5 |
| 8 | 228 | Seis modelos de pago; 4 de 6 mejoran con la regla del ADR 0026; mejor *recall* 0,71 frente a 0,31; USD 70,93 en total: pilotos USD 2,58 más corridas completas USD 68,35 | 18 (v2.2), «En una página» y §3; 15 a 17, §3; nb. 33, §5 y §6 |
| 8 |  | *Recall* necesario en E3: 0,787 (dicho 0,79), intervalo de 0,52 a 0,96; cota optimista | 21, §3 y «En una página»; nb. 39, §3 |
| 8 |  | Con respuestas reales ningún extractor alcanza a C1: C2 entre 0,17 y 0,38 en E3, C1 actual 0,43 (en pantalla) | 21, §6; 18, §7; nb. 33, §8 |
| 8 |  | Chequeo apagado: C2 +18,0 puntos de corrección y +34,7 de respuestas sin respaldo; C3 +6,3 y +7,7, límite inferior en 0 | 20, §3.1 y §3.2; nb. 40, §3 |
| 8 |  | Verificación humana del juez: 60 respuestas, kappa 0,500 en corrección, umbral 0,70; veredictos no concluyentes; la corrida formal sigue siendo la referencia | 20, §4 y §5 (v2.0); 22, §3; nb. 40, §7 |
| 9 | 276 | Tres principios y NIST AI RMF 1.0 (*Measure* y *Manage*) | 05, «Por qué tres principios» y §3 |
| 9 |  | Amplificación por rol fijada antes de los datos; PM 46,3 % → 53,9 %, razón 1,16 (1,02 a 1,30), frágil; UI 15,1 % → 6,5 %, razón 0,43 (0,23 a 0,66), lo más firme; ME y ID en pantalla | 19, «En una página», §3.1 y §3.2; 05, §2; nb. 38, §3 y §4 |
| 9 |  | Error persistido medido en OE4; respuesta sin fuente cuenta como falla | 05, §1 y §3 |
| 9 |  | Corpus público y anonimizado; ejecución local como requisito; transcripciones enviadas a terceros en la extensión de pago | 05, «Aclaración necesaria sobre privacidad»; 18, §9 |
| 9 |  | No respaldan reemplazar la búsqueda de texto por una base automática con un modelo pequeño | 13, §6 |
| 10 | 146 | Un modelo pequeño, una corrida formal, tres repeticiones, 99 preguntas, corpus en inglés, juez no confiable en evidencia (0,438) ni en H4 | 13, §7 y §3 |
| 10 |  | C2 se abstiene en 53 % a 72 % de las preguntas de E3 según el extractor | 21, §8; 18, §7 |
| 10 |  | Líneas abiertas: cambios a OpenKOS, juez para H4, por qué más decisiones no dan mejores respuestas; priorización para AFG3 pendiente (issue #341) | 13, §8 punto 3; 21, §8; 22, §3; video #3, sección 8 (cambios a OpenKOS y juez para H4) |
| 10 |  | C3 0,80 frente a C2 0,49 (lámina 24) | 13, «En una página» |

Las fuentes se citan por número de avance (01 = `docs/avances/01-jss-problema.md`, 02 =
`02-jss-fuente-de-datos.md`, 04 = `04-jss-bibliografia.md`, 05 = `05-jss-aspectos-eticos.md`, 06 =
`06-jss-metodologia.md`, 08 = `08-jss-metricas-y-criterio-de-exito.md`, 09 =
`09-jss-modelos-y-justificacion.md`, 10 = `10-jss-confiabilidad-de-la-referencia.md`, 12 =
`12-jss-resultados-experimento-b.md`, 13 = `13-jss-conclusiones.md`, 18 =
`18-jss-extension-modelos-de-pago.md`, 19 = `19-jss-sesgo-por-rol.md`, 20 =
`20-jss-sensibilidad-suficiencia.md`, 21 = `21-jss-brecha-del-extractor.md`, 22 =
`22-jss-retroalimentacion-preinforme-02.md`), sección y notebook (nb.).

## Plan de láminas

Esta tabla guía la construcción de la presentación y sus notas. Una idea por lámina, con la
conclusión como título, el mínimo de texto y el marco de cámara a la derecha.

| N.º | Título (conclusión) | Visual | Presenta | Tiempo |
|---|---|---|---|---|
| 1 | Compilar o recuperar (título del proyecto) | Texto: título, nombres completos, curso y la pregunta | Jason | 0:00 – 0:50 |
| 2 | Una decisión no está en un solo lugar, y su cambio no queda escrito | Diagrama de una serie de cuatro reuniones | Jason | 0:50 – 1:35 |
| 3 | Falta una medición controlada que separe tres cosas | Tres casillas | Jason | 1:35 – 2:00 |
| 4 | Tres trabajos cercanos, tres vacíos que el proyecto aborda | Tabla de tres trabajos | Jason | 2:00 – 3:25 |
| 5 | La distancia entre C3 y C2 aísla el costo de la extracción | Tabla C0 a C3 con colores | Germán | 3:25 – 4:15 |
| 6 | Cuatro fases, y cada una necesita la anterior | Tira de cuatro fases OE1 a OE4 | Germán | 4:15 – 4:50 |
| 7 | El criterio de éxito se fijó antes de evaluar | `modelos-particion-desarrollo-evaluacion.png` y D16 | Germán | 4:50 – 5:20 |
| 8 | No entrenamos: el modelo es el *pipeline* de cada condición | Tabla de modelos por rol | Germán | 5:20 – 6:25 |
| 9 | El modelo más grande extrae mejor, pero cuesta hasta 3,6 veces el tiempo | `modelos-screen-extraccion-f1-costo.png` | Germán | 6:25 – 6:45 |
| 10 | C1 se ajustó con honestidad, y el modelado tiene límites declarados | `modelos-ablacion-recuperacion.png`, librerías y límites | Germán | 6:45 – 7:25 |
| 11 | La referencia humana es confiable donde se midió | `resultados-oe1-kappa.png` | Gustavo | 7:25 – 7:50 |
| 12 | La base automática responde peor que buscar en el texto | `resultados-oe3-total.png` | Gustavo | 7:50 – 8:15 |
| 13 | En evolución la brecha crece y el criterio principal no se respalda | `resultados-oe3-por-tipo.png` y D16 | Gustavo | 8:15 – 8:40 |
| 14 | Con decisiones de referencia, la misma base supera al texto | Diagrama C2 y C3 | Gustavo | 8:40 – 8:55 |
| 15 | La máquina encuentra 3 de cada 10 decisiones | `resultados-oe2-embudo.png` | Gustavo | 8:55 – 9:25 |
| 16 | Casi la mitad de los errores nace al extraer | `resultados-oe4-causas.png` | Gustavo | 9:25 – 9:40 |
| 17 | Extractores más capaces encuentran más decisiones | `final-extraccion-por-modelo.png` (notebook 41) | Gustavo | 9:40 – 10:05 |
| 18 | Para alcanzar a C1, la extracción tendría que más que duplicarse | `final-recall-necesario.png` (notebook 41) | Gustavo | 10:05 – 10:35 |
| 19 | Relajar la verificación de suficiencia: lectura no concluyente | Tabla de dos filas y kappa del juez | Gustavo | 10:35 – 11:10 |
| 20 | El sistema hereda la jerarquía y pierde más al diseñador de interfaz | `final-sesgo-por-rol.png` (notebook 41) y tabla de cuatro roles | Jason | 11:10 – 12:15 |
| 21 | Cada riesgo ético se convirtió en algo que se mide | Tres columnas: responsabilidad, transparencia, privacidad | Jason | 12:15 – 13:00 |
| 22 | Las cifras describen este caso y no se generalizan | Lista de limitaciones | Jason | 13:00 – 13:20 |
| 23 | Tres líneas abiertas; la prioridad para AFG3 la acuerda el equipo | Tres casillas numeradas | Jason | 13:20 – 13:45 |
| 24 | Con buenas decisiones, la base responde mejor; obtenerlas automáticamente es el desafío | Pregunta inicial y C3 frente a C2 | Jason | 13:45 – 14:00 |
