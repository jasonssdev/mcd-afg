# docs/avances/

Los **documentos vivos** del proyecto: el problema, la fuente de datos, los objetivos, la
bibliografía, los aspectos éticos, la metodología, el análisis exploratorio, las métricas, los
modelos y los resultados con sus conclusiones.

> **Por qué "avances" y no "entregables".** Estos documentos **cambian a medida que el
> proyecto avanza**. No son lo que se entrega: son el contenido del que se construye lo que
> se entrega. Lo que efectivamente se envía al curso —guiones de video, presentaciones,
> informes— vive en [`../entregables/`](../entregables/) y se congela al momento de entregar.

| Documento | Contenido |
|---|---|
| [`01-jss-problema.md`](01-jss-problema.md) | Definición del problema y el vacío que aborda |
| [`02-jss-fuente-de-datos.md`](02-jss-fuente-de-datos.md) | El corpus AMI, su auditoría y los riesgos declarados |
| [`03-jss-objetivos.md`](03-jss-objetivos.md) | Objetivo general, OE1–OE4 e hipótesis |
| [`04-jss-bibliografia.md`](04-jss-bibliografia.md) | Referencias en APA 7, con los preprints marcados |
| [`05-jss-aspectos-eticos.md`](05-jss-aspectos-eticos.md) | Tres principios, en profundidad |
| [`06-jss-metodologia.md`](06-jss-metodologia.md) | Los ocho pasos, con el diseño real del proyecto |
| [`07-jss-analisis-exploratorio.md`](07-jss-analisis-exploratorio.md) | El análisis exploratorio de datos de AFG2, con sus figuras e interpretación |
| [`08-jss-metricas-y-criterio-de-exito.md`](08-jss-metricas-y-criterio-de-exito.md) | Qué se mide, sobre qué, con qué umbral, y cómo se decide si el experimento tuvo éxito |
| [`09-jss-modelos-y-justificacion.md`](09-jss-modelos-y-justificacion.md) | Qué es «el modelo» en una tesis sin entrenamiento: los *pipelines* comparados, los modelos por rol, la búsqueda de parámetros, la línea base y las limitaciones |
| [`10-jss-confiabilidad-de-la-referencia.md`](10-jss-confiabilidad-de-la-referencia.md) | Resultados de confiabilidad de OE1 (fases 1 y 2): kappa de existencia, tipo y dirección, y su lectura; composición final de la referencia (14 series, 358 decisiones, 46 relaciones) tras la Fase 3 |
| [`11-jss-resultados-experimento-a.md`](11-jss-resultados-experimento-a.md) | Resultados del Experimento A (OE2): precisión, recall y F1 de decisiones, relaciones, validación manual de la alineación, límites y costo en tiempo |
| [`12-jss-resultados-experimento-b.md`](12-jss-resultados-experimento-b.md) | Resultados del Experimento B (OE3 y OE4): corrección por condición y estrato, D16, H2, C0 como referencia, validez del juez, etapa del fallo de C2, citas y abstención, límites |
| [`13-jss-conclusiones.md`](13-jss-conclusiones.md) | Conclusiones preliminares (histórico, reemplazado por los avances 28, 29 y 30; cifras sin cambios): la respuesta a cada objetivo (OE1 a OE4) y a cada hipótesis (D16 y H1 a H4), qué significan los resultados, costos y punto de equilibrio, implicación práctica, límites y trabajo futuro (prioridades de la AFG III decididas, issue #341) |
| [`14-jss-linea-base-openkos-0-7-3.md`](14-jss-linea-base-openkos-0-7-3.md) | Línea base de OpenKOS 0.7.3: comprobación de que el cambio de versión no altera la extracción de `qwen3:8b` (11 series, 3 repeticiones; sin diferencia demostrada frente a la corrida formal), previa a la extensión con modelos de pago |
| [`15-jss-extraccion-google.md`](15-jss-extraccion-google.md) | Extracción con los dos modelos de Google (`gemini-3.8-flash` y `gemini-4-argon`) como extractor de C2, frente a la corrida formal y a la línea base de OpenKOS 0.7.3 (11 series, 3 repeticiones; Argon mejora el recall de 0,308 a 0,705 con menor precisión y Flash no muestra diferencia demostrada de recall), con tiempo y costo (USD 28,55 en total con los pilotos) |
| [`16-jss-extraccion-openai.md`](16-jss-extraccion-openai.md) | Extracción con los dos modelos de OpenAI (`gpt-5-mini` y `gpt-6-luna`) como extractor de C2, frente a la corrida formal y a la línea base de OpenKOS 0.7.3 (11 series, 3 repeticiones; `gpt-6-luna` mejora el recall de 0,308 a 0,608 con mayor precisión y `gpt-5-mini` no muestra diferencia demostrada porque su precisión podría bajar más de lo tolerado), con tiempo y costo (USD 5,92 en total en las corridas completas y USD 6,13 con los pilotos) |
| [`17-jss-extraccion-anthropic.md`](17-jss-extraccion-anthropic.md) | Extracción con los dos modelos de Anthropic (`claude-haiku-5-5` y `claude-sonnet-5-5`) como extractor de C2, frente a la corrida formal y a la línea base de OpenKOS 0.7.3 (11 series, 3 repeticiones; ambos modelos mejoran: `claude-haiku-5-5` lleva el recall de 0,308 a 0,631 con USD 2,17 y `claude-sonnet-5-5` a 0,673 con mayor precisión y F1 por USD 32,77), con tiempo y costo (USD 34,94 en total en las corridas completas y USD 36,26 con los pilotos) |
| [`18-jss-extension-modelos-de-pago.md`](18-jss-extension-modelos-de-pago.md) | Resultado general de la extensión con seis modelos de pago (dos de OpenAI, dos de Anthropic y dos de Google) como extractor de C2: calidad, veredicto, tiempo y costo lado a lado (cuatro mejoran y dos no muestran diferencia demostrada; USD 68,35 en total), efecto de la versión del programa (no demostrado) y límites declarados (seis modelos en esta fecha, `reasoning_effort = "low"`, carácter descriptivo). Desde la versión 2.0 incluye las respuestas de C2 con cada extractor frente a C1 (issue #342): ningún extractor supera a C1 en E3, `gpt-6-luna` queda bajo C1 y el efecto de la infraestructura sobre C1 no se demuestra |
| [`19-jss-sesgo-por-rol.md`](19-jss-sesgo-por-rol.md) | Sesgo por rol de la corrida formal del Experimento A con la amplificación por rol prerregistrada en el avance 05: el PM queda moderadamente amplificado (1,16; poco robusto) y el diseñador de interfaz subrepresentado (0,43; más firme); ME e ID heredan su peso de la fuente. Responde la primera observación del profesor sobre el preinforme 02 (issue #339) |
| [`20-jss-sensibilidad-suficiencia.md`](20-jss-sensibilidad-suficiencia.md) | Sensibilidad al chequeo de suficiencia (segunda observación del profesor, issue #338, ADR 0027): C2 y C3 con el paso activo y apagado, en las mismas condiciones. C2 cambia abstenciones por respuestas sin respaldo (corrección +0,180, respuestas sin respaldo +0,347); C3 «mejora», pero en el borde de la regla (frágil). Informa la caída de C1 con la infraestructura actual en E3 (11,1 puntos), que no queda demostrada porque su intervalo llega a 0 (versión 2.0). La verificación humana del juez sobre 60 respuestas no alcanzó el umbral de acuerdo (kappa 0,500 en corrección), así que los veredictos son no concluyentes |
| [`21-jss-brecha-del-extractor.md`](21-jss-brecha-del-extractor.md) | Brecha del extractor (tercera observación del profesor, issue #340): qué recall de extracción necesitaría C2 para igualar a C1 en E3 (0,787, intervalo de 0,52 a 0,96, frente a 0,308 de la extracción formal), dónde quedan los seis modelos de pago (el mejor, 0,705, queda bajo la estimación puntual) y qué muestran las respuestas reales de C2: ningún extractor demuestra superar a C1 y la proyección es exploratoria. Descriptivo, no prerregistrado |
| [`22-jss-retroalimentacion-preinforme-02.md`](22-jss-retroalimentacion-preinforme-02.md) | Retroalimentación recibida sobre el preinforme 02 (texto íntegro), con la trazabilidad de cada observación a su respuesta (avances 18 a 21, notebooks 33 y 38 a 40), las prioridades de la AFG III ya decididas (issue #341; la verificación humana del juez, issue #358, también está hecha) y los avances que alimentan cada parte de un próximo preinforme |
| [`23-gm-propuesta-presentacion-final.md`](23-gm-propuesta-presentacion-final.md) | Propuesta complementaria para la presentación final de AFG2, con el respaldo de los matices de alcance e interpretación, una guía de actualización manual de las 24 láminas y una sugerencia de foco para AFG3 sujeta a revisión del equipo |
| [`24-gm-afg3-lineamientos-entregas.md`](24-gm-afg3-lineamientos-entregas.md) | Lineamientos de las entregas finales de AFG III: calendario y ponderaciones, criterios de la presentación y del informe, procedimiento de evaluación entre equipos, listas de verificación, examen de grado y aspectos pendientes de validar con el ayudante |
| [`25-gm-afg3-rubricas-y-orientaciones.md`](25-gm-afg3-rubricas-y-orientaciones.md) | Paráfrasis de las rúbricas oficiales de presentación e informe final de AFG III y orientaciones confirmadas en las clases 1 a 3 y en las guías semanales |
| [`26-gm-afg3-analisis-brechas-y-propuestas.md`](26-gm-afg3-analisis-brechas-y-propuestas.md) | Contraste entre las rúbricas de AFG III y la evidencia del proyecto, alternativas para cubrir las brechas y consultas para el ayudante, sujetas a acuerdo del equipo (issue #341) |
| [`27-jss-estado-del-arte.md`](27-jss-estado-del-arte.md) | Estado del arte crítico y comparado para el informe final de AFG III: nueve familias de trabajos (detección de decisiones, seguimiento entre reuniones, RAG, índices estructurados, extracción y errores, conocimiento temporal, memoria organizacional, jueces y atribución, procedencia) con supuestos, fortalezas y límites, tabla comparativa y el argumento de por qué el estudio es necesario. Sintetiza el avance 04; no agrega referencias ni resultados |
| [`28-jss-discusion.md`](28-jss-discusion.md) | Discusión: interpretación de los hallazgos del montaje formal y de las extensiones posteriores por separado, contraste con la literatura, limitaciones y amenazas a la validez, condiciones de aplicabilidad en una organización e implicaciones éticas |
| [`29-jss-conclusiones.md`](29-jss-conclusiones.md) | Conclusiones finales: respuesta uno a uno a los objetivos OE1 a OE4 y a las hipótesis (D16 y H1 a H4), con su evidencia y veredicto, las extensiones con sus límites y la contribución del estudio; sin resultados nuevos |
| [`30-jss-trabajo-futuro.md`](30-jss-trabajo-futuro.md) | Trabajo futuro: lo atendido en la AFG III y dónde, los cuatro pasos declarados con su justificación, lo que se deja fuera y por qué, y las extensiones derivadas (no decididas) |
| [`informes/`](informes/) | Los informes del curso como documentos vivos (pre-informe de AFG2 y, después, informe final de AFG3), armados a partir de estos avances |

## Plantilla

| Documento | Para qué sirve |
|---|---|
| [`plantilla-avance-proveedor.md`](plantilla-avance-proveedor.md) | Esqueleto del avance por laboratorio de la extensión con modelos de pago ([ADR 0026](../decisions/0026-adr-extension-extractor-con-modelos-hosted.md)): se copia como `NN-jss-extraccion-<proveedor>.md` y se llena con las cifras del notebook del laboratorio. No es un avance ni se numera |

## De dónde sale el contenido

Un documento de esta carpeta **no se redacta desde cero**. Se arma a partir de lo que ya está
registrado y verificado:

| Fuente | Qué aporta |
|---|---|
| [`../../notebooks/`](../../notebooks/) | Las cifras y los gráficos, ya ejecutados |
| [`../decisions/README.md`](../decisions/README.md) | Las decisiones tomadas y su evidencia |
| [`../decisions/`](../decisions/) | El razonamiento largo de cada decisión, en los ADR |
| La plataforma del curso | La rúbrica y el formato de cada entrega |

**Ninguna cifra se calcula aquí.** Si aparece un número, tiene que existir en un notebook que
lo produzca — es la regla de [`../../CONTRIBUTING.md`](../../CONTRIBUTING.md) §7.1. Un
documento que cita una cifra que ningún notebook reproduce es una afirmación sin respaldo.

## Versionado

Cada documento lleva cabecera de versión e historial de cambios. La regla, escrita en cada
uno:

> Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que altera una decisión, un
> objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar la evidencia que lo
> motivó**. El historial nunca se reescribe: se agrega una fila.

Lo que importa de un cambio mayor no es *qué* cambió, sino **qué dato obligó a cambiarlo**.

## Convención de nombres

```
NN-{iniciales}-{nombre}.md
```

Igual que los notebooks, para que el orden del proyecto se lea igual en ambos sitios. Las
iniciales de cada autor están en la tabla de [`../../CONTRIBUTING.md`](../../CONTRIBUTING.md)
§1. **Nunca renumerar un documento existente**: el número es una referencia que otros
documentos citan.
