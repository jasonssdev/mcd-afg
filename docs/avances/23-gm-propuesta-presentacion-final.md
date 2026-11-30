# Propuesta complementaria para la presentación final de AFG2

| | |
|---|---|
| **Documento** | 23 — Propuesta complementaria para la presentación final |
| **Autor** | Gustavo Martínez |
| **Versión** | 1.0 |
| **Fecha** | 2026-11-30 |
| **Estado** | Propuesta para revisión de Jason y del equipo |
| **Base de trabajo** | Guion de semana 8 v1.2 y avances vigentes al preparar la presentación |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-30 | Se reúnen sugerencias de alcance, interpretación y apoyo visual, con una propuesta de foco para AFG3 y una guía para actualizar manualmente la PPT. | Acompañar el guion de la presentación final con precisiones sustentadas en los análisis disponibles, para revisión del equipo antes de grabar. |

## Sentido de la propuesta

El guion preparado por Jason integra el problema, los antecedentes, la metodología, los
resultados y la reflexión ética. Esta propuesta parte de ese trabajo y reúne algunos matices
que podrían ayudar durante la exposición y las preguntas del equipo docente. La versión 1.3
propuesta del guion traslada esos matices al texto hablado y al plan de láminas.

El criterio de lectura es relacionar cada afirmación con la comparación que la respalda.
Las cifras proceden de los notebooks publicados y de los avances que los citan. La actualización
de la PPT queda a cargo de la edición manual del equipo, usando el guion y la tabla de este
avance como referencia.

## Aportes que se propone considerar

### Alcance del control con referencia humana

C3 incorpora las decisiones humanas y sus relaciones mediante enlaces, mientras conserva el
código de consulta y el contenido no decisorio de C2. Hacer visible ese alcance ayudaría a
interpretar el aumento de corrección y a distinguirlo del contraste principal C2–C1.
El resultado de C3 frente a C1 conserva el carácter descriptivo definido en la metodología.
El aporte del control puede presentarse como potencial de consultar información decisoria de
referencia, acompañado por los desafíos que muestran los análisis posteriores. [ADR 0013](../decisions/0013-adr-composicion-de-la-base-c3.md),
[avance 13, §4](13-jss-conclusiones.md#4-qué-significa).

### Relación entre extracción y respuestas

La proyección lineal de recall en E3 sitúa la estimación formal en 0,79, con intervalo de 0,52
a 0,96. Su interpretación depende de la recta entre C2 y C3, del recall global fijo y del
extremo de referencia humana. Podría mostrarse como un escenario exploratorio acompañado
por su contraste con las respuestas observadas. [Avance 21, §2 y §3](21-jss-brecha-del-extractor.md).

La proyección usa C1 formal de 0,54 en E3. Las respuestas con los nuevos extractores se comparan
con C1 de 0,43, medido en la infraestructura posterior. Identificar ambos montajes en pantalla
ayudaría a seguir esa transición. En la comparación posterior, las medias de C2 van de 0,17 a
0,38. Ningún extractor demuestra superar a C1, solo uno queda estadísticamente por debajo y
los demás intervalos incluyen el empate. [Avance 18, §7](18-jss-extension-modelos-de-pago.md#7-las-respuestas-de-c2-con-cada-extractor-frente-a-c1),
[avance 21, §6](21-jss-brecha-del-extractor.md#6-qué-muestran-las-respuestas-reales).

La recuperación de relaciones podría acompañar al recall de decisiones porque conecta
directamente con evolución. Los 11 enlaces en 111 oportunidades son un total acumulado de
tres repeticiones. El resultado condicionado, 11 de 24, considera las oportunidades en que
ambas decisiones estaban disponibles. Esa distinción ayudaría a interpretar el origen de las
pérdidas de E3. [Avance 13, OE2](13-jss-conclusiones.md#2-qué-se-encontró-en-cada-objetivo),
[notebook 28, §3.1](../../notebooks/28-jss-experimento-a.ipynb).

### Evaluación y lectura ética

Los cambios del chequeo relajado son estimaciones del juez sobre las 74 preguntas de E1 a E3,
con tres repeticiones. La marca de no concluyente podría acompañarlas tanto en resultados
como en ética. Separar la calibración inicial del juez, su validación formal y la muestra
posterior permite seguir el alcance de sus distintos kappas. [Avance 20, §2 a §4](20-jss-sensibilidad-suficiencia.md),
[avance 09, §6.3](09-jss-modelos-y-justificacion.md).

Corrección, respaldo y citación tienen reglas propias. La ausencia de una cita válida es
una falla de citación, incluso cuando el contenido es correcto. Para privacidad se propone
expresar la ejecución local como requisito del entorno confidencial considerado. La extensión
con transcripciones públicas enviadas a terceros tiene su declaración específica. [Avance 08, §4.4](08-jss-metricas-y-criterio-de-exito.md#44-oe3-la-utilidad-funcional-experimento-b),
[avance 05](05-jss-aspectos-eticos.md).

## Propuesta de foco para discutir en AFG3

A partir de la mejora de extracción y de la abstención que persiste en E3, se propone
considerar el siguiente orden de trabajo durante la discusión del issue #341.

1. **Contar con una evaluación confiable de las respuestas nuevas.** Permitiría interpretar
   los cambios del sistema con el mismo cuidado de la validación formal.
2. **Concentrar el diagnóstico en recuperación, suficiencia y respuesta de OpenKOS.** El
   objetivo sería ubicar dónde se pierde la utilidad de las decisiones recuperadas y, a partir
   de ello, definir una modificación controlada y una comparación verificable.
3. **Ubicar H4 y la ampliación de la referencia como líneas complementarias.** El equipo
   podría ajustar su prioridad según el tiempo disponible y el resultado del diagnóstico.

Esta es una sugerencia para complementar la discusión existente. El acuerdo de alcance se
registra en el issue y en el avance 22 cuando el equipo lo valide. [Issue #341](https://github.com/jasonssdev/mcd-afg/issues/341),
[avance 22, §3](22-jss-retroalimentacion-preinforme-02.md#3-lo-que-está-pendiente).

## Guía para la actualización manual de las diapositivas

La numeración corresponde a las 24 láminas de la presentación compartida. Los títulos,
textos hablados y tiempos propuestos se encuentran en el
[guion v1.3](../entregables/08-jss-guion-video-afg2-semana8.md#plan-de-láminas).

| Lámina | Ajuste que se propone considerar | Qué podría aportar |
|---|---|---|
| 1 | Relacionar el adelanto de resultados con el control y con los análisis posteriores. | Dar continuidad entre la pregunta inicial y el cierre. |
| 2 | Identificar el escenario de diseño con roles asignados dentro del corpus AMI. | Contextualizar el dominio y su alcance de generalización. |
| 3 | Presentar las dimensiones de comparación que motivan el trabajo. | Vincular la relevancia académica con los experimentos. |
| 4 | Usar «tres líneas de investigación» y describir el alcance específico de C3. | Reconocer los trabajos agrupados y situar el aporte del control. |
| 5 | Nombrar decisiones y relaciones en C3 y definir el costo de errores como pérdida de corrección. Separar el rótulo inferior del texto de C3. | Precisar la intervención y dar espacio a los textos que se superponen. |
| 6 | Trasladar el texto hablado propuesto sobre las cuatro fases. | Conectar cada objetivo con su resultado. |
| 7 | Acompañar D16 con la partición y la explicación breve del bootstrap. | Hacer visible el criterio fijado antes de evaluar. |
| 8 | Identificar la calibración inicial del juez y la ejecución local formal. | Distinguir los roles de los modelos y las etapas de validación. |
| 9 | Vincular el screen a las series de desarrollo y a su regla previa. | Acotar la elección del extractor formal. |
| 10 | Usar el título «Ajuste de C1 y límites del modelado». | Describir directamente el ajuste, las librerías y sus limitaciones. |
| 11 | Acompañar la confiabilidad con las cuatro series de control y las siete de un solo anotador. | Mantener visible el alcance de la referencia. |
| 12 | Indicar que el total incluye E4, donde abstenerse puede ser correcto. | Precisar qué resume la corrección total. |
| 13 | Trasladar el texto hablado del resultado negativo y el intervalo de D16. | Conservar el contraste principal como eje de los resultados. |
| 14 | Rotular las entradas como «decisiones y relaciones». Usar un título centrado en el potencial observado en C3 y anotar C3–C1 como descriptivo. | Conectar el control con su intervención y su alcance. |
| 15 | Añadir 11/111 oportunidades de enlaces acumuladas en tres repeticiones y 11/24 con ambos extremos disponibles. | Conectar la extracción con la dificultad de evolución. |
| 16 | Identificar el hardware de la comparación de 15,3 y 5,7 segundos. | Contextualizar el tiempo de pared. |
| 17 | Identificar el costo como cálculo por tokens y tarifas, incluidos pilotos. Reservar 35 segundos. | Dar trazabilidad al costo y espacio oral a los resultados nuevos. |
| 18 | Separar la proyección formal de las respuestas posteriores. Mostrar C1 formal 0,54 y actual 0,43, y «ningún extractor demuestra superar a C1». Añadir la cautela sobre los intervalos. | Distinguir el escenario lineal, las medias y las diferencias demostradas. |
| 19 | Identificar las cifras como estimaciones del juez en 74 preguntas de E1 a E3 y hacer visible «no concluyente» junto a ambos veredictos. | Conservar la cautela de la verificación humana durante toda la lectura. |
| 20 | Usar un título centrado en la pérdida diferencial del diseñador de interfaz. Conservar el matiz frágil del PM y la sensibilidad del UI. | Presentar el resultado por rol con su incertidumbre. |
| 21 | Separar falla de citación, corrección y respaldo. Recoger la lectura no concluyente del chequeo y el requisito local contextualizado. | Vincular el análisis ético con las métricas y el entorno de uso. |
| 22 | Distinguir la validación formal del juez de sus limitaciones en C0, evidencia, chequeo relajado y H4. | Distinguir el alcance de cada validación. |
| 23 | Mostrar el foco para AFG3 como propuesta pendiente de acuerdo, con evaluación como soporte y líneas complementarias. | Llevar una sugerencia concreta a la discusión del equipo. |
| 24 | Mostrar C1 0,72, C2 0,49 y C3 0,80, con el total de 99 preguntas identificado. Relacionar el potencial del control con los desafíos de construcción y consulta automáticas. | Cerrar la pregunta inicial incorporando los análisis posteriores. |

La figura de la lámina 18 proviene del notebook 41. Su lectura podría acompañarse con el
rótulo «proyección lineal formal» y con los supuestos de la estimación. Cualquier nueva
exportación de la figura tiene su fuente en ese notebook. [Notebook 41](../../notebooks/41-jss-figuras-video-final.ipynb).

## Ensayo y revisión del equipo

El plan propuesto reserva 14:30 frente al máximo de 15 minutos de la pauta. El ensayo
permitirá comprobar el tiempo efectivo, las pausas, la lectura de los gráficos y los cambios
de presentador. Para la revisión visual conviene comprobar tamaños de texto, saltos de línea,
leyendas, notas y espacio de cámara en las 24 láminas.

Los criterios de contexto, bibliografía, metodología, modelado, resultados, ética y
comunicación están vinculados en la tabla de cobertura del guion. La revisión del equipo
permitirá decidir qué precisiones incorporar a la versión que se grabe y cómo ajustar la
propuesta de continuidad.
