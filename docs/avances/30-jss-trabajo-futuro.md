# Trabajo futuro: qué se hizo en AFG III, qué queda declarado y qué se deja fuera

| | |
|---|---|
| **Documento** | 30 — Trabajo futuro |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.0 |
| **Fecha** | 2026-12-31 |
| **Estado** | Vigente |
| **Base de trabajo** | [Avance 13](13-jss-conclusiones.md) (§8, v2.0), [avance 22](22-jss-retroalimentacion-preinforme-02.md) (§3) y el issue #341 |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-12-31 | Versión inicial. Reúne la decisión sobre las prioridades de la AFG III: lo que se atendió y dónde, el trabajo futuro declarado con su justificación, lo que se deja fuera y por qué, y las extensiones que se derivan del estudio (marcadas como derivadas, no decididas). | Decisión del jefe de proyecto del 2026-12-31: el trabajo futuro del informe final tiene su propio avance. Hasta ahora vivía en la sección 8 del [avance 13](13-jss-conclusiones.md) y en el [avance 22](22-jss-retroalimentacion-preinforme-02.md). |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento no presenta resultados nuevos ni agrega decisiones: registra la
> decisión del issue #341 (cerrado el 2026-12-31, aceptó la propuesta inicial tal como estaba) y la
> conecta con los hallazgos de las [conclusiones](29-jss-conclusiones.md) y la
> [discusión](28-jss-discusion.md). No se agregan corridas nuevas en la AFG III. Las series son de
> **evaluación**: solo cifras agregadas ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)).

## En una página

- **Atendido en la AFG III.** La extensión con modelos de pago, el chequeo de suficiencia como
  parámetro, el sesgo por rol combinado y la brecha del extractor. Las cuatro líneas están completas.
- **Trabajo futuro declarado.** Cuatro pasos: confirmación humana de las decisiones al capturarlas, un
  juez que pueda evaluar H4 y la evidencia, doble anotación de las series con un solo anotador y un
  contraste preregistrado de C3 frente a C1 con el costo completo medido.
- **Fuera de alcance.** Cualquier corrida nueva. Abarcar más pasos iría contra la recomendación del
  profesor de enfocarse, y las cuatro líneas priorizadas ya cuentan con trabajo hecho.
- **Derivado, no decidido.** Un piloto de despliegue, un monitoreo de la calidad de la base y más datos
  se desprenden de los hallazgos, pero no forman parte de la decisión.

## 1. Lo que se atendió en la AFG III

| Línea | Qué respondió | Dónde |
|---|---|---|
| Correr un modelo más capaz (antiguo paso 1) | Separó en parte el diseño de la extracción de la capacidad del modelo: cuatro de seis modelos mejoran el recall, sin demostrar ventaja de C2 sobre C1 | [Avance 18](18-jss-extension-modelos-de-pago.md) |
| Sesgo por rol combinado | El PM queda moderadamente amplificado y el diseñador de interfaz subrepresentado | [Avance 19](19-jss-sesgo-por-rol.md) |
| Chequeo de suficiencia como parámetro | Intercambio entre abstenciones y respuestas sin respaldo; veredictos no concluyentes por la verificación humana del juez | [Avance 20](20-jss-sensibilidad-suficiencia.md) |
| Brecha del extractor | Recall proyectado de 0,79 (de 0,52 a 0,96), que las respuestas observadas no confirman | [Avance 21](21-jss-brecha-del-extractor.md) |

El [avance 22](22-jss-retroalimentacion-preinforme-02.md) recoge cómo cada una responde a una
observación del profesor sobre el preinforme 02.

## 2. Trabajo futuro declarado

Los cuatro pasos se presentan en el orden de la decisión. Ninguno se aborda en la AFG III.

1. **Una persona en el circuito.** Probar la captura de decisiones confirmadas por personas, con la
   búsqueda de texto como respaldo, y medir el esfuerzo humano que exige.
   *Por qué:* es la vía para mejorar la calidad de lo capturado sin depender solo del modelo; el control con
   decisiones humanas (C3) mejora mucho a C2 y C2 se abstiene mucho cuando le falta el dato. Hoy es una
   hipótesis, no un resultado ([avance 13](13-jss-conclusiones.md), §6).
2. **Un juez que pueda evaluar H4 y la evidencia.** Con marcas positivas de respuestas desactualizadas
   (casos construidos a propósito o evaluación humana).
   *Por qué:* sin él, H4 y el respaldo de la evidencia no se pueden poner a prueba: el juez actual no es
   confiable para la evidencia (0,438) ni, con las respuestas del chequeo apagado, para la corrección
   (0,500) ([avance 20](20-jss-sensibilidad-suficiencia.md), §4).
3. **Doble anotación de las series con un solo anotador.**
   *Por qué:* 7 de las 11 series de evaluación no tienen medida de acuerdo, y con más relaciones
   confiables se podrían sostener H2 y H3, hoy no concluyentes. Exige trabajo humano que no cabe en el
   tiempo restante.
4. **Contraste preregistrado de C3 frente a C1, con el costo completo medido** (tokens, memoria y trabajo
   humano, además del tiempo de pared).
   *Por qué:* es la única forma de afirmar algo sobre el valor de la base con buenas decisiones frente al
   RAG; hoy esa comparación es solo descriptiva. Necesita ambos lados medidos con la misma regla.

La propuesta complementaria del [avance 23](23-gm-propuesta-presentacion-final.md), centrada en
recuperación, suficiencia y respuesta con una evaluación confiable como soporte, se consideró; en lo
que coincide con esta lista (la evaluación confiable corresponde al juez para H4), no agrega pasos nuevos.

## 3. Lo que se deja fuera y por qué

- **Corridas nuevas en la AFG III.** Las cuatro líneas priorizadas ya tienen trabajo hecho y abarcar más
  pasos pondría en riesgo el tiempo que queda.
- **Nuevas mediciones que dependen del trabajo futuro.** Sin el juez del paso 2, repetir el análisis de
  respuestas desactualizadas tendría poco que aportar; sin la doble anotación del paso 3, repetir H2 y H3
  conservaría la misma incertidumbre.
- **Resolver el origen de la diferencia de C1 entre infraestructuras.** La caída de 0,54 a 0,43 en E3 queda
  sin demostrar ([avance 20](20-jss-sensibilidad-suficiencia.md), §3.3); aclararla exigiría repetir
  corridas, que quedan fuera.

## 4. Extensiones derivadas del estudio

Las siguientes extensiones se desprenden de los hallazgos y de los límites declarados. Son **derivadas,
no decididas**: no forman parte de la decisión del issue #341 y no hay compromiso de ejecutarlas.

| Extensión | De qué se deriva | Qué exigiría |
|---|---|---|
| **Piloto de despliegue** en una organización, con decisiones confirmadas por personas | Condiciones de aplicabilidad de la [discusión](28-jss-discusion.md) (§6); límite de un solo corpus y un idioma | Revisar la confidencialidad de la organización ([avance 05](05-jss-aspectos-eticos.md)) y medir el esfuerzo humano (paso 1) |
| **Monitoreo** de lo que la base registra: proporción de errores por etapa, abstenciones y peso de cada rol | El error de extracción persiste y se lee en cada consulta (OE4); el diseñador de interfaz queda subrepresentado ([avance 19](19-jss-sesgo-por-rol.md)) | Reutilizar la atribución por etapa y la amplificación por rol como indicadores |
| **Más datos**: otros corpus, otros idiomas y más preguntas por estrato | Límites de muestra (24 preguntas en E3) y de validez externa | Nuevas anotaciones y un banco de preguntas más amplio |
