# AFG III — Análisis de brechas y propuestas para el cierre del proyecto

| Campo | Detalle |
|---|---|
| Versión | 1.0 |
| Fecha | 2026-12-28 |
| Estado | Propuesta para revisión de Germán, Jason y Gustavo |
| Antecedentes | PR #367, issue #341, avances 13, 22 y 23 |

## 1. Propósito y alcance

Me gustaría que revisáramos conjuntamente cómo estamos respecto de las exigencias de AFG III y qué actividades podrían aportar más valor en el tiempo disponible. La idea es aprovechar el trabajo ya realizado, no reabrir por defecto experimentos cerrados ni ampliar innecesariamente el alcance. Este documento distingue requisitos del curso, evidencia disponible, brechas de comunicación o investigación y alternativas para conversar con el ayudante. Ninguna prioridad, fecha interna o actividad experimental propuesta constituye un acuerdo del equipo.

La revisión se basa en los materiales disponibles hasta el 28 de diciembre y en la documentación del proyecto. No implica una nueva ejecución de los experimentos ni certifica el cumplimiento de las rúbricas. Los estados de preparación de los entregables deben confirmarse entre nosotros.

## 2. Qué solicita AFG III

El syllabus define cuatro resultados de aprendizaje: analizar los resultados y su aplicación, elaborar conclusiones vinculadas al aporte del proyecto, comunicar los hallazgos oralmente y por escrito ante una audiencia especializada e interdisciplinaria, y distinguir los alcances éticos a partir de los resultados y conclusiones.

| Entrega | Plazo | Ponderación | Fuente |
|---|---|---:|---|
| Presentación final | 04/01/2027, 23:59 | 45% | Clase 1, calendario; syllabus |
| Evaluación entre equipos | 11/01/2027, 23:59 | 10% | Clase 1, calendario; syllabus |
| Informe final | 01/02/2027, 23:59 | 45% | Clase 1, calendario; syllabus |

El año se desprende del calendario de diciembre de 2026. Conviene confirmar los plazos en Coursera. La guía de semana 2 menciona un video de avance, mientras el calendario de la primera clase contempla reunión con tutor; podríamos confirmar si existe alguna actividad adicional pendiente. La participación de todos en el video es altamente deseable según la segunda clase; una ausencia justificada es admisible. El examen de grado es posterior al cierre del curso y su calendario se comunica separadamente.

## 3. Presentación final: contraste con la rúbrica

La rúbrica contempla seis dimensiones, con niveles de 0 a 3 puntos. El máximo de duración es 18 minutos por equipo y la clase 1 indica una penalización de 10 puntos por excederlo. Se contempla entrega del video y publicación en el foro. La siguiente matriz traduce el nivel Excelente a posibles acciones de preparación, no a nuevas exigencias.

| Dimensión | Qué busca la rúbrica | Qué tenemos | Brecha o aspecto por revisar | Propuesta y evidencia de cierre |
|---|---|---|---|---|
| Contextualización y problema | Claridad, marco teórico, relevancia, ejemplos concretos | Avances 01 y 03; preinforme 02 | Hacer comprensible el problema para una audiencia interdisciplinaria | Mostrar un ejemplo sintético o autorizado de evolución de una decisión y explicar por qué recuperar texto no equivale a mantener su estado. Una lámina con problema, pregunta y aporte. |
| Estado del arte | Literatura relevante y actualizada, relación con el proyecto y brecha | Avance 04 | Confirmar vigencia y distinguir aportes de trabajos relacionados | Matriz breve de enfoques, qué resuelven y qué queda abierto; verificar citas y evitar afirmar novedad absoluta. |
| Metodología | Pasos, técnicas, pertinencia y justificación | Avances 02, 06–10; protocolos y ADR | Sintetizar particiones, referencia, condiciones, métricas y controles sin perder rigor | Diagrama del experimento A y B, tabla C0–C3, justificación de modelo local, separación desarrollo/evaluación y reglas de evaluación. |
| Resultados | Organización, gráficos, análisis e interpretación | Avances 11–13 y 18–21 | Integrar extensiones sin confundir montajes ni fuerza de evidencia | Tabla formal, intervalos, errores y síntesis de observaciones docentes; cada cifra vinculada a su fuente. |
| Conclusiones | Derivación lógica, implicaciones prácticas y teóricas, futuro | Avances 13, 22 y 23 | Acordar alcance de las afirmaciones y actividades futuras | Cierre por objetivo e hipótesis, limitaciones y escenarios de aplicación; registrar qué queda fuera y por qué. |
| Audio y video | Calidad, estructura visual y legibilidad | Guion de AFG II y propuesta complementaria | Confirmar estado de PPT, guion y grabación de AFG III | Reutilizar materiales vigentes, acordar intervenciones, ensayo cronometrado, revisión audiovisual y comprobación de publicación. |

### 3.1. Posible narrativa para el video

| Bloque | Tiempo orientativo | Mensaje |
|---|---:|---|
| Problema y ejemplo | 1:30 | Las decisiones y sus cambios quedan dispersos en transcripciones. |
| Estado del arte | 1:30 | Qué aporta la comparación entre recuperación textual y representación persistente. |
| Objetivos e hipótesis | 1:00 | Qué se evaluó y qué se esperaba observar. |
| Datos y referencia humana | 2:00 | Corpus AMI, partición por serie, anotación y confiabilidad. |
| Diseño experimental | 2:30 | Condiciones, métricas, controles y atribución de errores. |
| Resultados formales | 3:30 | Extracción, utilidad, evidencia y costos. |
| Análisis complementarios | 2:00 | Rol, suficiencia y brecha del extractor. |
| Discusión, ética y limitaciones | 2:00 | Alcance real de los resultados y riesgos. |
| Conclusiones y futuro | 1:30 | Respuesta a la pregunta y próximos pasos. |
| Total | 17:30 | Margen de 30 segundos respecto del máximo. |

Podríamos ajustar esta distribución según la PPT y el ensayo, sin fijar aún quién presenta cada sección. La propuesta del avance 23 para AFG II es un antecedente, no el guion definitivo de AFG III.

## 4. Qué tenemos: evidencia científica

El repositorio mcd-afg contiene la evaluación experimental y OpenKOS el sistema evaluado. Conviene distinguir la versión/configuración congelada para cada experimento del estado actual del motor. El objetivo no es demostrar que la versión más reciente del producto supera RAG, sino responder la pregunta bajo las condiciones efectivamente evaluadas.

### 4.1. Resultados formales

Fuente: avance 13 v1.3, notebooks 28–31 y tablas finales. Modelo qwen3:8b, once series de evaluación; una corrida formal por experimento, con repeticiones de extracción según el protocolo.

| Condición | Descripción | Corrección total | E3: evolución |
|---|---|---:|---:|
| C0 | Sin contexto | 0,16 | 0,01 |
| C1 | Recuperación de texto (RAG) | 0,72 | 0,54 |
| C2 | Base construida automáticamente | 0,49 | 0,17 |
| C3 | C2 con decisiones y relaciones de referencia humana | 0,80 | 0,71 |

C3 conserva el código de consulta y contenido no decisorio de C2; sustituye decisiones y relaciones. No es un techo perfecto ni permite aislar causalmente el efecto de ambos componentes. Su comparación con C1 es descriptiva, no un contraste confirmatorio preespecificado. El total incluye E4; no es el promedio simple de E1–E3. En E4 C2 y C3 se abstienen correctamente en todos los casos.

| Objetivo | Evidencia | Lectura y posible mejora de comunicación |
|---|---|---|
| OE1 Referencia humana | 14 series, 358 decisiones, 46 relaciones; kappa existencia 0,783 y tipo 0,554 | Explicar particiones, cobertura de doble anotación (4 de 11 series de evaluación), adjudicación y límites de confiabilidad. |
| OE2 Extracción | Precisión 0,149; recall 0,308; F1 0,201 (IC95% 0,161–0,240) | Mostrar pérdida de decisiones y relaciones: 11/111 oportunidades acumuladas en tres repeticiones; 11/24 cuando ambas decisiones estaban disponibles. No confundir denominadores. |
| OE3 Utilidad | C2 inferior a C1 en el contraste principal E3; diferencia -0,38, IC95% -0,61 a -0,14 | Explicar corrección, respaldo, citación, abstención y costo como dimensiones distintas. No presentar una respuesta correcta sin cita válida como éxito de citación. |
| OE4 Errores | 43 respuestas incorrectas E1 de C2: 21 extracción, 11 recuperación, 11 síntesis | Mostrar distribución y método de atribución; 40 casos manuales y 3 por regla automática de síntesis. No extrapolar esta distribución a E3. |

En costo, la latencia reportada es 15,3 s para la base frente a 5,7 s para RAG, además del costo inicial de construcción. No existe punto de equilibrio bajo esas mediciones. Podríamos presentar la máquina y configuración, y aclarar que no es una conclusión universal sobre otros despliegues.

### 4.2. Hipótesis y criterio principal

| Elemento | Lectura documentada | Propuesta de comunicación |
|---|---|---|
| D16 | No respaldado; dirección contraria a la esperada | Mostrar diferencia e intervalo, no solo etiqueta del software. |
| H1 | No respaldada para C2; C3–C1 descriptivo | Evitar afirmar superioridad estadística de C3. |
| H2 | No concluyente; diferencia de brechas 0,25, IC95% -0,04 a 0,54 | Explicitar incertidumbre. |
| H3 | No concluyente; pocos enlaces recuperados y errores de tipo | No convertir ausencia de errores de dirección en garantía. |
| H4 | No evaluable con el juez utilizado; no se marcaron respuestas desactualizadas en los 42 ítems | Considerar evaluación adicional o declarar límite. |

Un resultado contrario a la hipótesis es un hallazgo válido. La retroalimentación docente del avance 22 reconoce expresamente el valor de haber declarado las hipótesis antes de observar los resultados.

## 5. Retroalimentación de AFG II y brechas de cierre

| Observación | Trabajo ya realizado | Qué podríamos hacer ahora |
|---|---|---|
| Combinar participación y recuperación por rol | Avance 19, notebook 38, #339. PM: razón 1,16 (IC 1,02–1,30), frágil; diseñador de interfaz 0,43, persiste en dos de tres análisis de sensibilidad. | Integrar la evidencia y sus límites en resultados y ética; evitar una afirmación general de amplificación jerárquica. |
| Tratar suficiencia como parámetro | Avance 20, notebook 40, ADR 0027, #336–338 y #358. Comparación activo/apagado realizada. | Presentar las estimaciones como no concluyentes; discutir si vale la pena adjudicar discrepancias o si basta delimitar el alcance. |
| Estimar mejora necesaria del extractor | Avances 18 y 21, notebooks 33 y 39, #340 y #342. Proyección recall 0,79 (IC 0,52–0,96), formal 0,31, mejor alternativo 0,71. | Mostrar supuestos de interpolación y contraste observado. No tratar 0,79 como umbral demostrado. |
| Priorizar pasos futuros | Avances 22 y 23; #341 pendiente en la copia revisada | Acordar actividades, exclusiones y justificación; registrar decisión en el issue y actualizar documentos según corresponda. |

En la extensión de extractores, C1 E3 es 0,43 en la infraestructura posterior, frente a 0,54 en el montaje formal. C2 oscila entre 0,17 y 0,38 en la comparación posterior. Ningún extractor demuestra superar C1; uno queda estadísticamente por debajo y los restantes intervalos incluyen empate. Podríamos mantener ambos montajes separados en tablas y láminas.

## 6. Alternativas para cubrir las brechas científicas

### A. Consolidar lo realizado sin nuevas corridas

Podríamos cerrar con la evidencia existente, integrando las respuestas a las observaciones, la incertidumbre y las limitaciones. El producto sería una matriz de afirmaciones y fuentes, gráficos revisados y conclusiones actualizadas. Es la alternativa de menor dependencia técnica y permite preparar el video con tiempo. Su límite es que no resuelve las preguntas abiertas sobre el mecanismo de pérdida de utilidad.

### B. Profundizar en la confiabilidad de la evaluación complementaria

La verificación humana de 60 respuestas desbloqueadas al apagar suficiencia ya se realizó: kappa 0,500 en corrección y 0,353 en respaldo, ambos inferiores a 0,70. No se adjudicaron los desacuerdos. Las estimaciones del juez (C2: +18,0 puntos de corrección y +34,7 de respuestas sin respaldo) son no concluyentes.

Podríamos revisar el protocolo y los desacuerdos existentes, distinguir ambigüedad de pregunta, criterio de corrección, evidencia y errores del juez, y acordar adjudicación independiente si es viable. Si se cambia la rúbrica o el juez, convendría documentarlo y validar sobre casos independientes antes de interpretar nuevas corridas. No se propone ajustar el umbral a posteriori para obtener un resultado favorable. El entregable sería un registro de adjudicación, métricas y decisión explícita sobre qué afirmaciones son defendibles. Si no hay tiempo, conservar la etiqueta no concluyente es una alternativa legítima.

### C. Diagnosticar recuperación, suficiencia y síntesis

En línea con el avance 23, podríamos estudiar casos E3 donde la extracción mejoró pero la respuesta sigue fallando. Una secuencia de diagnóstico posible sería:

1. Comprobar si las decisiones y relaciones necesarias existen en la base.
2. Verificar si se recuperan ante la pregunta, registrando evidencia disponible y recuperada.
3. Examinar si el chequeo de suficiencia permite o bloquea responder.
4. Revisar si la síntesis usa correctamente el contexto y cita la fuente.
5. Clasificar casos ambiguos o con múltiples causas sin forzar atribuciones.

Podríamos comenzar con trazas ya disponibles y una muestra acordada, manteniendo la separación desarrollo/evaluación. Si se identifica una modificación, definir antes de ejecutarla la condición de comparación, métricas, versión, preguntas, reglas de evaluación y criterio de lectura. El resultado sería una tabla de fallos por etapa y, solo si se acuerda, una comparación controlada. Un diagnóstico exploratorio no debe presentarse como confirmación causal ni sustituir los resultados formales.

### D. Líneas complementarias

| Alternativa | Qué aportaría | Dependencia y posible criterio para dejarla como futuro |
|---|---|---|
| H4: evaluación de desactualización | Instrumento capaz de distinguir estados vigentes y obsoletos | Requiere criterio y validación; si no es viable, declarar no evaluable. |
| Ampliar doble anotación | Mejor caracterización de la referencia | Requiere tiempo de anotadores y adjudicación; conservar cobertura actual explícita si no se amplía. |
| Contraste adicional C3–C1 | Evidencia adicional sobre la comparación | Definir protocolo antes de una nueva evaluación; no convertir retrospectivamente el contraste descriptivo en confirmatorio. |
| Más extractores | Explorar sensibilidad a modelo y diseño | Ya hay una extensión amplia; considerar solo si responde una pregunta específica y tiene recursos acordados. |

### 6.1. Cómo podríamos elegir

Para cada alternativa, podríamos valorar: contribución a la pregunta principal, relación con la retroalimentación docente, disponibilidad de datos y trazas, confiabilidad de evaluación, esfuerzo de implementación/anotación, riesgo para la fecha del video y posibilidad de comunicar resultados antes del informe. Una opción razonable para conversar es consolidar A para el 4 de enero, evaluar B y C según viabilidad y dejar D como trabajo futuro salvo acuerdo distinto. No es una decisión tomada.

## 7. Evaluación entre equipos — 11 de enero

El archivo `revision entre equipos.pdf` contiene la asignación de grupos. No se ha confirmado aquí nuestro identificador. Podríamos verificarlo, revisar el video asignado, confirmar el instrumento de evaluación en Coursera, acordar cómo fundamentar la retroalimentación y comprobar la entrega. No corresponde asumir que la rúbrica de presentación sea idéntica al formulario de revisión sin confirmarlo.

## 8. Informe final — 1 de febrero

La rúbrica contiene doce dimensiones, con niveles de 1 a 5. El límite es 30 páginas de contenido, excluidas portada, bibliografía y anexos. La segunda clase recomienda anexos mínimos y menciona aproximadamente diez páginas como orientación, no como regla escrita; no se exige ejecutar código durante la evaluación. El informe debería ser autocontenido y remitir a evidencia técnica sin trasladar el argumento central a anexos.

| Dimensión | Base disponible | Brecha y propuesta de cierre |
|---|---|---|
| Introducción | Preinforme 02, avance 01 | Actualizar motivación, contexto, aporte y panorama del documento a la luz del resultado final. |
| Problema y objetivos | Avances 01 y 03 | Mantener formulación trazable; justificar alcance y conectar cada objetivo con evidencia y conclusión. |
| Estado del arte | Avance 04 | Revisar vigencia, comparación crítica, citas y brecha específica. |
| Resumen técnico | Avances 02, 06–10, ADR, notebooks | Sintetizar datos, exploración, preparación, diseño, modelos, métricas, partición, validación, versiones y reproducibilidad. |
| Resultados | Avances 10–13 y 15–21 | Integrar tablas y gráficos formales y complementarios, denominadores, incertidumbre y criterios de lectura. |
| Discusión | Avances 13, 18–23, preinforme | Contrastar literatura, explicar resultados inesperados, robustez, factores de confusión, límites y aplicación organizacional. |
| Conclusiones | Avance 13 | Responder objetivos e hipótesis sin exceder evidencia; incorporar extensiones con sus límites. |
| Alcances éticos | Avances 05, 19, 20 y 22 | Vincular dilemas con hallazgos concretos y medidas de mitigación. |
| Trabajo futuro | Avances 13, 22 y 23 | Priorizar líneas derivadas de resultados y justificar exclusiones. |
| Estructura | Preinforme y modelo de informe de la rúbrica | Adaptar a formato final; revisar navegación, secuencia, tablas y límite de páginas. |
| Gramática | Documentación existente | Revisión cruzada de redacción, terminología, siglas y coherencia. |
| Citas bibliográficas | Avance 04 y preinforme | Comprobar correspondencia texto–referencias, estilo uniforme y exactitud. |

### 8.1. Distribución orientativa de espacio

Resumen e índice 2; introducción 1; problema y objetivos 2; estado del arte 4; resumen técnico 6; resultados 6; discusión 4; conclusiones 2; ética 2; trabajo futuro 1. Total: 30 páginas. Es un presupuesto conservador, ajustable tras revisar el formato oficial; tablas y figuras del cuerpo deben caber en el límite. Podríamos reservar espacio mediante una primera versión integrada antes de editar el detalle.

### 8.2. Discusión y ética: posibles conexiones

| Hallazgo o decisión | Implicación | Propuesta para discutir |
|---|---|---|
| Extracción incompleta y relaciones faltantes | Pérdida de contexto y de evolución de decisiones | Mostrar procedencia y límites; revisión humana para decisiones críticas. |
| Respuestas sin respaldo y abstención | Riesgo de confianza injustificada o de pérdida de utilidad | Distinguir corrección, evidencia y citación; diseñar políticas de abstención verificables. |
| Diferencias por rol | Posible subrepresentación de determinadas voces | Monitorear representación por rol y reportar sensibilidad e incertidumbre. |
| Procesamiento local y extensión con servicios externos | Diferencias entre corpus público y datos confidenciales | Explicitar que la extensión usa transcripciones públicas y que un despliegue confidencial requiere condiciones distintas. |
| Evaluación automática no concluyente en muestra posterior | Riesgo de aceptar mediciones poco confiables | Validación humana, adjudicación y límites de uso de las métricas. |
| Latencia y construcción de la base | Costo y viabilidad organizacional | Comunicar hardware, escenario y ausencia de equilibrio bajo las condiciones medidas. |

## 9. Propuesta de coordinación y criterios de cierre

| Actividad | Entregable verificable | Momento sugerido | Dependencia |
|---|---|---|---|
| Revisar alcance con ayudante y equipo | Acuerdo documentado en #341 | Antes del video | Disponibilidad del equipo |
| Consolidar resultados y retroalimentación | Matriz objetivo–afirmación–fuente; tablas revisadas | Antes del video | Avances vigentes |
| Revisar PPT y guion | Versión compartida y coherente con rúbrica | Antes del video | Alcance acordado |
| Ensayar y grabar | Video legible, audio claro, duración comprobada | 1–3 enero, orientativo | PPT y guion |
| Entregar y publicar | Confirmación en plataforma y foro | 4 enero | Video final |
| Evaluar equipo asignado | Evaluación fundamentada y comprobante | 11 enero | Asignación e instrumento |
| Decidir análisis B/C/D | Protocolo o justificación de exclusión | Por acordar con ayudante | Tiempo, datos y evaluación confiable |
| Integrar informe | Borrador autocontenido y matriz de rúbrica | Enero | Resultados acordados |
| Revisión final | Citas, cifras, extensión, coherencia y entrega | Antes del 1 febrero | Borrador integrado |

No se asignan responsables ni compromisos individuales. Podríamos definirlos juntos después de revisar el esfuerzo y disponibilidad. Si se permiten análisis posteriores al video, convendría documentar su fecha, alcance y diferencia respecto de lo presentado.

## 10. Consultas propuestas para la reunión con el ayudante

Al revisar los requerimientos y nuestros avances, me surgieron algunas consultas que podríamos conversar hoy con el ayudante, especialmente de cara a la presentación del 4 de enero. Las dejo para que las revisemos juntos y podamos complementarlas o seleccionar las que nos parezcan más pertinentes.

### Presentación final — 4 de enero

| ID | Consulta | Aspecto por aclarar |
|---|---|---|
| C01 | ¿El video debe reflejar el cierre experimental definitivo o podemos incorporar análisis complementarios posteriormente en el informe? | Alcance experimental. |
| C02 | A partir de los resultados disponibles, ¿qué aspectos considera que podríamos fortalecer antes de la presentación? | Prioridades. |
| C03 | ¿Qué nivel de profundidad técnica se espera dentro de los 18 minutos? | Selección de contenidos. |
| C04 | ¿Qué relevancia convendría dar a los análisis derivados de la retroalimentación del segundo preinforme? | Equilibrio entre resultados formales y complementarios. |
| C05 | ¿Se requiere la participación oral de todos los integrantes? | Organización del video. |
| C06 | ¿Habrá retroalimentación posterior a la presentación que podamos incorporar al informe? | Planificación de enero. |

### Alcance científico y metodológico

| ID | Consulta | Aspecto por aclarar |
|---|---|---|
| C07 | Considerando que C2 no supera a C1 en los resultados formales, ¿la evidencia disponible permite cerrar adecuadamente la investigación si explicitamos sus límites? | Suficiencia de la evidencia. |
| C08 | ¿Los análisis complementarios responden suficientemente a las observaciones del segundo preinforme? | Retroalimentación previa. |
| C09 | Dada la concordancia de la evaluación complementaria de suficiencia, ¿convendría adjudicar los desacuerdos o documentar la limitación? | Confiabilidad. |
| C10 | ¿Sería pertinente profundizar en recuperación, suficiencia y síntesis para comprender la brecha entre C2 y C1? | Diagnóstico del sistema. |
| C11 | ¿Podríamos mantener las hipótesis no concluyentes o no evaluables como tales y proponer líneas futuras? | Cierre de hipótesis. |
| C12 | ¿Aportaría valor ampliar la doble anotación o sería suficiente explicitar su cobertura actual? | Referencia humana. |
| C13 | ¿Sería pertinente un contraste adicional C3–C1 o mantener la comparación como descriptiva? | Alcance de la comparación. |
| C14 | ¿Qué análisis adicionales aportarían mayor valor y cuáles podrían quedar como trabajo futuro? | Priorización. |

### Evaluación entre equipos — 11 de enero

| ID | Consulta | Aspecto por aclarar |
|---|---|---|
| C15 | ¿Se utilizará la rúbrica de presentación o un instrumento específico? | Criterios. |
| C16 | ¿La evaluación se entrega individualmente o por equipo? | Modalidad. |
| C17 | ¿Qué formato y profundidad se esperan para la retroalimentación? | Preparación. |

### Informe final — 1 de febrero

| ID | Consulta | Aspecto por aclarar |
|---|---|---|
| C18 | ¿Hay aspectos del segundo preinforme que convendría reformular especialmente al adaptarlo al informe final? | Estrategia de redacción. |
| C19 | Dentro de las 30 páginas, ¿qué nivel de detalle metodológico y experimental se espera en el cuerpo principal? | Distribución del espacio. |
| C20 | ¿Existe alguna restricción adicional para los anexos? | Evidencia complementaria. |
| C21 | ¿Qué información debería quedar autocontenida en el informe y cuál podría respaldarse mediante enlaces a notebooks, protocolos y ADR? | Trazabilidad. |
| C22 | ¿Cómo convendría integrar los experimentos posteriores al diseño original, distinguiéndolos de los resultados formales? | Comunicación científica. |
| C23 | ¿Qué profundidad se espera en la discusión ética sobre sesgo por rol, confiabilidad y privacidad? | Alcance ético. |
| C24 | ¿Podríamos recibir retroalimentación sobre un borrador antes de la entrega definitiva? | Revisión. |

### Registro de orientaciones y acuerdos

| Consulta | Orientación del ayudante | Posible acción | Acuerdo del equipo |
|---|---|---|---|
| Por completar | | | |

También podríamos revisar entre nosotros el estado de la PPT, el guion y el borrador del informe, para identificar qué podemos reutilizar. Con las orientaciones de la reunión y nuestros comentarios, podríamos acordar el alcance en #341 y organizar las entregas sin duplicar trabajo.

## 11. Fuentes y trazabilidad

Material académico consultado (carpeta AFG 3): `Syllabus del Curso.docx`, `AFG_3__Clase_1.pdf`, `Clase sincrónica 1.docx`, `Clase sincrónica 2.docx`, `Guidelines semana 2.docx`, `Guidelines semana 3.docx`, `Guidelines semana 4.docx`, `Rubrica presentacion final AFG 3.pdf`, `Rubrica_AFG_III_ver_2.pdf`, `revision entre equipos.pdf`. Se resumen los criterios; no se reproducen ni se publican los archivos docentes. Las carpetas de semanas 5–8 de la copia revisada no contienen materiales; podrían existir actualizaciones en la plataforma.

Antecedentes del proyecto:

- [Avance 01: problema](../avances/01-jss-problema.md), [02: datos](../avances/02-jss-fuente-de-datos.md), [03: objetivos](../avances/03-jss-objetivos.md), [04: bibliografía](../avances/04-jss-bibliografia.md), [05: ética](../avances/05-jss-aspectos-eticos.md).
- [06: metodología](../avances/06-jss-metodologia.md), [07: exploración](../avances/07-jss-analisis-exploratorio.md), [08: métricas](../avances/08-jss-metricas-y-criterio-de-exito.md), [09: modelos](../avances/09-jss-modelos-y-justificacion.md).
- [10: referencia](../avances/10-jss-confiabilidad-de-la-referencia.md), [11: experimento A](../avances/11-jss-resultados-experimento-a.md), [12: experimento B](../avances/12-jss-resultados-experimento-b.md), [13: conclusiones](../avances/13-jss-conclusiones.md).
- [18: extensión](../avances/18-jss-extension-modelos-de-pago.md), [19: rol](../avances/19-jss-sesgo-por-rol.md), [20: suficiencia](../avances/20-jss-sensibilidad-suficiencia.md), [21: brecha](../avances/21-jss-brecha-del-extractor.md), [22: retroalimentación](../avances/22-jss-retroalimentacion-preinforme-02.md), [23: propuesta complementaria](../avances/23-gm-propuesta-presentacion-final.md).
- [Notebook 31](../../notebooks/31-jss-resultados-finales.ipynb), [issue #341](https://github.com/jasonssdev/mcd-afg/issues/341), [PR #367](https://github.com/jasonssdev/mcd-afg/pull/367), [OpenKOS](https://github.com/jasonssdev/openkos).
