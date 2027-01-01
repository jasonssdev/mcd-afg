# Guion — Presentación final de AFG III: compilar o recuperar, del problema a las conclusiones

| | |
|---|---|
| **Entrega** | Presentación final de AFG III (MDS 3070, Actividad Final de Graduación III), en video, con entrega el 2027-01-04 y evaluación entre equipos el 2027-01-11 |
| **Fecha de envío** | Pendiente |
| **Estado** | Acordado por el equipo; pendiente de ensayo |
| **Versión** | 1.3 |
| **Fecha** | 2026-12-31 |
| **Autores** | Jason Sepúlveda S. (jss), Germán Vega y Gustavo Martínez. Tutor: Jean Philipe Fuentes Bordagaray |
| **Construido desde** | `docs/avances/informes/03-jss-informe-final.md` v1.2 (fuente de la narrativa, de las 8 figuras y de las 12 tablas) · avances `03-jss-objetivos.md` v6.0 · `08-jss-metricas-y-criterio-de-exito.md` v9.0 · `10-jss-confiabilidad-de-la-referencia.md` v2.0 · `11-jss-resultados-experimento-a.md` v1.1 · `12-jss-resultados-experimento-b.md` v1.2 · `13-jss-conclusiones.md` v3.0 · `18-jss-extension-modelos-de-pago.md` v2.3 · `19-jss-sesgo-por-rol.md` v1.1 · `20-jss-sensibilidad-suficiencia.md` v2.1 · `21-jss-brecha-del-extractor.md` v1.3 · `27-jss-estado-del-arte.md` v1.0 a `30-jss-trabajo-futuro.md` v1.0 · pauta y rúbrica de la presentación final (`docs/avances/24` a `26`) · guion de AFG II `08-jss-guion-video-afg2-semana8.md` v1.3 (formato y calibración) |
| **Duración objetivo** | 16:00 (máximo del curso: 18:00; margen de 2:00 para pausas, transiciones y el ensayo) |
| **Formato** | Tres presentadores en cinco bloques consecutivos, en este orden: Jason, Germán, Gustavo, Germán, Jason. El plan de láminas sirve de referencia para construir las diapositivas de apoyo, que se hacen fuera del repositorio |
| **Extensión hablada** | 2367 palabras; 16:19 orientativos a 145 palabras por minuto, pendiente de ensayo |

> **Por qué existe este documento.** El equipo docente evalúa solo el video, así que todo lo que pide la rúbrica tiene que verse y oírse en él. El guion sigue los resultados y el arco del informe final v1.2, con las precisiones acordadas por el equipo: problema y motivación, objetivos e hipótesis, estado del arte y brecha, datos y partición, ciclo de vida y diseño de las condiciones C0 a C3, resultados formales y, aparte, las extensiones posteriores, discusión y aplicabilidad, ética, conclusiones uno a uno con los objetivos, y trabajo futuro. El resultado principal es negativo y se muestra como resultado. No se simplifica en exceso: las técnicas, las métricas y las reglas de decisión se nombran en voz o en pantalla (RAG, kappa de Cohen, IC 95 %, contraste preregistrado D16, precision, recall y F1 con el umbral τ, juez verificado por personas). Las cifras experimentales proceden del informe o de los avances. Solo se recalculan los tiempos editoriales para la grabación. Se dicen solo agregados e identificadores, nunca texto de decisiones, transcripciones, preguntas ni respuestas ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

> **Revisión integrada.** Las propuestas del equipo se integraron en el informe final v1.2, en este guion v1.3 y en la presentación revisada (guardada en la carpeta del equipo, fuera del repositorio). Se conserva la estructura de 19 láminas, el reparto entre integrantes, los objetivos, las cifras experimentales y los veredictos. El origen de los ajustes, su relación con la rúbrica y las referencias nuevas están en [10-gm-propuestas-guion-presentacion-afg3.md](10-gm-propuestas-guion-presentacion-afg3.md).

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial: guion de 16:00 de la presentación final de AFG III, con plan de láminas, reparto de tiempos por presentador, cobertura de la rúbrica y trazabilidad de las láminas al informe. | Presentación final de AFG III, con entrega el 2027-01-04. Las láminas se construyen después, desde este guion. |
| 1.1 | 2026-12-31 | Se enuncia el objetivo general en la sección 2 y en la lámina 3, con el texto de la sección 2.2 del informe; el segmento pasa de 124 a 154 palabras y los tiempos acumulados se recalculan (total 16:02). | Revisión del equipo: el guion mencionaba el objetivo general sin decirlo, y la conclusión de la lámina 18 responde a él. |
| 1.2 | 2026-12-31 | Propuesta de precisiones en el guion y sus fichas: alcance de los controles, validación formal del juez, interpretación y antecedentes recientes; se recalculan tiempos editoriales. Además: referencias incorporadas en el avance 04 v1.11; «motiva investigar» en la lámina 19, de modo que la captura validada siga siendo una hipótesis, como en el informe final; «fuga declarada» alineada con el informe. | Revisión conjunta de la propuesta existente frente a la rúbrica de AFG III. |
| 1.3 | 2026-12-31 | Estado acordado por el equipo; construido desde el informe final v1.2; la propuesta de revisión pasa a «revisión integrada»; la leyenda de la lámina 17 usa «no se detecta diferencia respecto de la referencia». Sin cambios en el texto hablado ni en los tiempos. | Integración de las propuestas del equipo en el informe, el guion y la presentación revisada. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

## Qué pide el curso

Objetivo de la entrega: presentar el proyecto completo con resultados finales y completos, no parciales, con el problema contextualizado y un recorrido ejecutivo hacia lo técnico. Duración máxima: 18 minutos por equipo; exceder ese máximo tiene una penalización anunciada de 10 puntos ([avance 24](../avances/24-gm-afg3-lineamientos-entregas.md) y [25](../avances/25-gm-afg3-rubricas-y-orientaciones.md)). El equipo apunta a 16:00 para dejar 2:00 de margen. La rúbrica tiene seis dimensiones de 0 a 3 puntos; la sección «Cobertura de la rúbrica» indica qué láminas cubren cada una. La participación de los tres integrantes es altamente deseable, porque hay un solo video.

## Reparto de tiempos

| Bloque | Persona | Láminas | Palabras | Tiempo orientativo |
|---|---|---|---|---|
| 1 | Jason | 1 a 4 | 478 | 0:00 – 3:18 |
| 2 | Germán | 5 a 8 | 520 | 3:18 – 6:53 |
| 3 | Gustavo | 9 a 14 | 661 | 6:53 – 11:26 |
| 4 | Germán | 15 a 16 | 285 | 11:26 – 13:24 |
| 5 | Jason | 17 a 19 | 423 | 13:24 – 16:19 |
| Total | Tres integrantes | 1 a 19 | 2367 | 16:19 |

Estimación editorial a 145 palabras por minuto; se mantienen las personas y los bloques de Jason. Los números e intervalos pueden tomar más tiempo al decirse que al contarlos. Se propone ensayar apuntando a 16 minutos; el máximo oficial es 18. Estos conteos planifican la grabación y no son resultados experimentales.

## Notas de grabación

- El texto está escrito para decirse, no para leerse. Frases cortas, una idea por oración.
- En el texto hablado cada presentador dice «yo» y «nosotros»: es la excepción a la regla impersonal del repositorio, que sigue valiendo para las partes escritas de este documento.
- Cada bloque abre nombrando a quien habla y cierra pasando el turno. La lámina 1 muestra los nombres completos y el tutor.
- Los nombres de técnicas y métricas se dicen en inglés tal como son y no se traducen: RAG, *bootstrap*, *embeddings*, *precision*, *recall* y F1. τ se dice «tau». El kappa de Cohen se identifica en pantalla como acuerdo descontando el azar; se distingue calibración de validación formal.
- Las fichas que empiezan con ▶ no se dicen: marcan el momento en que cambia la lámina, con su título (la conclusión), la figura o tabla que muestra y el texto mínimo en pantalla. Cada ficha indica qué figura o tabla del informe v1.2 muestra la lámina.
- **Marco de cámara.** Todas las láminas reservan a la derecha un recuadro 16:9 para la cámara de quien habla; el contenido va en la zona izquierda y se mantiene compacto. Las figuras se escalan a esa zona y se comprueba que sus rótulos se lean al tamaño del video. Las tablas largas del informe (7, 9, 10 y 12) se muestran abreviadas, con las columnas que se comentan en voz.
- **Colores fijos por condición** en todas las láminas: C0 gris, C1 azul, C2 naranja y C3 verde.
- Las figuras son las 8 del informe v1.2, en `docs/entregables/figuras/`: `informe-ciclo-de-vida.png`, `eda-decisiones-por-rol.png`, `informe-acuerdo-oe1.png`, `informe-correccion-por-estrato.png`, `informe-diferencias-pareadas.png`, `informe-causas-error.png`, `informe-recall-necesario.png` e `informe-sesgo-por-rol.png`.
- Las láminas de cifras muestran cada métrica una sola vez. Los intervalos van en pantalla aunque no siempre se digan.
- Cronometrar un ensayo completo antes de grabar. Si pasa de 16:00, aplicar la lista de recortes de más abajo, en orden, y volver a cronometrar.
- Las mediciones formales cubren 11 series de evaluación con un modelo local y tres repeticiones; las extensiones son descriptivas y posteriores al uso de esas series, y así se dice en voz y en pantalla.

---

## Bloque 1 — Jason

### Sección 1 — El problema y su relevancia

> **▶ Lámina 1 — se muestra al empezar este segmento (0:00 – 0:35; 85 palabras).**
>
> Título (conclusión): «Compilar o recuperar (título del proyecto)». Título: «Compilar o recuperar: una medición controlada del valor de una base persistente de decisiones frente a un RAG convencional». Muestra solo texto, sin figura ni tabla del informe. En pantalla: nombres completos, MDS 3070 · Actividad Final de Graduación III · Pontificia Universidad Católica de Chile · Tutor: Jean Philipe Fuentes Bordagaray. Abajo, la pregunta: «¿Conviene compilar las decisiones en una base persistente o basta con buscar en las transcripciones?».

Hola, soy **Jason**. Junto a Germán Vega y Gustavo Martínez presentamos el informe final de nuestra Actividad Final de Graduación III, con la guía de nuestro tutor, Jean Philipe Fuentes. Nuestra pregunta es si conviene compilar las decisiones de un equipo en una base persistente que registre cómo cambian, o si basta con buscar en las transcripciones mediante RAG. La respondemos con una medición controlada, y con un resultado que, en parte, es negativo. Recorreremos el diseño, los resultados y su alcance, hasta las conclusiones.

> **▶ Lámina 2 — se muestra al empezar este segmento (0:35 – 1:25; 121 palabras).**
>
> Título (conclusión): «La evolución de una decisión exige relacionar evidencia entre reuniones». Muestra un diagrama de apoyo, sin cifras (no corresponde a una figura ni a una tabla del informe): serie de cuatro reuniones; una decisión repartida en varios turnos y su revisión en una reunión posterior, unidas por una flecha punteada con el rótulo «vínculo no representado de forma explícita». Pie: «Corpus AMI · público».

Las organizaciones deciden en reuniones. Cuando disponen de transcripciones, conservan lo dicho, pero no necesariamente un registro explícito de lo decidido. Una decisión se reparte entre varios turnos de conversación y, cuando se revisa en una reunión posterior, el vínculo entre ambas decisiones no queda necesariamente representado de forma explícita. Quien necesita saber qué se acordó, y qué quedó sin efecto, debe releer las series completas. Hay además un riesgo concreto: en nuestros datos, un resumen oficial contradice a su propia transcripción en una decisión de diseño. Quien consulta solo el resumen recibe una respuesta segura, bien redactada y falsa. Es un problema de ciencia de datos porque exige extraer información estructurada desde texto conversacional y medirla contra una referencia confiable.

### Sección 2 — Objetivos e hipótesis

> **▶ Lámina 3 — se muestra al empezar este segmento (1:25 – 2:29; 154 palabras).**
>
> Título (conclusión): «Un objetivo general, cuatro específicos y una hipótesis principal, fijados antes de medir». Muestra arriba el objetivo general en una línea (sección 2.2 del informe) y debajo la tabla 1 del informe (objetivos específicos, qué se mide y criterio) en versión compacta de cuatro filas OE1 a OE4, más una línea con H1 a H4. Pie: «Un resultado contrario al esperado es igualmente publicable».

Antes de medir fijamos el objetivo general: diseñar, implementar y evaluar un método que extrae de las reuniones las decisiones y su evolución, con modelos locales, para cuantificar por separado tres cosas: cuánto aporta la base compilada frente a un RAG, cuánto cuestan los errores de su extracción y en qué condiciones el resultado neto supera al RAG. Se concreta en cuatro objetivos específicos. OE1: una referencia humana, con confiabilidad medida mediante kappa de Cohen. OE2: cuánto de esa referencia encuentra la máquina, con precision, recall y F1. OE3: comparar cuatro condiciones al responder preguntas. OE4: atribuir cada error a su etapa de origen. La hipótesis principal, H1, dice que la base compilada supera al RAG en preguntas de evolución. H2 a H4 tratan de la brecha entre base humana y automática, de la dirección de las relaciones y de las respuestas desactualizadas. Un resultado contrario es igualmente publicable: el aporte es la medición.

### Sección 3 — Estado del arte y brecha

> **▶ Lámina 4 — se muestra al empezar este segmento (2:29 – 3:18; 118 palabras).**
>
> Título (conclusión): «Cada pieza tiene antecedentes; falta la medición controlada». Muestra la tabla 2 del informe (comparación de enfoques) abreviada a cuatro filas: detección de decisiones en AMI, RAG, índices estructurados (GraphRAG, LightRAG) y «LLM Wiki» y OKF, con las columnas «qué deja abierto» y «relación con este trabajo». Pie: «AMI: 288 decisiones, 0 enlaces».

Los antecedentes de detección de decisiones en AMI muestran criterios de anotación diferentes y no enlazan reuniones; la auditoría de Murray y colegas reconstruye su historia sin datos reutilizables. RAG es nuestra comparación. GraphRAG y LightRAG compilan índices, pero comparan sistemas completos. LLM Wiki y OKF motivan la base compilada; no son evidencia empírica revisada por pares. La capa original examinada de AMI contiene 288 decisiones y cero enlaces; no es nuestra referencia de 358 decisiones. Durante el proyecto aparecieron KITE, sobre memoria conversacional estructurada, y TMRL, sobre recuperación temporal. Actualizan los antecedentes, pero usan otras tareas y no cambian nuestro resultado. La brecha se acota a la comparación evaluada sobre decisiones de reuniones, sin afirmar novedad absoluta.

---

## Bloque 2 — Germán

### Sección 4 — Datos, partición y referencia humana

> **▶ Lámina 5 — se muestra al empezar este segmento (3:18 – 4:17; 143 palabras).**
>
> Título (conclusión): «14 series, una referencia humana y una partición fijada antes de evaluar». Muestra la figura 1 del informe (`informe-ciclo-de-vida.png`, ciclo de vida del estudio) y, a su lado, la tabla 3 (partición: 3 series de desarrollo y 11 de evaluación). Pie: «AMI · CC BY 4.0 · solo se publican identificadores y cifras agregadas».

Gracias, Jason. Soy **Germán**. Los datos son el corpus público AMI, con licencia CC BY 4.0 verificada en la página oficial y participantes anonimizados. La unidad de análisis es la serie: cuatro personas con roles asignados que diseñan un control remoto en cuatro reuniones consecutivas. Seleccionamos 14 series, 56 reuniones. Partimos de decisiones de los resúmenes, verificamos evidencia en las transcripciones y etiquetamos sus relaciones: resultan 358 decisiones y 46 relaciones. Evolución incluye refinar, revertir o reemplazar una decisión anterior. La partición no es de entrenamiento y prueba, porque no se entrena nada: 3 series de desarrollo, con 80 decisiones, donde se ajusta y se congela la configuración, y 11 de evaluación, con 278 decisiones, donde se reporta. Por el ADR 0005, de la evaluación solo se publican identificadores y cifras agregadas, nunca texto. El informe documenta una fuga declarada del aislamiento desarrollo/evaluación.

> **▶ Lámina 6 — se muestra al empezar este segmento (4:17 – 5:07; 120 palabras).**
>
> Título (conclusión): «El jefe de proyecto respalda casi la mitad de las decisiones». Muestra la figura 2 del informe (`eda-decisiones-por-rol.png`): porcentaje de actos de diálogo que respaldan decisiones, por rol, y porcentaje atribuido al PM en cada sitio. Texto: «77 variables · 3 con celdas vacías · sin imputación».

Antes de modelar revisamos la calidad de los datos. No imputamos evidencia faltante: fabricaríamos un respaldo inexistente; la revisión de calidad queda resumida en pantalla. Una serie completa ocupa entre 1,6 y 2,8 veces la ventana de contexto del generador, así que hay que recuperar contexto. La figura 2 muestra un sesgo de la fuente: el jefe de proyecto respalda el 47,0 % de los actos, casi el doble de un reparto uniforme. Por eso medimos después la amplificación por rol. La referencia la construyen personas, nunca un modelo, con etiqueta cerrada y evidencia obligatoria. Un filtro léxico redujo 3.071 pares a 92 para anotar, con un recall estimado de 0,407, y por eso declaramos incompleta la referencia de relaciones.

### Sección 5 — Diseño: condiciones, modelos y métricas

> **▶ Lámina 7 — se muestra al empezar este segmento (5:07 – 6:02; 134 palabras).**
>
> Título (conclusión): «Cuatro condiciones con el mismo generador: C3 sustituye decisiones y enlaces con la misma consulta». Muestra la tabla 4 del informe (condiciones C0 a C3), con los colores fijos: C0 gris, C1 azul, C2 naranja, C3 verde. Pie: «El mismo generador y las mismas preguntas en las cuatro condiciones».

El proyecto no entrena ningún modelo: evalúa el procedimiento completo con que cada condición responde. C0 responde sin contexto y es el piso. C1 es el RAG, la línea base: recupera hasta cinco fragmentos de la transcripción con búsqueda híbrida, ajustada en desarrollo sobre 32 configuraciones. C2 es la propuesta: la base compilada por la máquina con OpenKOS, que verifica si el contexto alcanza antes de responder. C3 es un control: aplica la misma consulta de C2 a una copia de su base en que las decisiones y sus enlaces son los de la referencia humana. Comparar C1 con C2 es comparar sistemas completos; comparar C2 con C3 mide el efecto conjunto de las decisiones y los enlaces. C3 es un control, no un techo: las preguntas proceden de la misma referencia que recibe.

> **▶ Lámina 8 — se muestra al empezar este segmento (6:02 – 6:53; 123 palabras).**
>
> Título (conclusión): «Métricas y regla de decisión, fijadas antes de correr». Muestra la tabla 5 del informe (modelos por rol) en cinco filas, y una columna con las métricas: precision, recall y F1 con τ; corrección por estrato; kappa de Cohen. Recuadro D16: «C2 − C1 en evolución, IC 95 % por *bootstrap* entero sobre 0».

Los modelos corren localmente con Ollama; sus roles se muestran en pantalla. El juez es de otra familia que el generador: obtuvo kappa de 0,951 en 42 respuestas de calibración y 0,807 en corrección sobre 240 respuestas verificadas a ciegas, superando el umbral de 0,70. La extracción se mide con precision, recall y F1, alineando decisiones por similitud coseno de embeddings con un umbral tau de 0,70; esa regla alcanzó una concordancia de 0,825 con la revisión manual de 100 pares. La respuesta se mide como corrección calificada por el juez. El contraste preregistrado, D16, es la diferencia de corrección entre C2 y C1 en evolución, con intervalo bootstrap pareado por pregunta de 95 %: se respalda solo si queda entero sobre cero.

---

## Bloque 3 — Gustavo

### Sección 6 — Resultados formales

> **▶ Lámina 9 — se muestra al empezar este segmento (6:53 – 7:36; 104 palabras).**
>
> Título (conclusión): «Acuerdo entre anotadores de enlaces: kappa 0,783 en existencia y 0,554 en tipo». Muestra la figura 3 del informe (`informe-acuerdo-oe1.png`): kappa de Cohen y acuerdo simple por pregunta de anotación (existencia, tipo y dirección). Pie: «7 de 11 series de evaluación con un solo anotador».

Gracias, Germán. Soy **Gustavo**. Empiezo por OE1. En las 4 series de evaluación con doble anotación, el kappa de Cohen fue 0,783 para la existencia de un enlace, sobre 37 pares, y 0,554 para su tipo, sobre 18 pares: acuerdo sustancial y moderado en la escala de Landis y Koch. La dirección no tiene kappa, porque ambas personas marcaron siempre la misma. La dificultad humana está en la frontera entre tipos, no en detectar el vínculo. Ese acuerdo corresponde a enlaces, no a la exhaustividad de la referencia. Un límite que declaramos: 7 de las 11 series de evaluación las anotó una sola persona.

> **▶ Lámina 10 — se muestra al empezar este segmento (7:36 – 8:23; 114 palabras).**
>
> Título (conclusión): «La extracción encuentra 3 de cada 10 decisiones». Muestra la tabla 6 del informe (precision, recall y F1 según el umbral τ, con IC 95 %), con la fila de τ = 0,70 destacada. Texto: «Relaciones: 11 de 111 de punta a punta · 11 de 24 con ambos extremos». Pie: «Concordancia de la regla de alineación: 0,825 (criterio 0,80)».

En OE2, con tau de 0,70 sobre 33 corridas completas, la máquina encuentra 0,308 de las decisiones de la referencia, con precision de 0,149 y F1 de 0,201, con intervalo de 95 % de 0,161 a 0,240. Supera el piso del azar, un control nulo que cubre el 13,8 %, y es estable entre repeticiones. La tabla muestra la sensibilidad: con umbrales más exigentes, el F1 disminuye. La precision baja no significa que la máquina invente: puede ser una decisión real que las personas no registraron. En relaciones, un enlace exige hallar sus dos decisiones: son 11 de 111 oportunidades —37 enlaces por tres repeticiones— y 11 de 24 cuando ambos extremos estaban disponibles.

> **▶ Lámina 11 — se muestra al empezar este segmento (8:23 – 9:06; 104 palabras).**
>
> Título (conclusión): «La búsqueda de texto responde mejor que la base automática». Muestra la tabla 7 del informe (corrección por condición y estrato, con n por estrato) y, debajo, la figura 4 (`informe-correccion-por-estrato.png`) con intervalos de 95 %. Pie: «En el estrato sin respuesta, lo correcto es abstenerse».

En OE3 respondimos 99 preguntas en cuatro estratos: hecho puntual, estado vigente, evolución y sin respuesta, cada una con tres repeticiones. La corrección total fue 0,16 en C0, 0,72 en C1, 0,49 en C2 y 0,80 en C3. En evolución, C1 acierta 0,54 y C2, 0,17; la comparación de C3 con C1 es descriptiva. En el estrato sin respuesta lo correcto es abstenerse, así que ese 1,00 de C2 y C3 no mide capacidad de responder. Parte de la brecha de C2 es abstención: se abstiene en 36 %, 51 % y 71 % de sus respuestas en hechos puntuales, estado vigente y evolución.

> **▶ Lámina 12 — se muestra al empezar este segmento (9:06 – 9:54; 116 palabras).**
>
> Título (conclusión): «El criterio principal no se respalda, y con dirección contraria». Muestra la figura 5 del informe (`informe-diferencias-pareadas.png`): diferencias pareadas C2 − C1 y C3 − C2 por estrato, con el rombo del contraste D16. A la derecha, la tabla 8 (veredicto de cada hipótesis) abreviada. Texto: «D16: −0,38 [−0,61; −0,14]».

El contraste preregistrado, D16, da una diferencia de menos 0,38, con intervalo de 95 % de menos 0,61 a menos 0,14: queda entero bajo cero. La dirección es contraria a la esperada, y H1 no se respalda para C2. Ocurre lo mismo en hechos puntuales, con menos 0,29, y en el total, con menos 0,23. H2 es no concluyente: su intervalo incluye cero. H3 también: 0 de 11 enlaces con la dirección equivocada y 5 con el tipo equivocado. Y H4 no es evaluable, porque ni el juez ni las personas marcaron una respuesta desactualizada en 42 ítems. El resultado principal es negativo; H4 no demuestra ausencia de desactualización. Las diferencias se calculan antes de redondear.

> **▶ Lámina 13 — se muestra al empezar este segmento (9:54 – 10:34; 95 palabras).**
>
> Título (conclusión): «En E1, extracción es la atribución más frecuente; C2 tiene mayor latencia». Muestra la figura 6 del informe (`informe-causas-error.png`): etapa de origen de las 43 respuestas incorrectas de C2 en hechos puntuales. Texto: «Tiempo por consulta · C1 5,7 s · C2 15,3 s». Pie: «Equipo con chip Apple M4 Pro, 48 GB».

En OE4, de 43 respuestas incorrectas de C2 en hechos puntuales, 21 se atribuyen a la extracción, 11 a la recuperación y 11 a la síntesis: la extracción es la atribución individual más frecuente en estos errores de hechos puntuales. En tiempo de ejecución, una consulta a C2 tarda 15,3 segundos frente a 5,7 de C1, unas 2,7 veces, y compilar la base de una repetición llevó 3,9 horas. El diseño suponía que la inversión se recuperaría con las consultas. No ocurrió: no hay amortización en tiempo en este montaje; no medimos costo económico completo.

### Sección 7 — Extensiones posteriores

> **▶ Lámina 14 — se muestra al empezar este segmento (10:34 – 11:26; 128 palabras).**
>
> Título (conclusión): «Extractores de pago mejoran el recall, pero no demuestran ventaja de la base». Muestra la tabla 9 del informe (extracción con seis modelos de pago, resumida a recall, F1 y veredicto) y la figura 7 (`informe-recall-necesario.png`): recall de cada extractor frente al recall necesario. Pie: «Extensión descriptiva: se hizo con series ya conocidas y no cambia ningún veredicto».

Después de conocer estas cifras hicimos extensiones descriptivas, que no cambian ningún veredicto. Con seis modelos de pago como extractores, cuatro mejoran la extracción según la regla fijada de antemano, y el mejor recall llega a 0,71, frente a 0,31 de la corrida formal. El costo total, con pilotos, fue USD 70,93. Al repetir el Experimento B con cada extractor, ninguno demuestra que C2 supere a C1 en la misma infraestructura de la extensión, que acierta 0,43 en evolución, frente al 0,54 formal; las medias de C2 van de 0,17 a 0,38. Una proyección lineal de dos puntos, figura 7, estima que haría falta un recall de 0,79, con intervalo de 0,52 a 0,96. Es un escenario optimista de dos puntos, no una garantía al alcanzar ese recall.

---

## Bloque 4 — Germán

### Sección 8 — Discusión y aplicabilidad

> **▶ Lámina 15 — se muestra al empezar este segmento (11:26 – 12:33; 161 palabras).**
>
> Título (conclusión): «La extracción limita el desempeño; la consulta también tiene restricciones». Muestra la tabla 12 del informe (lectura conjunta del montaje formal y de las extensiones) y, a la derecha, la tabla 11 (efecto de apagar el chequeo de suficiencia, E1 a E3). Pie: «Veredictos no concluyentes: kappa del juez 0,500 en corrección (umbral 0,70)».

Gracias, Gustavo. Vuelvo yo, **Germán**, con la discusión. La extracción limita el desempeño; la consulta también tiene restricciones: más de la mitad de los fallos nace en otras etapas, y el diseño de la extracción y la capacidad del modelo local están confundidos. El control C3 muestra que, con buenas decisiones, la corrección en evolución pasa de 0,17 a 0,71: el contenido influye, sin descartar limitaciones de consulta ni separar decisiones de enlaces. Pero C3 no es un techo, y su comparación con C1 no se preregistró. Además, en las extensiones C2 se abstiene entre 53 % y 72 % en evolución, un indicio de que las etapas de consulta también limitan. En el chequeo de suficiencia, apagarlo sube la corrección de C2 en 18,0 puntos y las respuestas sin respaldo en 34,7. El kappa del juez frente a personas fue 0,500, bajo el umbral de 0,70, y el veredicto es no concluyente: no recomendamos desactivar el chequeo con esta evidencia.

> **▶ Lámina 16 — se muestra al empezar este segmento (12:33 – 13:24; 124 palabras).**
>
> Título (conclusión): «Los resultados no respaldan reemplazar la búsqueda de texto; se proponen condiciones por evaluar». Lista de cuatro limitaciones a la izquierda y seis condiciones de aplicabilidad a la derecha, según las secciones 6.4 y 6.5 del informe (sin figura ni tabla). Pie: «Condiciones derivadas, no probadas en este estudio».

Las limitaciones son claras. El juez es más estricto con C0 y no es confiable para la evidencia, kappa de 0,438. Además, un corpus de reuniones actuadas, en un idioma y un dominio; un modelo local pequeño y una corrida por experimento con tres repeticiones; 99 preguntas, con apenas 24 en evolución y por eso intervalos anchos; y 7 de 11 series con un solo anotador. Los resultados no respaldan reemplazar la búsqueda de texto por una base automática con un modelo local pequeño. Proponemos condiciones no probadas: captura confirmada por personas, costo y latencia aceptables, confidencialidad y una vía de corrección. C3 y C1 tienen la misma media en hechos puntuales, 0,72; no demuestra equivalencia. Eso es una hipótesis razonable, no un resultado.

---

## Bloque 5 — Jason

### Sección 9 — Alcances éticos

> **▶ Lámina 17 — se muestra al empezar este segmento (13:24 – 14:36; 174 palabras).**
>
> Título (conclusión): «La extracción pierde una proporción mayor de decisiones del diseñador de interfaz». Muestra la figura 8 del informe (`informe-sesgo-por-rol.png`): índice de amplificación por rol con su IC 95 %, con la referencia en 1. Texto de apoyo: PM 46,3 % → 53,9 % (1,16); UI 15,1 % → 6,5 % (0,43). Pie: «NIST AI RMF 1.0 · publicación solo agregada».

Gracias, Germán. Vuelvo yo con los alcances éticos, que tratamos en tres dilemas. Primero, quién desaparece del registro. La amplificación por rol divide la proporción de un rol entre lo recuperado por su proporción en la referencia; con 1, el sistema refleja la fuente. En 259 decisiones con rol asignado, el jefe de proyecto pasa de 46,3 % a 53,9 %, un índice de 1,16, con intervalo de 1,02 a 1,30: moderado y frágil. El diseñador de interfaz pasa de 15,1 % a 6,5 %, un índice de 0,43, de 0,23 a 0,66: la lectura más firme, aunque descriptiva. Proponemos vigilar la cobertura por rol y confirmar omisiones con personas. Segundo, errores persistentes: una base se escribe una vez y se lee muchas, por eso exigimos evidencia por decisión y contamos como falla una respuesta sin fuente. Tercero, confidencialidad: la ejecución local es un requisito de diseño, no una garantía de seguridad. Las extensiones enviaron un corpus público a servicios externos; no medimos una mejora de seguridad. Seguimos el marco de riesgos del NIST.

### Sección 10 — Conclusiones

> **▶ Lámina 18 — se muestra al empezar este segmento (14:36 – 15:38; 150 palabras).**
>
> Título (conclusión): «Conclusiones, una por objetivo». Muestra una tabla de cinco filas (objetivo general y OE1 a OE4) con la cifra clave de cada conclusión, tomada de la sección 7 del informe; sin figura nueva. Pie: «H1 no respaldada · H2 y H3 no concluyentes · H4 no evaluable».

Concluimos objetivo por objetivo. Objetivo general: en el montaje evaluado, la base automática tiene menor corrección que el RAG, 0,49 frente a 0,72. OE1: una referencia de 14 series, 358 decisiones y 46 relaciones, con kappa de 0,783 y 0,554. OE2: la extracción encuentra 0,308 de las decisiones, con precision de 0,149. OE3: C1 supera a C2 en todos los estratos con respuesta, y la base con decisiones humanas llega a 0,80, lectura descriptiva. OE4: 21 de 43 errores de hechos puntuales se atribuyen a extracción. H1 no se respalda, H2 y H3 son no concluyentes y H4 no es evaluable. La contribución es una referencia con enlaces tipados entre reuniones, una comparación de sistemas con un control que sustituye decisiones y enlaces, una atribución del error por etapa y la medición de latencia y amortización temporal, que aquí no se alcanza. Las condiciones de superioridad neta no se establecieron.

### Sección 11 — Trabajo futuro y cierre

> **▶ Lámina 19 — se muestra al empezar este segmento (15:38 – 16:19; 99 palabras).**
>
> Título (conclusión): «Próximos pasos y respuesta a la pregunta inicial». Muestra la lista de trabajo futuro en cuatro casillas numeradas, según la sección 9 del informe (sin figura ni tabla), y la pregunta de la lámina 1 con la respuesta. Pie: repositorio https://github.com/jasonssdev/mcd-afg.

El trabajo futuro, en orden de prioridad: una persona en el circuito, con la búsqueda de texto como respaldo, midiendo su esfuerzo; un juez capaz de evaluar H4 y la evidencia; doble anotación de las 7 series con un solo anotador; y un contraste preregistrado de la base con decisiones humanas frente al RAG, con el costo completo medido. Volviendo a la pregunta inicial: en el montaje evaluado, el RAG tiene mayor corrección y menor latencia. El control con decisiones humanas motiva investigar la captura validada; no demuestra aún una alternativa superior en uso real. Gracias por su atención.

---

## Cobertura de la rúbrica

La rúbrica de la presentación final tiene seis dimensiones de 0 a 3 puntos (`vault/afg3/03-04-rubrica-presentacion-final.md` y su PDF). La tabla indica qué láminas cubren cada una y cómo podrían reforzarse los criterios del nivel Excelente (3).

| Dimensión | Láminas | Qué se propone decir o mostrar para aspirar a Excelente |
|---|---|---|
| Contextualización y presentación del problema | 1, 2 y 3 | Problema definido como tarea de ciencia de datos (extracción de información y evaluación comparativa de respuesta a preguntas); relevancia práctica con un ejemplo concreto (un resumen oficial que contradice su transcripción); datos concretos del corpus en la lámina 5; objetivos e hipótesis declarados antes de medir (lámina 3) |
| Estado del arte y trabajos relacionados | 4 | Tabla 2 abreviada: detección de decisiones en AMI, RAG, GraphRAG y LightRAG; LLM Wiki y OKF solo como motivación, con su estatus sin revisión por pares; la brecha acotada a decisiones de reuniones, KITE/TMRL como actualización y la distinción entre corpus original y referencia construida |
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

Esta tabla guía la construcción de la presentación y sus notas. Una idea por lámina, con el título que enuncia la conclusión, el mínimo de texto y el marco de cámara a la derecha. La columna de fuente indica dónde está la cifra o la figura en el informe final v1.2 (`docs/avances/informes/03-jss-informe-final.md`).

| N.º | Título (conclusión) | Visual (figura o tabla del informe) | Presenta | Tiempo | Palabras | Fuente en el informe |
|---|---|---|---|---|---|---|
| 1 | Compilar o recuperar (título del proyecto) | Texto: título, nombres y pregunta | Jason | 0:00 – 0:35 | 85 | Portada; resumen |
| 2 | La evolución de una decisión exige relacionar evidencia entre reuniones | Diagrama de apoyo, sin cifras | Jason | 0:35 – 1:25 | 121 | §1 (introducción) |
| 3 | Un objetivo general, cuatro específicos y una hipótesis principal, fijados antes de medir | Objetivo general, tabla 1 (4 filas) e hipótesis | Jason | 1:25 – 2:29 | 154 | §2.2 y §2.3, tabla 1 |
| 4 | Cada pieza tiene antecedentes; falta la medición controlada | Tabla 2 abreviada | Jason | 2:29 – 3:18 | 118 | §3.1 a §3.8, tabla 2 |
| 5 | 14 series, una referencia humana y una partición fijada antes de evaluar | Figura 1 y tabla 3 | Germán | 3:18 – 4:17 | 143 | §4.1, figura 1, tabla 3 |
| 6 | El jefe de proyecto respalda casi la mitad de las decisiones | Figura 2 | Germán | 4:17 – 5:07 | 120 | §4.2, §4.3, figura 2 |
| 7 | Cuatro condiciones con el mismo generador: C3 sustituye decisiones y enlaces con la misma consulta | Tabla 4 | Germán | 5:07 – 6:02 | 134 | §4.4, tabla 4 |
| 8 | Métricas y regla de decisión, fijadas antes de correr | Tabla 5 y recuadro D16 | Germán | 6:02 – 6:53 | 123 | §4.4 tabla 5, §4.5, §4.6 |
| 9 | Acuerdo entre anotadores de enlaces: kappa 0,783 en existencia y 0,554 en tipo | Figura 3 | Gustavo | 6:53 – 7:36 | 104 | §5.2, figura 3 |
| 10 | La extracción encuentra 3 de cada 10 decisiones | Tabla 6 | Gustavo | 7:36 – 8:23 | 114 | §5.3, tabla 6 |
| 11 | La búsqueda de texto responde mejor que la base automática | Tabla 7 y figura 4 | Gustavo | 8:23 – 9:06 | 104 | §5.4, tabla 7, figura 4 |
| 12 | El criterio principal no se respalda, y con dirección contraria | Figura 5 y tabla 8 | Gustavo | 9:06 – 9:54 | 116 | §5.4 y §5.7, figura 5, tabla 8 |
| 13 | En E1, extracción es la atribución más frecuente; C2 tiene mayor latencia | Figura 6 | Gustavo | 9:54 – 10:34 | 95 | §5.5, §5.6, figura 6 |
| 14 | Extractores de pago mejoran el recall, pero no demuestran ventaja de la base | Tabla 9 y figura 7 | Gustavo | 10:34 – 11:26 | 128 | §5.8, tablas 9 y 10, figura 7 |
| 15 | La extracción limita el desempeño; la consulta también tiene restricciones | Tablas 12 y 11 | Germán | 11:26 – 12:33 | 161 | §5.8 tabla 11, §6.1, §6.2, tabla 12 |
| 16 | Los resultados no respaldan reemplazar la búsqueda de texto; se proponen condiciones por evaluar | Limitaciones y condiciones (§6.4 y §6.5) | Germán | 12:33 – 13:24 | 124 | §6.4, §6.5 |
| 17 | La extracción pierde una proporción mayor de decisiones del diseñador de interfaz | Figura 8 | Jason | 13:24 – 14:36 | 174 | §5.8 y §8, figura 8 |
| 18 | Conclusiones, una por objetivo | Tabla de conclusiones (§7) | Jason | 14:36 – 15:38 | 150 | §7 |
| 19 | Próximos pasos y respuesta a la pregunta inicial | Trabajo futuro (§9) y pregunta inicial | Jason | 15:38 – 16:19 | 99 | §9 |

## Trazabilidad

Cada cifra dicha en cámara o escrita en una ficha de lámina aparece en el informe final v1.2 o en los avances que lo respaldan (columna «Fuente en el informe» del plan de láminas). Las cifras de la extensión con modelos de pago salen del avance 18 (tablas 9 y 10 del informe); la proyección lineal, del avance 21; el chequeo de suficiencia, del avance 20; y el sesgo por rol, del avance 19. Ninguna cifra se calcula en este documento. Los números de lámina, los tiempos y los conteos de palabras son propios del guion.

## Precisiones integradas en las fichas y la presentación

Se conservan las 19 láminas y los recursos de Jason. La matriz del [documento 10](10-gm-propuestas-guion-presentacion-afg3.md) detalla los ajustes de rótulos y notas acordados. En particular:

- Lámina 4: mantener los antecedentes ya preparados e incorporar KITE y TMRL como actualización breve, con fechas y fuentes en notas; distinguir la capa original de AMI de la referencia construida. La revisión es de alcance finito.
- Lámina 5: conservar el esquema y agregar la definición operacional; declarar la fuga declarada y documentada sin sugerir que se ajustó el desempeño sobre evaluación.
- Lámina 8: mostrar κ = 0,807 en 240 respuestas de evaluación formal, distinguiéndolo de κ = 0,951 en calibración.
- Láminas 9 y 10: explicitar que el acuerdo corresponde a enlaces y que las 111 oportunidades incluyen tres repeticiones.
- Lámina 12: destacar D16, mantener H2–H4 y anotar que las diferencias se calculan antes del redondeo.
- Láminas 13 y 18: alcance E1 para OE4, atribución en vez de causalidad demostrada y amortización solo temporal.
- Lámina 15: advertencia de juez no confiable junto a las cifras de la extensión; conservar la separación formal/exploratoria.
- Lámina 17: la leyenda dice «el intervalo incluye 1: no se detecta diferencia respecto de la referencia», sin afirmar equivalencia; indicar 259 decisiones con rol. El gráfico se regeneró desde su fuente (cuaderno 41) sin alterar valores.
- Láminas 18 y 19: conservar la conclusión negativa e indicar que no se establecieron condiciones de superioridad neta.

Las notas de la presentación revisada siguen este guion v1.3. El audio, la legibilidad en video y la duración real siguen pendientes de ensayo.

## Referencias nuevas del contexto

Consulta: 31 de diciembre de 2026. Las tres entradas ya figuran en el avance 04 (bibliografía) v1.11. Los antecedentes actualizan el estado del arte; no son resultados del estudio ni nuevas condiciones experimentales.

- Li, F., Tan, K., Zhou, Z., Wang, Y., Liu, L., Li, H., Du, F., y An, H. (2026). *KITE: Retrieval as a Decision Procedure for Long-Term Conversational Memory*. arXiv:2610.41521v1, 30 de octubre. Preprint; no se atribuye revisión por pares por la ficha disponible. https://arxiv.org/abs/2610.41521v1
- Huynh, T.-L., Wang, W., Vu, T.-T., Le, T., Gašević, D., Li, Y.-F., y Do, T.-T. (2026). *Efficient Temporal-aware Matryoshka Adaptation for Temporal Information Retrieval*. EMNLP 2026, pp. 5677–5701. https://aclanthology.org/2026.emnlp-main.249/
- Ollama (s.f.). *FAQ*. Documentación técnica consultada el 31 de diciembre de 2026, como contexto de la distinción local/nube; no certifica la configuración del experimento. https://docs.ollama.com/faq
