# Propuestas para complementar el guion y la presentación final de AFG III

| Campo | Referencia |
|---|---|
| Autor | Gustavo Martínez (gm) |
| Fecha | 31 de diciembre de 2026 |
| Estado | Propuestas integradas en el informe final v1.2, el guion v1.3 y la presentación revisada (guardada en la carpeta del equipo, fuera del repositorio) |
| Base revisada | Guion 09, v1.1; informe final 03, v1.1; PowerPoint «AFG3 Entrega 01 - Presentación final Propuesta», 19 láminas |
| Versión del repositorio | `2fc8f35cee369659ddefe46b91a8fb26a6e3b29a` |
| Entrega que se prepara | Video del 4 de enero de 2027; esta revisión también identifica precisiones que podrían trasladarse al informe final |

## 1. Punto de partida y alcance de las propuestas

La propuesta preparada por Jason ya recorre el proyecto completo, presenta resultados finales, distingue la corrida formal de las extensiones y responde a los objetivos. Se propone conservar sus 19 láminas, el orden de los cinco bloques, el reparto entre integrantes y los recursos visuales. Las modificaciones del guion son ajustes localizados sobre esa base; las sugerencias para el PowerPoint se detallan por lámina para poder aceptarlas o descartarlas de manera independiente.

El chat del equipo registra que, después de la reunión del 28 de diciembre, Germán compartió que el ayudante destacó el trabajo de AFG II. El 31 de diciembre Jason pidió revisar el guion y el informe, proponer PR e incorporar los comentarios de la reunión. Gustavo aporta además un antecedente de esa conversación, en la que Jason no participó: revisar trabajos aparecidos durante el desarrollo del proyecto para situar mejor su actualidad. Este antecedente no es una transcripción literal ni se presenta como una exigencia nueva del ayudante.

La actualización propuesta se concentra en decisiones de reuniones, memoria conversacional estructurada y recuperación temporal. La confidencialidad solo ayuda a explicar el requisito de ejecución local ya existente. No se propone convertir la seguridad en una nueva línea de investigación, introducir nuevas hipótesis, ejecutar modelos adicionales ni sustituir los resultados obtenidos. Se conservan los veredictos: H1 no respaldada para C2, H2 y H3 no concluyentes, H4 no evaluable.

## 2. Relación con la rúbrica oficial

La referencia principal es el PDF «Rúbrica presentación final AFG 3» de la carpeta del curso. Evalúa seis dimensiones, de 0 a 3 puntos. Las aclaraciones sincrónicas orientan la profundidad, pero no se presentan como dimensiones adicionales ni se modifica el texto oficial.

| Criterio oficial | Lo que ya aporta Jason | Sugerencias vinculadas al criterio | Evidencia para revisarlas |
|---|---|---|---|
| Contextualización y presentación del problema | Pregunta clara, diagrama de reuniones y ejemplo de resumen contradictorio | Acotar las generalizaciones sobre transcripción; explicar que falta un enlace estructurado y no necesariamente una mención verbal al cambio; definir decisión y evolución | Láminas 1–3 y 5; informe §§1, 2 y 4.1 |
| Estado del arte y trabajos relacionados | Antecedentes AMI, RAG, GraphRAG, LightRAG, LLM Wiki y OKF, con una brecha identificada | Agregar dos referencias recientes directamente relacionadas, explicando aporte y diferencia; distinguir el corpus original de la referencia propia; acotar la novedad a lo revisado | Lámina 4; informe §3; fuentes de §6 de este documento |
| Metodología | Datos, partición, C0–C3, modelos, métricas y regla principal | Hacer visible κ = 0,807 en evaluación; distinguir unidades y repeticiones; explicar el alcance y la ventaja informativa de C3; declarar la fuga declarada y documentada | Láminas 5–9; informe §§4.1–4.6 y 5.2–5.4 |
| Resultados | Resultados por objetivo, intervalos, veredictos y extensiones separadas | Priorizar el contraste principal; indicar denominadores; mantener advertencias junto a las métricas que afectan; contextualizar el cambio de infraestructura | Láminas 9–15; informe §5; tablas de `reports/tables/` |
| Conclusiones | Correspondencia por objetivo, discusión, límites y trabajo futuro priorizado | Acotar causalidad, generalización y costo; distinguir resultado, interpretación e hipótesis de uso; mostrar mitigaciones éticas ligadas a evidencia | Láminas 15–19; informe §§6–9 |
| Calidad de audio y video | Identidad visual consistente, cámara reservada, colores fijos y tiempos planificados | Aumentar legibilidad, evitar duplicación tabla/gráfico, presentar progresivamente información densa y ensayar el máximo de 18 minutos | PowerPoint y ensayo; la calidad del audio todavía no está evaluada |

El análisis ético transversal se relaciona con metodología, resultados y conclusiones, siguiendo las clases; no se agrega un séptimo criterio a la rúbrica de presentación. El informe final tiene su propia rúbrica y se revisaría con ella cuando se incorporen cambios a ese documento.

### 2.1 Seguimiento del feedback recibido, al servicio de la rúbrica

Las fortalezas reconocidas —problema acotado, objetivos coherentes, literatura pertinente, hipótesis explícitas, datos bien caracterizados y resultados ordenados— ya están presentes en la propuesta. Se propone conservarlas. El feedback no sustituye la rúbrica ni convierte cada observación histórica en un nuevo requisito pendiente.

| Observación recibida | Respuesta que ya existe | Precisión que podría reforzar el video | Criterio de la rúbrica |
|---|---|---|---|
| Métricas, unidad y definición de decisión | Métricas y D16; serie como unidad; referencia humana construida | Definición operacional breve y distinción entre serie, pregunta y remuestreo | Metodología |
| Estructura de datos, relaciones y evaluación | C0–C3, enlaces tipados y métricas de extracción y respuesta | Explicar qué cambia entre C2 y C3 y qué representa evolución | Metodología y resultados |
| Escasez de evolución | Banco cerrado con 24 preguntas E3; mínimo documentado en ADR 0021; H3/H4 con límites | Presentar tamaño efectivo, regla documentada y alcance; no afirmar que desapareció la incertidumbre | Metodología, resultados y conclusiones |
| Relevancia organizacional | Pregunta de captura frente a consulta, latencia y condiciones de aplicabilidad | Separar utilidad potencial de productividad, ahorro o seguridad no medidos | Contextualización y conclusiones |
| Herencia o amplificación por rol | Análisis completado, índice PM/UI y sensibilidades | Denominadores, lectura descriptiva y «sin diferencia detectada» en vez de igualdad | Resultados y conclusiones |
| Chequeo de suficiencia | Sensibilidad ejecutada; cambios en corrección/respaldo; juez bajo umbral | No presentarlo como tarea no realizada ni como recomendación de desactivar el chequeo | Metodología, resultados y conclusiones |
| Brecha del extractor | Proyección de recall 0,79 y contraste con extractores posteriores | Escenario de dos puntos, no garantía ni resultado predictivo validado | Resultados y conclusiones |
| Priorización de AFG III | Cuatro prioridades de trabajo futuro y cierre de alcance | Conservar prioridades; nuevas lecturas actualizan contexto sin abrir experimentos adicionales | Conclusiones |

### 2.2 Qué podría llevar la propuesta más allá de una cobertura nominal

Aspirar al nivel Excelente en cada criterio implica que el evaluador pueda seguir la cadena problema–objetivo–método–resultado–conclusión sin completar supuestos por su cuenta. Se propone reforzar esa continuidad con la definición operacional, el contraste principal destacado, la validación formal del juez y una conclusión que distinga evidencia e hipótesis de uso. La profundidad se buscaría en la calidad de esa conexión, no en más láminas, experimentos o temas.

La matriz por lámina permite revisar presencia, precisión y legibilidad. Cubrir las seis dimensiones en el guion no certifica una calificación: el desempeño final de audio, video, ritmo y lectura requiere ensayo y revisión del archivo exportado. No se usa «100 %» como promesa de nota ni como sustituto de esa comprobación.

## 3. Ajustes de rigor y redacción ya propuestos en el guion

### 3.1 Qué permite concluir el control C3

C1 frente a C2 compara sistemas completos: cambian representación y procedimiento de respuesta. C2 frente a C3 conserva la consulta y sustituye conjuntamente decisiones y enlaces. Por ello podría afirmarse que el contenido influye en el desempeño, pero no que la consulta deja de limitarlo ni que se aisló el efecto puro de la estructura.

También convendría mencionar que el banco de preguntas procede de la misma referencia que recibe C3. Esto favorece la correspondencia entre preguntas y contenido del control. Sus demás objetos siguen siendo automáticos; no es un techo teórico ni un resultado directo de despliegue. Esta precisión conserva el valor del control y hace más defendible su interpretación.

Se propone sustituir «el problema está en el contenido de la base y no en la consulta» por «el contenido influye, sin descartar limitaciones de consulta ni separar decisiones de enlaces». En las conclusiones se conserva la contribución de la comparación controlada, evitando atribuirle una separación experimental completa entre estructura y constructor.

### 3.2 El juez que sustenta los resultados formales

| Medición | Muestra | Resultado existente | Lectura propuesta |
|---|---|---|---|
| Calibración inicial | 42 respuestas | κ = 0,951 | Fundamenta la selección; no sustituye la validación posterior |
| Corrección de respuestas formales | 240 respuestas | κ = 0,807; criterio 0,70 | Cumple el umbral para mantener la evaluación automática de corrección |
| Respaldo de evidencia formal | 240 respuestas | κ = 0,438 | Limita esa métrica a una lectura descriptiva |
| Corrección con suficiencia desactivada | 60 respuestas | κ = 0,500 | La extensión no permite un veredicto concluyente |

La lámina 8 ya menciona la revisión de 240 respuestas. Se propone agregar allí su resultado, 0,807, para que las limitaciones del juez en otras etiquetas o extensiones no se confundan con la validez de la medición principal. Fuente: informe §§4.6, 5.4 y 5.8; `reports/experiment-b/experimento-b-formal/juez-humano.json` y avance 20.

### 3.3 Confiabilidad de la referencia y unidades

Los kappas 0,783 y 0,554 corresponden a existencia y tipo de enlace en las cuatro series con doble anotación. No certifican exhaustividad de decisiones o relaciones, ni acuerdo en las siete series de evaluación con un anotador. El informe contiene un diagnóstico distinto sobre qué frases son decisiones: acuerdo simple 81,1 % y κ = −0,054, condicionado por prevalencia. Podría mantenerse como precisión de apoyo en notas o limitaciones si el equipo estima que leerlo en voz distrae del mensaje central; no se reinterpretaría como validación global ni como invalidación automática de la referencia.

Las 111 oportunidades de relación son 37 enlaces por tres repeticiones, no 111 relaciones distintas. En OE3 se promedian repeticiones por pregunta. La serie es unidad de selección y partición; el remuestreo principal de respuestas es por pregunta y el de extracción, por reunión. Conviene distinguirlos y revisar con el ayudante el alcance de la dependencia dentro de series, sin reemplazar silenciosamente el análisis preregistrado ni cambiar sus intervalos.

El informe declara una fuga: dos umbrales para dividir fuentes largas se fijaron con mediciones sobre una serie de evaluación para evitar fallos de ejecución. Se propone reconocer la fuga declarada, sin afirmar que se optimizó la corrección sobre evaluación ni presentar la separación como absolutamente libre de excepciones.

### 3.4 Resultado principal e interpretación estadística

Se conserva D16: diferencia C2 − C1 en evolución −0,38, IC 95 % [−0,61; −0,14]. Su dirección es contraria a H1 para C2; no se reclasifica como inconcluso. Las diferencias se calculan antes de redondear, por eso no siempre coinciden con restar los valores de dos decimales de una tabla.

En cambio, no detectar una diferencia no demuestra igualdad. Se propone corregir la leyenda de la lámina 17: «intervalo incluye 1: no se detecta diferencia respecto de la referencia», en lugar de «hereda». La igualdad de medias redondeadas 0,72 en E1 para C3 y C1 tampoco demuestra equivalencia. Para H4, cero detecciones en 42 ítems no prueba ausencia del riesgo ni capacidad para detectarlo: se conserva «no evaluable».

### 3.5 Atribución de errores y costo

Los 21/11/11 casos de OE4 se refieren a 43 respuestas incorrectas de C2 en E1, contando repeticiones. Cuarenta se etiquetaron por una persona y tres se atribuyeron a síntesis mediante una regla automática. Se sugiere incluir este alcance en una nota legible: extracción es la categoría individual más frecuente en ese análisis, no la mayoría de todos los errores del proyecto ni una causalidad exhaustivamente aislada.

La comparación 15,3 s frente a 5,7 s y las 3,9 horas de compilación permiten discutir amortización temporal en el equipo medido. No equivalen a costo económico total, costo energético, valor monetario de la confidencialidad o esfuerzo humano. «No hay amortización en tiempo bajo este montaje» preserva el hallazgo sin extenderlo a dimensiones no medidas.

### 3.6 Extensiones, proyección y aplicabilidad

Las extensiones se comparan con C1 ejecutado en la misma infraestructura: corrección 0,43 en E3, frente a 0,54 en el montaje formal. Se propone explicitarlo antes de interpretar diferencias entre extractores. Los veredictos «mejora» de la tabla de extracción no significan mejora demostrada de la utilidad final.

El recall 0,79 es una proyección lineal de dos puntos con incertidumbre amplia, no un objetivo cuya consecución garantice alcanzar a C1. La sustitución conjunta de decisiones y relaciones y los resultados observados limitan esa lectura. La advertencia de confiabilidad del juez en la sensibilidad de suficiencia podría colocarse junto a la tabla, evitando que el público vea primero una recomendación de desactivarla.

Las condiciones de aplicabilidad siguen siendo propuestas por evaluar. La conclusión central conserva menor corrección y mayor latencia de C2 bajo la configuración usada; no se establecieron condiciones de superioridad neta ni una ventaja de seguridad.

## 4. Sugerencias por lámina sobre el PowerPoint existente

Las siguientes alternativas reutilizan los gráficos, el diseño y la secuencia de Jason. «Precisión» identifica cambios que fortalecen la validez de lo dicho; «presentación» identifica una alternativa visual u oral. No se propone reconstruir la presentación.

| Lámina | Qué se conservaría | Sugerencia localizada | Motivo y criterio de rúbrica |
|---|---|---|---|
| 1 | Título, equipo, tutor, pregunta y apertura | Mantener la pregunta como guía; actualizar solo tiempos si se aceptan ajustes | Contextualización y claridad del recorrido |
| 2 | Diagrama de cuatro reuniones y ejemplo verificado del resumen | Precisar «vínculo entre decisiones no representado explícitamente»; acotar la generalización de que casi todas las reuniones se transcriben | Problema convincente con alcance defendible |
| 3 | Objetivo general ya incorporado, cuatro OE y H1–H4 | Resaltar OG e H1 y revelar progresivamente OE/criterios; las hipótesis secundarias permanecen visibles, sin recitarlas completas | Metodología y legibilidad; no se cambian objetivos |
| 4 | Tabla de antecedentes y distinción académico/practicante | Incorporar KITE/TMRL con una línea de relación/diferencia; indicar que 288/0 es la capa original examinada, mientras 358/46 es la referencia propia | Estado del arte actualizado, brecha explícita y acotada |
| 5 | Ciclo de vida y partición 3/11 | Definir decisión y evolución en una frase; ampliar el recorrido principal del diagrama; dejar la fuga declarada en nota de alcance | Metodología comprensible y justificada |
| 6 | EDA por rol y decisión de no imputar evidencia | Distinguir 47,0 % de actos de diálogo de las proporciones por decisión usadas después; retener la limitación del filtro de candidatos | Conectar datos con decisiones metodológicas |
| 7 | Tabla C0–C3 y colores fijos | Matizar el título de C3; indicar que sustituye decisiones y enlaces conjuntamente y que recibe la referencia de la que salieron preguntas | Validez de los controles |
| 8 | Roles de modelos, métricas y recuadro D16 | Agregar κ = 0,807 / 240; separar calibración y evaluación; priorizar este dato frente a detalles secundarios del catálogo | Metodología y validez de resultados |
| 9 | Gráfico de acuerdo y límite de anotador único | Titular «acuerdo entre anotadores de enlaces»; no generalizarlo a exhaustividad; conservar el diagnóstico de decisiones en apoyo | Resultados e interpretación precisa |
| 10 | Tabla τ y recuentos de relaciones | Aclarar 37 enlaces por tres repeticiones; decir oralmente el mensaje de sensibilidad y dejar cifras exactas visibles | Denominadores y ritmo del video |
| 11 | Resultados por estrato y explicación de E4 | Usar gráfico como foco y tabla como apoyo progresivo; destacar E3 sin esconder E1/E2/E4; rotular C3 como control descriptivo | Comparación clara, no selección conveniente de resultados |
| 12 | D16 y todos los veredictos | Ampliar el contraste principal y la línea de cero; breve nota de redondeo; no convertir H2/H3 en resultados negativos ni H4 en ausencia de riesgo | Resultado principal defendible y conclusiones coherentes |
| 13 | Barras por etapa y tiempos C1/C2 | Rótulo «C2, E1, 43 respuestas con repeticiones»; nota 40 manuales + 3 por regla; hablar de atribución y amortización temporal | Interpretación y unidades |
| 14 | Tabla de seis extractores y proyección | Separar visualmente mejora de extracción de corrección final; contextualizar C1 = 0,43; dejar la proyección como escenario de dos puntos | Resultados y límites de comparación |
| 15 | Síntesis conjunta formal/extensiones y sensibilidad | Conservar las dos piezas, mostrándolas por etapas si ayuda; corregir la inferencia sobre consulta; advertencia del juez junto a la tabla | Discusión crítica y legibilidad |
| 16 | Limitaciones y condiciones de aplicabilidad | Agrupar condiciones relacionadas; decir que son propuestas no probadas; precisar que una corrida formal incluye tres repeticiones | Conclusiones acotadas y claridad |
| 17 | Gráfico por rol y tres dilemas del guion | Corregir «incluye 1 = hereda»; indicar n = 259 con rol; añadir mitigaciones breves para omisiones, corrección y confidencialidad | Implicancias prácticas y análisis ético ligado a evidencia |
| 18 | Conclusión por OG/OE y veredictos | Mantener cifras, matizar aislamiento de estructura, limitar OE4 a E1 y reconocer que no se estableció superioridad neta | Coherencia objetivos–resultados–conclusiones |
| 19 | Cuatro prioridades y regreso a la pregunta inicial | Cerrar con el hallazgo medido; captura validada queda como hipótesis que motiva investigar, no promesa demostrada | Conclusión concreta y trabajo futuro derivado |

## 5. Actualidad del tema, sin desplazar la pregunta del proyecto

### 5.1 Antecedente de la reunión

Podría incorporarse en la revisión entre integrantes que la conversación con el ayudante motivó comprobar si aparecieron antecedentes cercanos desde el inicio del trabajo. El valor de esta actualización sería mostrar conocimiento del estado actual de la discusión, revisar con prudencia la formulación de la brecha y ubicar nuestros resultados dentro de una línea activa. No implica cambiar el diseño retrospectivamente ni usar evidencia ajena para compensar el resultado negativo.

### 5.2 Qué podría aportar al relato

Una formulación breve, compatible con la lámina 4, sería:

> Durante el desarrollo del proyecto aparecieron trabajos sobre memoria conversacional estructurada y recuperación temporal. Refuerzan la actualidad de la pregunta, pero sus tareas y diseños son distintos. Nuestro aporte permanece en la evaluación controlada sobre decisiones de reuniones y en explicitar el costo de sus errores bajo la configuración estudiada.

La palabra «crecimiento» se usaría en sentido cualitativo, apoyado en nuevos ejemplos fechados; no se presentaría como una tendencia bibliométrica cuantificada ni como demostración de que la alternativa compilada supera al RAG.

### 5.3 Referencias seleccionadas y sus límites

| Fuente verificada al 31-12-2026 | Aporte pertinente | Diferencia con el proyecto | Uso sugerido |
|---|---|---|---|
| Li et al., KITE, arXiv v1 del 30-10-2026 | Organiza memoria conversacional y planes de recuperación inspeccionables; combina estructura y apoyo léxico | Evalúa LoCoMo y LongMemEval-S, no decisiones y enlaces del corpus AMI; la ficha no acredita revisión por pares | Antecedente cercano en lámina 4; no trasladar puntuaciones ni atribuir causalidad a nuestro control |
| Huynh et al., TMRL, EMNLP octubre de 2026 | Estudia cómo la representación temporal de la recuperación afecta respuestas | Adapta embeddings para tareas temporales; nuestro diseño no entrena modelos ni implementa esa adaptación | Evidencia de una línea activa y límite de generalización de nuestra línea base |
| Ollama, Local FAQ, consulta 31-12-2026 | Distingue inferencia local y funciones en nube; documenta que la modalidad debe configurarse | No constituye una auditoría de nuestra instalación ni una medición de confidencialidad | Apoyo contextual breve del requisito local, sin convertirlo en resultado |

KITE y TMRL no sustituyen los antecedentes ya preparados por Jason. Podrían complementar la tabla con una fila compacta, o permanecer en notas si el tiempo no permite nombrar ambos. Sus fechas son posteriores al inicio del trabajo; no se afirma que todas sus versiones o ideas se originen después de ese inicio.

### 5.4 Alcance del argumento sobre ejecución local

Se podría explicar que, para una organización que no puede enviar transcripciones a servicios externos, ejecutar localmente puede ser una condición de adopción. Ese posible valor es de control del flujo de datos y está condicionado a que extracción, embeddings, generación, evaluación y almacenamiento se mantengan dentro del perímetro previsto. Usar una interfaz local no prueba por sí solo que todo el procesamiento sea local.

La tesis compara configuraciones en corrección y tiempos; no midió filtraciones, resistencia a ataques, cumplimiento normativo ni reducción de incidentes. Por ello, el argumento local explica la elección de diseño y sus restricciones. No cambia el resultado negativo ni justifica decir «más seguro», «privacidad garantizada», «riesgo eliminado» o «la base compilada es más segura que RAG». C1 también puede ejecutarse localmente: la confidencialidad no es una ventaja exclusiva de C2. No se propone un bloque nuevo de ciberseguridad ni nuevas pruebas de ese tipo para esta entrega.

## 6. Fuentes y trazabilidad

### 6.1 Material oficial y del proyecto

- Rúbrica oficial de presentación final AFG III y transcripciones de clases sincrónicas de la carpeta del curso: seis dimensiones, resultado final completo, claridad ejecutiva y profundidad ligada a evidencia.
- [Guion base](09-jss-guion-video-afg3-final.md), v1.1 antes de esta propuesta; estructura y cifras preservadas.
- [Informe final](../avances/informes/03-jss-informe-final.md), v1.1: §§4.1–4.6, 5.2–5.8, 6–9.
- [Confiabilidad de referencia](../avances/10-jss-confiabilidad-de-la-referencia.md), [Experimento A](../avances/11-jss-resultados-experimento-a.md), [Experimento B](../avances/12-jss-resultados-experimento-b.md).
- [Sesgo por rol](../avances/19-jss-sesgo-por-rol.md), [sensibilidad de suficiencia](../avances/20-jss-sensibilidad-suficiencia.md), [brecha del extractor](../avances/21-jss-brecha-del-extractor.md), [discusión](../avances/28-jss-discusion.md).
- [Validación formal del juez](../../reports/experiment-b/experimento-b-formal/juez-humano.json), [diferencias pareadas](../../reports/tables/final-b-paired.csv), [atribución OE4](../../reports/tables/final-oe4-stages.csv).
- El chat solo aporta el contexto de coordinación y el feedback compartido. No se adjunta, no se transcribe y no se publica contenido personal de la conversación.

### 6.2 Referencias nuevas

- Li, F., Tan, K., Zhou, Z., Wang, Y., Liu, L., Li, H., Du, F., y An, H. (2026). *KITE: Retrieval as a Decision Procedure for Long-Term Conversational Memory*. arXiv:2610.41521v1. https://arxiv.org/abs/2610.41521v1. Texto: https://arxiv.org/html/2610.41521v1. Preprint; se cita la versión del 30 de octubre, sin atribuir aceptación editorial no verificada.
- Huynh, T.-L., Wang, W., Vu, T.-T., Le, T., Gašević, D., Li, Y.-F., y Do, T.-T. (2026). *Efficient Temporal-aware Matryoshka Adaptation for Temporal Information Retrieval*. Proceedings of EMNLP 2026, 5677–5701. https://aclanthology.org/2026.emnlp-main.249.pdf. El orden de autoría sigue el PDF, que difiere en Le/Vu del registro HTML; la referencia ya está incorporada en el avance 04 (bibliografía) v1.11 con el orden del PDF.
- Ollama (s.f.). *FAQ*. https://docs.ollama.com/faq. Documentación técnica consultada el 31 de diciembre de 2026; fuente contextual y no resultado del proyecto.

## 7. Propuesta de revisión y preparación de la grabación

Podríamos revisar primero las precisiones de C3, la validación del juez, la interpretación de intervalos y el alcance de OE4 y tiempos. Después, las alternativas visuales de las láminas 3, 8, 11, 12, 14 y 15. Finalmente, valorar cuánto de los antecedentes nuevos cabe en la lámina 4 sin desplazar la explicación de los resultados.

Antes de grabar, convendría acordar el texto, actualizar únicamente las notas y láminas afectadas y ensayar con sus transiciones. El máximo oficial es 18 minutos; 16 minutos sigue siendo un objetivo interno para dejar margen, no una exigencia adicional de la rúbrica. Los conteos editoriales del guion no predicen de manera exacta el tiempo necesario para decir intervalos o leer gráficos.

Las notas del PowerPoint revisado coinciden con el guion v1.1, aunque su encabezado indica v1.0. El rótulo y los tiempos podrían actualizarse al acordar la revisión. Los gráficos generados desde el proyecto conservarían valores, escalas, muestras e intervalos; si se corrige una leyenda, lo adecuado sería regenerarla desde su fuente, no editar manualmente los resultados.

Las precisiones de interpretación que también aparecen en el informe se señalan aquí para una revisión posterior coherente, pero este PR no reescribe el informe, los objetivos ni las rúbricas oficiales. La revisión humana del equipo y el ensayo siguen siendo los pasos que determinarán qué propuestas se integran.
