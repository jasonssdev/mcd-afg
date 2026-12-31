# Guion — Presentación final de AFG III: compilar o recuperar, del problema a las conclusiones

| | |
|---|---|
| **Entrega** | Presentación final de AFG III (MDS 3070, Actividad Final de Graduación III), en video, con entrega el 2027-01-04 y evaluación entre equipos el 2027-01-11 |
| **Fecha de envío** | Pendiente |
| **Estado** | Para revisión del equipo |
| **Versión** | 1.1 |
| **Fecha** | 2026-12-31 |
| **Autores** | Jason Sepúlveda S. (jss), Germán Vega y Gustavo Martínez. Tutor: Jean Philipe Fuentes Bordagaray |
| **Construido desde** | `docs/avances/informes/03-jss-informe-final.md` v1.1 (fuente de la narrativa, de las 8 figuras y de las 12 tablas) · avances `03-jss-objetivos.md` v6.0 · `08-jss-metricas-y-criterio-de-exito.md` v9.0 · `10-jss-confiabilidad-de-la-referencia.md` v2.0 · `11-jss-resultados-experimento-a.md` v1.1 · `12-jss-resultados-experimento-b.md` v1.2 · `13-jss-conclusiones.md` v3.0 · `18-jss-extension-modelos-de-pago.md` v2.3 · `19-jss-sesgo-por-rol.md` v1.1 · `20-jss-sensibilidad-suficiencia.md` v2.1 · `21-jss-brecha-del-extractor.md` v1.3 · `27-jss-estado-del-arte.md` v1.0 a `30-jss-trabajo-futuro.md` v1.0 · pauta y rúbrica de la presentación final (`docs/avances/24` a `26`) · guion de AFG II `08-jss-guion-video-afg2-semana8.md` v1.3 (formato y calibración) |
| **Duración objetivo** | 16:00 (máximo del curso: 18:00; margen de 2:00 para pausas, transiciones y el ensayo) |
| **Formato** | Tres presentadores en cinco bloques consecutivos, en este orden: Jason, Germán, Gustavo, Germán, Jason. El plan de láminas sirve de referencia para construir las diapositivas de apoyo, que se hacen fuera del repositorio |
| **Extensión hablada** | 2.325 palabras, repartidas en 519 + 501 + 629 + 299 + 377. A 145 palabras por minuto, el mismo ritmo calibrado del guion de AFG II (`08-jss-guion-video-afg2-semana8.md`), son 16:02. Las pausas y la lectura de los gráficos quedan dentro de los 1:58 que restan al máximo de 18:00 |

> **Por qué existe este documento.** El equipo docente evalúa solo el video, así que todo lo que pide la rúbrica tiene que verse y oírse en él. El guion sigue el arco del informe final v1.1: problema y motivación, objetivos e hipótesis, estado del arte y brecha, datos y partición, ciclo de vida y diseño de las condiciones C0 a C3, resultados formales y, aparte, las extensiones posteriores, discusión y aplicabilidad, ética, conclusiones uno a uno con los objetivos, y trabajo futuro. El resultado principal es negativo y se muestra como resultado. No se simplifica en exceso: las técnicas, las métricas y las reglas de decisión se nombran en voz o en pantalla (RAG, kappa de Cohen, IC 95 %, contraste preregistrado D16, precision, recall y F1 con el umbral τ, juez verificado por personas). Ninguna cifra se calcula aquí: todas salen del informe o de los avances. Se dicen solo agregados e identificadores, nunca texto de decisiones, transcripciones, preguntas ni respuestas ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial: guion de 16:00 de la presentación final de AFG III, con plan de láminas, reparto de tiempos por presentador, cobertura de la rúbrica y trazabilidad de las láminas al informe. | Presentación final de AFG III, con entrega el 2027-01-04. Las láminas se construyen después, desde este guion. |
| 1.1 | 2026-12-31 | Se enuncia el objetivo general en la sección 2 y en la lámina 3, con el texto de la sección 2.2 del informe; el segmento pasa de 124 a 154 palabras y los tiempos acumulados se recalculan (total 16:02). | Revisión del equipo: el guion mencionaba el objetivo general sin decirlo, y la conclusión de la lámina 18 responde a él. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

## Qué pide el curso

Objetivo de la entrega: presentar el proyecto completo con resultados finales y completos, no parciales, con el problema contextualizado y un recorrido ejecutivo hacia lo técnico. Duración máxima: 18 minutos por equipo; exceder ese máximo tiene una penalización anunciada de 10 puntos ([avance 24](../avances/24-gm-afg3-lineamientos-entregas.md) y [25](../avances/25-gm-afg3-rubricas-y-orientaciones.md)). El equipo apunta a 16:00 para dejar 2:00 de margen. La rúbrica tiene seis dimensiones de 0 a 3 puntos; la sección «Cobertura de la rúbrica» indica qué láminas cubren cada una. La participación de los tres integrantes es altamente deseable, porque hay un solo video.

## Reparto de tiempos

| Bloque | Persona | Láminas | Palabras | Tiempo previsto | Mensaje central |
|---|---|---|---|---|---|
| 1 | Jason | 1 a 4 | 519 | 0:00 – 3:35 (3:35) | Problema, objetivos, hipótesis y estado del arte |
| 2 | Germán | 5 a 8 | 501 | 3:35 – 7:02 (3:27) | Datos, referencia humana, diseño C0–C3, modelos y métricas |
| 3 | Gustavo | 9 a 14 | 629 | 7:02 – 11:22 (4:20) | Resultados formales y extensiones, con su incertidumbre |
| 4 | Germán | 15 a 16 | 299 | 11:22 – 13:26 (2:04) | Discusión, limitaciones y aplicabilidad |
| 5 | Jason | 17 a 19 | 377 | 13:26 – 16:02 (2:36) | Ética, conclusiones, trabajo futuro y cierre |
| | | | **2325** | **0:00 – 16:02** | |

| Persona | Palabras | Minutos |
|---|---|---|
| Jason | 866 | 5:58 |
| Germán | 800 | 5:31 |
| Gustavo | 629 | 4:20 |

El conteo corresponde al texto hablado (sin las fichas de lámina ni los títulos), con las cifras decimales y los porcentajes contados como una palabra. Cada segmento lleva su tiempo acumulado a 145 palabras por minuto. El reparto sigue el esquema del guion de AFG II (Jason abre y cierra; Germán y Gustavo presentan los bloques intermedios) y queda aproximadamente parejo por sección: Jason presenta el problema, el estado del arte, la ética y el cierre; Germán, los datos, el diseño y la discusión; Gustavo, los resultados.

## Notas de grabación

- El texto está escrito para decirse, no para leerse. Frases cortas, una idea por oración.
- En el texto hablado cada presentador dice «yo» y «nosotros»: es la excepción a la regla impersonal del repositorio, que sigue valiendo para las partes escritas de este documento.
- Cada bloque abre nombrando a quien habla y cierra pasando el turno. La lámina 1 muestra los nombres completos y el tutor.
- Los nombres de técnicas y métricas se dicen en inglés tal como son y no se traducen: RAG, *bootstrap*, *embeddings*, *precision*, *recall* y F1. τ se dice «tau». El kappa de Cohen se explica en voz en la primera mención (acuerdo descontando el azar); ya no se explica lo elemental.
- Las fichas que empiezan con ▶ no se dicen: marcan el momento en que cambia la lámina, con su título (la conclusión), la figura o tabla que muestra y el texto mínimo en pantalla. Cada ficha indica qué figura o tabla del informe v1.1 muestra la lámina.
- **Marco de cámara.** Todas las láminas reservan a la derecha un recuadro 16:9 para la cámara de quien habla; el contenido va en la zona izquierda y se mantiene compacto. Las figuras se escalan a esa zona y se comprueba que sus rótulos se lean al tamaño del video. Las tablas largas del informe (7, 9, 10 y 12) se muestran abreviadas, con las columnas que se comentan en voz.
- **Colores fijos por condición** en todas las láminas: C0 gris, C1 azul, C2 naranja y C3 verde.
- Las figuras son las 8 del informe v1.1, en `docs/entregables/figuras/`: `informe-ciclo-de-vida.png`, `eda-decisiones-por-rol.png`, `informe-acuerdo-oe1.png`, `informe-correccion-por-estrato.png`, `informe-diferencias-pareadas.png`, `informe-causas-error.png`, `informe-recall-necesario.png` e `informe-sesgo-por-rol.png`.
- Las láminas de cifras muestran cada métrica una sola vez. Los intervalos van en pantalla aunque no siempre se digan.
- Cronometrar un ensayo completo antes de grabar. Si pasa de 16:00, aplicar la lista de recortes de más abajo, en orden, y volver a cronometrar.
- Las mediciones formales cubren 11 series de evaluación con un modelo local y tres repeticiones; las extensiones son descriptivas y posteriores al uso de esas series, y así se dice en voz y en pantalla.

---

## Bloque 1 — Jason (0:00 – 3:35)

### Sección 1 — El problema y su relevancia (0:00 – 1:30)

> **▶ Lámina 1 — se muestra al empezar este segmento (0:00 – 0:42; 102 palabras).**
>
> Título (conclusión): «Compilar o recuperar (título del proyecto)». Título: «Compilar o recuperar: una medición controlada del valor de una base persistente de decisiones frente a un RAG convencional». Muestra solo texto, sin figura ni tabla del informe. En pantalla: nombres completos, MDS 3070 · Actividad Final de Graduación III · Pontificia Universidad Católica de Chile · Tutor: Jean Philipe Fuentes Bordagaray. Abajo, la pregunta: «¿Conviene compilar las decisiones en una base persistente o basta con buscar en las transcripciones?».

Hola, soy **Jason**. Junto a Germán Vega y Gustavo Martínez presentamos el informe final de nuestra Actividad Final de Graduación III, con la guía de nuestro tutor, Jean Philipe Fuentes. Nuestra pregunta es si conviene compilar las decisiones de un equipo en una base persistente que registre cómo cambian, o si basta con buscar en las transcripciones mediante RAG. La respondemos con una medición controlada, y con un resultado que, en parte, es negativo. Recorreremos el problema, el estado del arte, los datos y el diseño, los resultados formales y las extensiones, y cerraremos con la discusión, la ética y las conclusiones.

> **▶ Lámina 2 — se muestra al empezar este segmento (0:42 – 1:30; 115 palabras).**
>
> Título (conclusión): «Una decisión no está en un solo lugar, y su cambio no queda escrito». Muestra un diagrama de apoyo, sin cifras (no corresponde a una figura ni a una tabla del informe): serie de cuatro reuniones; una decisión repartida en varios turnos y su revisión en una reunión posterior, unidas por una flecha punteada con el rótulo «no está escrita en ninguna transcripción». Pie: «Corpus AMI · público».

Las organizaciones deciden en reuniones, y casi todas se transcriben. Pero una transcripción conserva lo dicho, no lo decidido. Una decisión se reparte entre varios turnos de conversación y, cuando se revisa en una reunión posterior, el cambio no queda escrito en ninguna transcripción. Quien necesita saber qué se acordó, y qué quedó sin efecto, debe releer las series completas. Hay además un riesgo concreto: en nuestros datos, un resumen oficial contradice a su propia transcripción en una decisión de diseño. Quien consulta solo el resumen recibe una respuesta segura, bien redactada y falsa. Es un problema de ciencia de datos porque exige extraer información estructurada desde texto conversacional y medirla contra una referencia confiable.

### Sección 2 — Objetivos e hipótesis (1:30 – 2:34)

> **▶ Lámina 3 — se muestra al empezar este segmento (1:30 – 2:34; 154 palabras).**
>
> Título (conclusión): «Un objetivo general, cuatro específicos y una hipótesis principal, fijados antes de medir». Muestra arriba el objetivo general en una línea (sección 2.2 del informe) y debajo la tabla 1 del informe (objetivos específicos, qué se mide y criterio) en versión compacta de cuatro filas OE1 a OE4, más una línea con H1 a H4. Pie: «Un resultado contrario al esperado es igualmente publicable».

Antes de medir fijamos el objetivo general: diseñar, implementar y evaluar un método que extrae de las reuniones las decisiones y su evolución, con modelos locales, para cuantificar por separado tres cosas: cuánto aporta la base compilada frente a un RAG, cuánto cuestan los errores de su extracción y en qué condiciones el resultado neto supera al RAG. Se concreta en cuatro objetivos específicos. OE1: una referencia humana, con confiabilidad medida mediante kappa de Cohen. OE2: cuánto de esa referencia encuentra la máquina, con precision, recall y F1. OE3: comparar cuatro condiciones al responder preguntas. OE4: atribuir cada error a su etapa de origen. La hipótesis principal, H1, dice que la base compilada supera al RAG en preguntas de evolución. H2 a H4 tratan de la brecha entre base humana y automática, de la dirección de las relaciones y de las respuestas desactualizadas. Un resultado contrario es igualmente publicable: el aporte es la medición.

### Sección 3 — Estado del arte y brecha (2:34 – 3:35)

> **▶ Lámina 4 — se muestra al empezar este segmento (2:34 – 3:35; 148 palabras).**
>
> Título (conclusión): «Cada pieza tiene antecedentes; falta la medición controlada». Muestra la tabla 2 del informe (comparación de enfoques) abreviada a cuatro filas: detección de decisiones en AMI, RAG, índices estructurados (GraphRAG, LightRAG) y «LLM Wiki» y OKF, con las columnas «qué deja abierto» y «relación con este trabajo». Pie: «AMI: 288 decisiones, 0 enlaces».

En detección de decisiones sobre AMI, Hsueh y Moore y Fernández y colegas muestran que la tarea es tratable, pero el acuerdo entre sus criterios fue peor que el azar, con kappa negativo, y no enlazan decisiones entre reuniones. Murray y colegas proponen una auditoría humana de la historia de una decisión, sin datos reutilizables. El RAG de Lewis y colegas es nuestra condición de comparación. GraphRAG, de Edge y colegas, y LightRAG, de Guo y colegas, compilan un índice antes de consultar, pero comparan sistemas completos y no separan el valor de la estructura del de quien la construye. Como motivación, el patrón LLM Wiki de Karpathy y el formato OKF de Google Cloud, un borrador v0.1, proponen mantener una base compilada, sin revisión por pares ni evaluación empírica. La brecha: AMI dejó una capa de enlaces con 288 decisiones y cero enlaces. No afirmamos novedad absoluta.

---

## Bloque 2 — Germán (3:35 – 7:02)

### Sección 4 — Datos, partición y referencia humana (3:35 – 5:15)

> **▶ Lámina 5 — se muestra al empezar este segmento (3:35 – 4:23; 117 palabras).**
>
> Título (conclusión): «14 series, una referencia humana y una partición fijada antes de evaluar». Muestra la figura 1 del informe (`informe-ciclo-de-vida.png`, ciclo de vida del estudio) y, a su lado, la tabla 3 (partición: 3 series de desarrollo y 11 de evaluación). Pie: «AMI · CC BY 4.0 · solo se publican identificadores y cifras agregadas».

Gracias, Jason. Soy **Germán**. Los datos son el corpus público AMI, con licencia CC BY 4.0 verificada en la página oficial y participantes anonimizados. La unidad de análisis es la serie: cuatro personas con roles asignados que diseñan un control remoto en cuatro reuniones consecutivas. Seleccionamos 14 series, 56 reuniones, y tras el etiquetado humano la referencia tiene 358 decisiones y 46 relaciones. La partición no es de entrenamiento y prueba, porque no se entrena nada: 3 series de desarrollo, con 80 decisiones, donde se ajusta y se congela la configuración, y 11 de evaluación, con 278 decisiones, donde se reporta. Por el ADR 0005, de la evaluación solo se publican identificadores y cifras agregadas, nunca texto.

> **▶ Lámina 6 — se muestra al empezar este segmento (4:23 – 5:15; 126 palabras).**
>
> Título (conclusión): «El jefe de proyecto respalda casi la mitad de las decisiones». Muestra la figura 2 del informe (`eda-decisiones-por-rol.png`): porcentaje de actos de diálogo que respaldan decisiones, por rol, y porcentaje atribuido al PM en cada sitio. Texto: «77 variables · 3 con celdas vacías · sin imputación».

Antes de modelar revisamos la calidad de los datos. Solo tres de 77 variables tienen celdas vacías y no imputamos nada: estimar la evidencia de una decisión fabricaría un respaldo inexistente. Una serie completa ocupa entre 1,6 y 2,8 veces la ventana de contexto del generador, así que hay que recuperar contexto. La figura 2 muestra un sesgo de la fuente: el jefe de proyecto respalda el 47,0 % de los actos, casi el doble de un reparto uniforme. Por eso medimos después la amplificación por rol. La referencia la construyen personas, nunca un modelo, con etiqueta cerrada y evidencia obligatoria. Un filtro léxico redujo 3.071 pares a 92 para anotar, con un recall estimado de 0,407, y por eso declaramos incompleta la referencia de relaciones.

### Sección 5 — Diseño: condiciones, modelos y métricas (5:15 – 7:02)

> **▶ Lámina 7 — se muestra al empezar este segmento (5:15 – 6:07; 125 palabras).**
>
> Título (conclusión): «Cuatro condiciones con el mismo generador: C3 aísla el contenido de la base». Muestra la tabla 4 del informe (condiciones C0 a C3), con los colores fijos: C0 gris, C1 azul, C2 naranja, C3 verde. Pie: «El mismo generador y las mismas preguntas en las cuatro condiciones».

El proyecto no entrena ningún modelo: evalúa el procedimiento completo con que cada condición responde. C0 responde sin contexto y es el piso. C1 es el RAG, la línea base: recupera hasta cinco fragmentos de la transcripción con búsqueda híbrida, ajustada en desarrollo sobre 32 configuraciones. C2 es la propuesta: la base compilada por la máquina con OpenKOS, que verifica si el contexto alcanza antes de responder. C3 es un control: aplica la misma consulta de C2 a una copia de su base en que las decisiones y sus enlaces son los de la referencia humana. Comparar C1 con C2 es comparar sistemas completos; comparar C2 con C3 mide el efecto conjunto de las decisiones y los enlaces. C3 es un control, no un techo.

> **▶ Lámina 8 — se muestra al empezar este segmento (6:07 – 7:02; 133 palabras).**
>
> Título (conclusión): «Métricas y regla de decisión, fijadas antes de correr». Muestra la tabla 5 del informe (modelos por rol) en cinco filas, y una columna con las métricas: precision, recall y F1 con τ; corrección por estrato; kappa de Cohen. Recuadro D16: «C2 − C1 en evolución, IC 95 % por *bootstrap* entero sobre 0».

Los modelos corren localmente con Ollama. Qwen3 8B genera las respuestas y extrae; BGE-M3 produce los embeddings; Gemma 4 verifica la suficiencia en C2 y C3; y gpt-oss 20B es el juez, de otra familia que el generador para limitar la autopreferencia, con kappa de 0,951 sobre 42 respuestas de calibración. La extracción se mide con precision, recall y F1, alineando decisiones por similitud coseno de embeddings con un umbral tau de 0,70; esa regla coincidió 0,825 con una revisión manual de 100 pares. La respuesta se mide como corrección calificada por el juez, y una persona verificó a ciegas 240 respuestas. El contraste preregistrado, D16, es la diferencia de corrección entre C2 y C1 en evolución, con intervalo bootstrap de 95 %: se respalda solo si el intervalo queda entero sobre cero.

---

## Bloque 3 — Gustavo (7:02 – 11:22)

### Sección 6 — Resultados formales (7:02 – 10:36)

> **▶ Lámina 9 — se muestra al empezar este segmento (7:02 – 7:45; 103 palabras).**
>
> Título (conclusión): «La referencia es sólida donde se midió: kappa 0,783 en existencia, 0,554 en tipo». Muestra la figura 3 del informe (`informe-acuerdo-oe1.png`): kappa de Cohen y acuerdo simple por pregunta de anotación (existencia, tipo y dirección). Pie: «7 de 11 series de evaluación con un solo anotador».

Gracias, Germán. Soy **Gustavo**. Empiezo por OE1. En las 4 series de evaluación con doble anotación, el kappa de Cohen fue 0,783 para la existencia de un enlace, sobre 37 pares, y 0,554 para su tipo, sobre 18 pares: acuerdo sustancial y moderado en la escala de Landis y Koch. La dirección no tiene kappa, porque ambas personas marcaron siempre la misma. La dificultad humana está en la frontera entre tipos, no en detectar el vínculo. Por eso la referencia es sólida en lo que se midió. Un límite que declaramos: 7 de las 11 series de evaluación las anotó una sola persona.

> **▶ Lámina 10 — se muestra al empezar este segmento (7:45 – 8:33; 117 palabras).**
>
> Título (conclusión): «La extracción encuentra 3 de cada 10 decisiones». Muestra la tabla 6 del informe (precision, recall y F1 según el umbral τ, con IC 95 %), con la fila de τ = 0,70 destacada. Texto: «Relaciones: 11 de 111 de punta a punta · 11 de 24 con ambos extremos». Pie: «Concordancia de la regla de alineación: 0,825 (criterio 0,80)».

En OE2, con tau de 0,70 sobre 33 corridas completas, la máquina encuentra 0,308 de las decisiones de la referencia, con precision de 0,149 y F1 de 0,201, con intervalo de 95 % de 0,161 a 0,240. Supera el piso del azar, un control nulo que cubre el 13,8 %, y es estable entre repeticiones. Con tau de 0,75 y 0,80, el F1 baja a 0,134 y 0,068. La precision baja no significa que la máquina invente: puede ser una decisión real que las personas no registraron. En relaciones, un enlace solo puede hallarse si se hallaron sus dos decisiones: de punta a punta son 11 de 111 ocasiones, y 11 de 24 cuando ambas estaban disponibles.

> **▶ Lámina 11 — se muestra al empezar este segmento (8:33 – 9:13; 96 palabras).**
>
> Título (conclusión): «La búsqueda de texto responde mejor que la base automática». Muestra la tabla 7 del informe (corrección por condición y estrato, con n por estrato) y, debajo, la figura 4 (`informe-correccion-por-estrato.png`) con intervalos de 95 %. Pie: «En el estrato sin respuesta, lo correcto es abstenerse».

En OE3 respondimos 99 preguntas en cuatro estratos: hecho puntual, estado vigente, evolución y sin respuesta, cada una con tres repeticiones. La corrección total fue 0,16 en C0, 0,72 en C1, 0,49 en C2 y 0,80 en C3. En evolución, C1 acierta 0,54 y C2, 0,17. En el estrato sin respuesta lo correcto es abstenerse, así que ese 1,00 de C2 y C3 no mide capacidad de responder. Parte de la brecha de C2 es abstención: se abstiene en 36 %, 51 % y 71 % de sus respuestas en hechos puntuales, estado vigente y evolución.

> **▶ Lámina 12 — se muestra al empezar este segmento (9:13 – 10:00; 114 palabras).**
>
> Título (conclusión): «El criterio principal no se respalda, y con dirección contraria». Muestra la figura 5 del informe (`informe-diferencias-pareadas.png`): diferencias pareadas C2 − C1 y C3 − C2 por estrato, con el rombo del contraste D16. A la derecha, la tabla 8 (veredicto de cada hipótesis) abreviada. Texto: «D16: −0,38 [−0,61; −0,14]».

El contraste preregistrado, D16, da una diferencia de menos 0,38, con intervalo de 95 % de menos 0,61 a menos 0,14: queda entero bajo cero. La dirección es contraria a la esperada, y H1 no se respalda para C2. Ocurre lo mismo en hechos puntuales, con menos 0,29, y en el total, con menos 0,23. H2 es no concluyente, con una diferencia de 0,25 e intervalo de menos 0,04 a 0,54. H3 también: 0 de 11 enlaces con la dirección equivocada y 5 con el tipo equivocado. Y H4 no es evaluable, porque ni el juez ni las personas marcaron una respuesta desactualizada en 42 ítems. Reportamos este resultado como negativo, no como inconcluso.

> **▶ Lámina 13 — se muestra al empezar este segmento (10:00 – 10:36; 87 palabras).**
>
> Título (conclusión): «Casi la mitad de los errores nace al extraer, y consultar la base es más lento». Muestra la figura 6 del informe (`informe-causas-error.png`): etapa de origen de las 43 respuestas incorrectas de C2 en hechos puntuales. Texto: «Tiempo por consulta · C1 5,7 s · C2 15,3 s». Pie: «Equipo con chip Apple M4 Pro, 48 GB».

En OE4, de 43 respuestas incorrectas de C2 en hechos puntuales, 21 se atribuyen a la extracción, 11 a la recuperación y 11 a la síntesis: el dato se pierde sobre todo al extraer, pero no solo allí. En costo, una consulta a C2 tarda 15,3 segundos frente a 5,7 de C1, unas 2,7 veces, y compilar la base de una repetición llevó 3,9 horas. El diseño suponía que la inversión se recuperaría con las consultas. No ocurrió: el punto de equilibrio no existe en este montaje.

### Sección 7 — Extensiones posteriores (10:36 – 11:22)

> **▶ Lámina 14 — se muestra al empezar este segmento (10:36 – 11:22; 112 palabras).**
>
> Título (conclusión): «Extractores de pago mejoran el recall, pero no demuestran ventaja de la base». Muestra la tabla 9 del informe (extracción con seis modelos de pago, resumida a recall, F1 y veredicto) y la figura 7 (`informe-recall-necesario.png`): recall de cada extractor frente al recall necesario. Pie: «Extensión descriptiva: se hizo con series ya conocidas y no cambia ningún veredicto».

Después de conocer estas cifras hicimos extensiones descriptivas, que no cambian ningún veredicto. Con seis modelos de pago como extractores, cuatro mejoran la extracción según la regla fijada de antemano, y el mejor recall llega a 0,71, frente a 0,31 de la corrida formal. El costo total, con pilotos, fue USD 70,93. Al repetir el Experimento B con cada extractor, ninguno demuestra que C2 supere a C1 en la infraestructura actual, que acierta 0,43; las medias de C2 van de 0,17 a 0,38. Una proyección lineal de dos puntos, figura 7, estima que haría falta un recall de 0,79, con intervalo de 0,52 a 0,96. Es un escenario optimista, no una predicción.

---

## Bloque 4 — Germán (11:22 – 13:26)

### Sección 8 — Discusión y aplicabilidad (11:22 – 13:26)

> **▶ Lámina 15 — se muestra al empezar este segmento (11:22 – 12:25; 151 palabras).**
>
> Título (conclusión): «El eslabón débil es la extracción, aunque no el único». Muestra la tabla 12 del informe (lectura conjunta del montaje formal y de las extensiones) y, a la derecha, la tabla 11 (efecto de apagar el chequeo de suficiencia, E1 a E3). Pie: «Veredictos no concluyentes: kappa del juez 0,500 en corrección (umbral 0,70)».

Gracias, Gustavo. Vuelvo yo, **Germán**, con la discusión. El eslabón débil es la extracción, aunque no el único: más de la mitad de los fallos nace en otras etapas, y el diseño de la extracción y la capacidad del modelo local están confundidos. El control C3 muestra que, con buenas decisiones, la corrección en evolución pasa de 0,17 a 0,71: el problema está en el contenido de la base y no en la consulta. Pero C3 no es un techo, y su comparación con C1 no se preregistró. Además, C2 se abstiene entre 53 % y 72 % en evolución, un indicio de que las etapas de consulta también limitan. En el chequeo de suficiencia, apagarlo sube la corrección de C2 en 18,0 puntos y las respuestas sin respaldo en 34,7. El kappa del juez frente a personas fue 0,500, bajo el umbral de 0,70, y el veredicto es no concluyente.

> **▶ Lámina 16 — se muestra al empezar este segmento (12:25 – 13:26; 148 palabras).**
>
> Título (conclusión): «Los resultados no respaldan reemplazar la búsqueda de texto; sí fijan condiciones». Lista de cuatro limitaciones a la izquierda y seis condiciones de aplicabilidad a la derecha, según las secciones 6.4 y 6.5 del informe (sin figura ni tabla). Pie: «Condiciones derivadas, no probadas en este estudio».

Las limitaciones son claras. El juez es más estricto con C0 y no es confiable para la evidencia, kappa de 0,438. Además, un corpus de reuniones actuadas, en un idioma y un dominio; un modelo local pequeño y una corrida por experimento; 99 preguntas, con apenas 24 en evolución y por eso intervalos anchos; y 7 de 11 series con un solo anotador. Los resultados no respaldan reemplazar la búsqueda de texto por una base automática con un modelo local pequeño. Derivamos condiciones, no probadas, para considerar el enfoque: la calidad de lo capturado, con personas que confirmen las decisiones; preguntas sobre cómo cambió una decisión, porque en hechos puntuales C3 y C1 empatan en 0,72; el costo y la latencia; la confidencialidad, porque los modelos de pago envían transcripciones a terceros; y una vía para corregir lo mal registrado. Eso es una hipótesis razonable, no un resultado.

---

## Bloque 5 — Jason (13:26 – 16:02)

### Sección 9 — Alcances éticos (13:26 – 14:26)

> **▶ Lámina 17 — se muestra al empezar este segmento (13:26 – 14:26; 146 palabras).**
>
> Título (conclusión): «La extracción pierde una proporción mayor de decisiones del diseñador de interfaz». Muestra la figura 8 del informe (`informe-sesgo-por-rol.png`): índice de amplificación por rol con su IC 95 %, con la referencia en 1. Texto de apoyo: PM 46,3 % → 53,9 % (1,16); UI 15,1 % → 6,5 % (0,43). Pie: «NIST AI RMF 1.0 · publicación solo agregada».

Gracias, Germán. Vuelvo yo con los alcances éticos, que tratamos en tres dilemas. Primero, quién desaparece del registro. La amplificación por rol divide la proporción de un rol entre lo recuperado por su proporción en la referencia; con 1, el sistema refleja la fuente. El jefe de proyecto pasa de 46,3 % a 53,9 %, un índice de 1,16, con intervalo de 1,02 a 1,30: moderado y frágil. El diseñador de interfaz pasa de 15,1 % a 6,5 %, un índice de 0,43, de 0,23 a 0,66: la lectura más firme. Segundo, errores persistentes: una base se escribe una vez y se lee muchas, por eso exigimos evidencia por decisión y contamos como falla una respuesta sin fuente. Tercero, confidencialidad: la ejecución local es un requisito, y enviar transcripciones a terceros solo fue aceptable porque el corpus es público. Seguimos el marco de riesgos del NIST.

### Sección 10 — Conclusiones (14:26 – 15:25)

> **▶ Lámina 18 — se muestra al empezar este segmento (14:26 – 15:25; 142 palabras).**
>
> Título (conclusión): «Conclusiones, una por objetivo». Muestra una tabla de cinco filas (objetivo general y OE1 a OE4) con la cifra clave de cada conclusión, tomada de la sección 7 del informe; sin figura nueva. Pie: «H1 no respaldada · H2 y H3 no concluyentes · H4 no evaluable».

Concluimos objetivo por objetivo. Objetivo general: con el modelo local pequeño usado, compilar las decisiones todavía no conviene frente a buscar en el texto, 0,49 frente a 0,72. OE1: una referencia de 14 series, 358 decisiones y 46 relaciones, con kappa de 0,783 y 0,554. OE2: la extracción encuentra 0,308 de las decisiones, con precision de 0,149. OE3: C1 supera a C2 en todos los estratos con respuesta, y la base con decisiones humanas llega a 0,80, lectura descriptiva. OE4: 21 de 43 errores nacen al extraer. H1 no se respalda, H2 y H3 son no concluyentes y H4 no es evaluable. La contribución es una referencia con enlaces tipados entre reuniones, un diseño que separa el valor de la estructura del costo de construirla, una atribución del error por etapa y la medición del punto de equilibrio, que aquí no existe.

### Sección 11 — Trabajo futuro y cierre (15:25 – 16:02)

> **▶ Lámina 19 — se muestra al empezar este segmento (15:25 – 16:02; 89 palabras).**
>
> Título (conclusión): «Próximos pasos y respuesta a la pregunta inicial». Muestra la lista de trabajo futuro en cuatro casillas numeradas, según la sección 9 del informe (sin figura ni tabla), y la pregunta de la lámina 1 con la respuesta. Pie: repositorio https://github.com/jasonssdev/mcd-afg.

El trabajo futuro, en orden de prioridad: una persona en el circuito, con la búsqueda de texto como respaldo, midiendo su esfuerzo; un juez capaz de evaluar H4 y la evidencia; doble anotación de las 7 series con un solo anotador; y un contraste preregistrado de la base con decisiones humanas frente al RAG, con el costo completo medido. Volviendo a la pregunta inicial: con un modelo local pequeño, la búsqueda de texto sigue siendo la opción más sólida; con buenas decisiones, la base promete. Gracias por su atención.

---

## Cobertura de la rúbrica

La rúbrica de la presentación final tiene seis dimensiones de 0 a 3 puntos (`vault/afg3/03-04-rubrica-presentacion-final.md` y su PDF). La tabla indica qué láminas cubren cada una y cómo se llega al nivel Excelente (3).

| Dimensión | Láminas | Qué se dice o se muestra para llegar a Excelente |
|---|---|---|
| Contextualización y presentación del problema | 1, 2 y 3 | Problema definido como tarea de ciencia de datos (extracción de información y evaluación comparativa de respuesta a preguntas); relevancia práctica con un ejemplo concreto (un resumen oficial que contradice su transcripción); datos concretos del corpus en la lámina 5; objetivos e hipótesis declarados antes de medir (lámina 3) |
| Estado del arte y trabajos relacionados | 4 | Tabla 2 abreviada: detección de decisiones en AMI, RAG, GraphRAG y LightRAG; LLM Wiki y OKF solo como motivación, con su estatus sin revisión por pares; la brecha (sistemas completos sin separar estructura y constructor; capa de enlaces de AMI con 0 enlaces) y la relación con el proyecto |
| Metodología | 5, 6, 7 y 8 (y 3) | Datos, licencia y partición (lámina 5), calidad de los datos y construcción de la referencia (6), condiciones C0 a C3 con su justificación (7), modelos por rol, métricas, umbral τ, regla preregistrada D16 y validación de la medición (8) |
| Resultados | 9 a 14 | OE1 a OE4 en orden, con figuras 3 a 7 y tablas 6 a 9 del informe, intervalos de 95 %, veredicto de cada hipótesis, costo y latencia; extensiones separadas de lo formal y marcadas como descriptivas (lámina 14); análisis detallado en la lámina 15 |
| Conclusiones | 15 a 19 | Discusión crítica y limitaciones (15, 16), aplicabilidad condicionada (16), alcances éticos con la figura 8 (17), conclusión uno a uno con el objetivo general, OE1 a OE4 y las hipótesis (18), trabajo futuro derivado de los resultados y respuesta a la pregunta inicial (19) |
| Calidad de audio y video | Todas | Una idea por lámina, título que enuncia la conclusión, figuras del informe legibles, colores fijos por condición, marco de cámara 16:9 reservado y texto compacto; duración de 16:00 con 2:00 de margen frente al máximo de 18:00; ensayo cronometrado antes de grabar |

## Lista de recortes

Si un ensayo pasa de 16:00, recortar en este orden y volver a cronometrar después de cada paso. Nunca se recortan los objetivos, las métricas y reglas de decisión, el veredicto de D16, el carácter descriptivo de las extensiones ni el bloque de ética.

| Orden | Qué se podría abreviar | Lámina | Apoyo que permanece en pantalla |
|---|---|---|---|
| 1 | El detalle de la calidad de los datos (variables con celdas vacías y ventana de contexto) | 6 | Figura 2 y su pie |
| 2 | El detalle de las relaciones de punta a punta (11 de 111 y 11 de 24) | 10 | Tabla 6 y la línea de relaciones |
| 3 | Los tiempos y el costo de compilar la base | 13 | Figura 6 y los tiempos por consulta |
| 4 | La enumeración de las condiciones de aplicabilidad | 16 | Lista de seis condiciones |
| 5 | Los extremos de los intervalos dichos en voz | 12, 14, 17 | Intervalos en pantalla |

## Plan de láminas

Esta tabla guía la construcción de la presentación y sus notas. Una idea por lámina, con el título que enuncia la conclusión, el mínimo de texto y el marco de cámara a la derecha. La columna de fuente indica dónde está la cifra o la figura en el informe final v1.1 (`docs/avances/informes/03-jss-informe-final.md`).

| N.º | Título (conclusión) | Visual (figura o tabla del informe) | Presenta | Tiempo | Palabras | Fuente en el informe |
|---|---|---|---|---|---|---|
| 1 | Compilar o recuperar (título del proyecto) | Texto: título, nombres y pregunta | Jason | 0:00 – 0:42 | 102 | Portada; resumen |
| 2 | Una decisión no está en un solo lugar, y su cambio no queda escrito | Diagrama de apoyo, sin cifras | Jason | 0:42 – 1:30 | 115 | §1 (introducción) |
| 3 | Un objetivo general, cuatro específicos y una hipótesis principal, fijados antes de medir | Objetivo general, tabla 1 (4 filas) e hipótesis | Jason | 1:30 – 2:34 | 154 | §2.2 y §2.3, tabla 1 |
| 4 | Cada pieza tiene antecedentes; falta la medición controlada | Tabla 2 abreviada | Jason | 2:34 – 3:35 | 148 | §3.1 a §3.8, tabla 2 |
| 5 | 14 series, una referencia humana y una partición fijada antes de evaluar | Figura 1 y tabla 3 | Germán | 3:35 – 4:23 | 117 | §4.1, figura 1, tabla 3 |
| 6 | El jefe de proyecto respalda casi la mitad de las decisiones | Figura 2 | Germán | 4:23 – 5:15 | 126 | §4.2, §4.3, figura 2 |
| 7 | Cuatro condiciones con el mismo generador: C3 aísla el contenido de la base | Tabla 4 | Germán | 5:15 – 6:07 | 125 | §4.4, tabla 4 |
| 8 | Métricas y regla de decisión, fijadas antes de correr | Tabla 5 y recuadro D16 | Germán | 6:07 – 7:02 | 133 | §4.4 tabla 5, §4.5, §4.6 |
| 9 | La referencia es sólida donde se midió: kappa 0,783 en existencia, 0,554 en tipo | Figura 3 | Gustavo | 7:02 – 7:45 | 103 | §5.2, figura 3 |
| 10 | La extracción encuentra 3 de cada 10 decisiones | Tabla 6 | Gustavo | 7:45 – 8:33 | 117 | §5.3, tabla 6 |
| 11 | La búsqueda de texto responde mejor que la base automática | Tabla 7 y figura 4 | Gustavo | 8:33 – 9:13 | 96 | §5.4, tabla 7, figura 4 |
| 12 | El criterio principal no se respalda, y con dirección contraria | Figura 5 y tabla 8 | Gustavo | 9:13 – 10:00 | 114 | §5.4 y §5.7, figura 5, tabla 8 |
| 13 | Casi la mitad de los errores nace al extraer, y consultar la base es más lento | Figura 6 | Gustavo | 10:00 – 10:36 | 87 | §5.5, §5.6, figura 6 |
| 14 | Extractores de pago mejoran el recall, pero no demuestran ventaja de la base | Tabla 9 y figura 7 | Gustavo | 10:36 – 11:22 | 112 | §5.8, tablas 9 y 10, figura 7 |
| 15 | El eslabón débil es la extracción, aunque no el único | Tablas 12 y 11 | Germán | 11:22 – 12:25 | 151 | §5.8 tabla 11, §6.1, §6.2, tabla 12 |
| 16 | Los resultados no respaldan reemplazar la búsqueda de texto; sí fijan condiciones | Limitaciones y condiciones (§6.4 y §6.5) | Germán | 12:25 – 13:26 | 148 | §6.4, §6.5 |
| 17 | La extracción pierde una proporción mayor de decisiones del diseñador de interfaz | Figura 8 | Jason | 13:26 – 14:26 | 146 | §5.8 y §8, figura 8 |
| 18 | Conclusiones, una por objetivo | Tabla de conclusiones (§7) | Jason | 14:26 – 15:25 | 142 | §7 |
| 19 | Próximos pasos y respuesta a la pregunta inicial | Trabajo futuro (§9) y pregunta inicial | Jason | 15:25 – 16:02 | 89 | §9 |

## Trazabilidad

Cada cifra dicha en cámara o escrita en una ficha de lámina aparece en el informe final v1.1 o en los avances que lo respaldan (columna «Fuente en el informe» del plan de láminas). Las cifras de la extensión con modelos de pago salen del avance 18 (tablas 9 y 10 del informe); la proyección lineal, del avance 21; el chequeo de suficiencia, del avance 20; y el sesgo por rol, del avance 19. Ninguna cifra se calcula en este documento. Los números de lámina, los tiempos y los conteos de palabras son propios del guion.

