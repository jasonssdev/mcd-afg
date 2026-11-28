# 0027. El chequeo de suficiencia como parámetro: C2 y C3 relajados

## Estado

Aceptada (2026-11-28), por decisión de `jss`. Resuelve el [issue #336](https://github.com/jasonssdev/mcd-afg/issues/336) y responde a la retroalimentación del profesor sobre el preinforme 02. Prerregistra un **análisis de sensibilidad posterior al preinforme**. Se escribe antes de que exista cualquier respuesta con el chequeo relajado. No reemplaza el criterio D16 ni ninguna otra decisión. No toca la corrida formal `experimento-b-formal`, la extracción `experimento-a-formal` ni el registro de congelamiento (`config/freeze.json`).

## Contexto

C2 y C3 responden con `openkos query`. Antes de redactar la respuesta, la consulta hace un paso que pregunta a un modelo aparte (`gemma4:26b-a4b`) si el contexto recuperado alcanza para responder. Si la respuesta es que no alcanza, la condición se abstiene. C1 no tiene ese paso: se abstiene solo cuando su propio *prompt* la lleva a hacerlo. El profesor observa que el paso entra en la metodología como un supuesto. Pide tratarlo como un parámetro y reportar también C2 con el paso relajado, para que la comparación sea más justa.

En la corrida formal, **todas** las abstenciones de C2 y C3 las decidió ese paso (`trace.sufficiency.refused`). `abstention_causes` las cuenta en `src/afg/experiments/summary.py` (campo `refused_by_sufficiency`), y el [notebook 30](../../notebooks/30-jss-experimento-b.ipynb) lo muestra:

| Condición | E1 | E2 | E3 | E4 |
|---|---|---|---|---|
| C2 | 27/75 | 38/75 | 51/72 | 75/75 |
| C3 | 3/75 | 13/75 | 17/72 | 75/75 |
| C1 (sin el paso) | 0/75 | 3/75 | 0/72 | 48/75 |

En E1, E2 y E3, una abstención cuenta como respuesta incorrecta. En E4 la abstención es lo correcto.

Hay dos hechos más que condicionan el diseño:

- **El juez marca como «con respaldo» la mayoría de las abstenciones.** Fuera de E4, 102 de las 149 abstenciones de C2 y C3 tienen `evidence_supported = true`. Por eso `evidence_supported` sobre todas las respuestas no mide la fidelidad en esta comparación: relajar el paso cambia abstenciones «con respaldo» por respuestas, y la cifra bajaría aunque ninguna respuesta nueva fuera inventada.
- **La infraestructura cambió.** La corrida formal usó Ollama 0.32.9, y hoy está instalado el 0.40.16. La cuarta enmienda del [ADR 0026](0026-adr-extension-extractor-con-modelos-hosted.md) ya resolvió el mismo problema para C1: lo vuelve a correr con la infraestructura actual (`experimento-b-c1-ollama-0-40-16`). Comparar C2 relajado con C2 formal mezclaría el efecto del paso con el del cambio de Ollama.

OpenKOS 0.7.0 permite apagar el paso desde `openkos.yaml` con `sufficiency_check: false`, sin modificar el instrumento ([ADR 0006](0006-adr-c1-rag-separado-con-respuesta-de-openkos.md)) y sin repetir la extracción. `afg experiment b-derive --no-sufficiency-check` ya deriva espacios de C2 con el paso relajado, sin tocar el original (`src/afg/extraction/openkos/query_workspace.py`). Todavía no cubre las bases de C3.

## Decisión

1. **El parámetro.** `sufficiency_check` pasa a ser un parámetro del Experimento B. Su valor por defecto es `true`, que es el comportamiento de la corrida formal y el del criterio D16. Una corrida con `false` se llama «relajada».
2. **Las corridas.** Son cuatro corridas nuevas, más el C1 que la cuarta enmienda del ADR 0026 ya prevé:
   - **C2 relajado** y **C2 estricto**, sobre espacios derivados de `experimento-a-formal`, sin y con el paso.
   - **C3 relajado** y **C3 estricto**, sobre bases derivadas de las que `afg c3 build` compiló a partir de `experimento-a-formal`, sin y con el paso.
   - **C1**: `experimento-b-c1-ollama-0-40-16`, que se reutiliza.

   Todas corren con la infraestructura actual (Ollama 0.40.16, con la configuración de la cuarta enmienda del ADR 0026) y con OpenKOS 0.7.0, que es la versión que compiló esos espacios. El resto queda igual a la corrida formal: el banco congelado de 99 preguntas, tres corridas con semillas 42 a 44, el generador `qwen3:8b`, el juez `gpt-oss:20b` y la ventana de contexto de 12 288 tokens. Las corridas estrictas usan además el modelo de suficiencia `gemma4:26b-a4b`. Los objetos extraídos no cambian y nada se vuelve a extraer.
3. **La comparación principal.** Es «relajado − estricto», en la misma infraestructura, por separado para C2 y para C3. Se mide sobre E1, E2 y E3 juntos. Por cada pregunta se promedian sus tres corridas, y la diferencia pareada se remuestrea por preguntas con el *bootstrap* de D16 (10 000 remuestreos, semilla 42). El nivel de los intervalos es 97,5 %: es el 95 % de D16 con Bonferroni por las dos condiciones. Se miden dos diferencias:
   - la **corrección** (`correct`);
   - la **tasa de respuestas sin respaldo**: la proporción de corridas que responden (no se abstienen) y que el juez marca con `evidence_supported = false`.
4. **La regla de lectura,** fijada antes de ver ninguna respuesta relajada:
   - **«mejora»:** el límite inferior de la diferencia de corrección es mayor que 0 y el límite inferior de la diferencia de respuestas sin respaldo no es mayor que 0, es decir, el aumento de respuestas sin respaldo no queda demostrado;
   - **«cambia abstenciones por respuestas sin respaldo»:** sube la corrección (límite inferior mayor que 0) y también suben, en forma demostrada, las respuestas sin respaldo;
   - **«empeora»:** el límite superior de la diferencia de corrección es menor que 0;
   - **«sin diferencia demostrada»:** cualquier otro caso.
5. **Lo que se informa además, como descriptivo.**
   - Por estrato y en total: la corrección con su intervalo del 95 %, la tasa de abstención, `evidence_supported` (sobre todas las respuestas y sobre las que no se abstienen), `citation_correct`, `outdated_among_answered` (H4) y `answer_seconds`. El paso relajado ahorra una llamada a un modelo, así que una baja de `answer_seconds` es esperable y no se lee como mejora del sistema.
   - **E4 se informa aparte.** Ahí la abstención es lo correcto, de modo que relajar el paso solo puede bajar la corrección.
   - Las diferencias pareadas frente a C1 en la misma infraestructura, para C2 y C3 relajados.
   - Las diferencias de cada corrida estricta frente a su par de la corrida formal. Miden el efecto de la infraestructura en C2 y C3, como la cuarta enmienda del ADR 0026 lo mide en C1.
   - La diferencia «C3 relajado − C2 relajado», que alimenta la brecha del extractor (#340).
6. **La muestra humana del juez.** Se toma el 20 % (`human_validation_fraction`) de las respuestas relajadas cuya corrida estricta pareada se abstuvo, estratificado por estrato y con todo E4 incluido si cabe en esa fracción. Se etiqueta a ciegas con los roles del [ADR 0023](0023-adr-recongelamiento-tras-la-auditoria.md). La concordancia se informa con el método del [ADR 0012](0012-adr-umbral-tau-del-experimento-a.md). Si el juez no resulta confiable con esas respuestas, la regla del punto 4 se informa igual, pero marcada como no concluyente.
7. **El carácter del análisis.** Es descriptivo y posterior al preinforme. Las series de evaluación ya se usaron, así que las cifras describen el efecto del paso y no confirman una hipótesis de la tesis. D16 sigue midiéndose sobre la corrida formal, con el paso activo.

## Alternativas descartadas

- **Solo C2 relajado.** No separa cuánto le quita el paso a una extracción buena (C3) y cuánto a una mala (C2). Esa separación también sirve para la brecha del extractor (#340).
- **Agregar el paso a C1.** Cambia una condición formal, y no es lo que pidió el profesor.
- **Defender el supuesto solo en el texto.** Deja la objeción sin respuesta empírica.
- **Comparar con la corrida formal estricta.** Mezcla el efecto del paso con el cambio de Ollama (0.32.9 → 0.40.16). Los dos controles estrictos con la infraestructura actual cuestan unas 4 h de corrida local (en la corrida formal, C2 tomó 2,2 h y C3 1,7 h) y ningún gasto de proveedor.
- **Medir la fidelidad con `evidence_supported` sobre todas las respuestas.** El juez marca con respaldo la mayoría de las abstenciones, así que esa cifra baja por construcción al relajar el paso. Se informa, pero no entra en la regla.
- **Repetir la extracción con OpenKOS 0.7.3.** Mezclaría el efecto de la versión con el del paso.

## Consecuencias

- **Código ([issue #337](https://github.com/jasonssdev/mcd-afg/issues/337), con TDD).**
  - Derivar las bases de C3 con `sufficiency_check` explícito, sin tocar las originales.
  - Admitir C3 sobre espacios derivados en `afg experiment b`, registrando la derivación y `sufficiency_check` en el manifiesto y la procedencia, de modo que una reanudación no mezcle las dos variantes.
  - Que `require_pinned_environment` no exija el modelo de suficiencia cuando ninguna condición lo usa.
  - Leer la traza cuando `sufficiency.enabled` es `false`.
  - Implementar la regla del punto 4.
- **Datos ([issue #338](https://github.com/jasonssdev/mcd-afg/issues/338)).** Las cuatro corridas, en `reports/experiment-b/` y con nombres nuevos, en el equipo local y sin superponerse con otras corridas locales. Se agrega un notebook nuevo con número correlativo.
- **Tesis.** Una sección de sensibilidad en el informe de la AFG3.
- **Sin cambios.** La corrida formal, `config/freeze.json`, `config/experiments.toml` y la fijación de `openkos==0.7.0`.

## Enmienda (2026-11-28, antes de cualquier corrida con el chequeo relajado sobre las series de evaluación)

### Contexto

Al lanzar las corridas, `afg experiment b` se negó a usar las series de evaluación antes de llamar a ningún modelo. Compara el estado actual con el registro de congelamiento (`config/freeze.json`, [ADR 0023](0023-adr-recongelamiento-tras-la-auditoria.md) y [ADR 0025](0025-adr-relaciones-con-extremo-compuesto.md)) y encontró tres diferencias:

- **El código cambió** desde el commit congelado (`00b458f`). Es el código de la extensión del [ADR 0026](0026-adr-extension-extractor-con-modelos-hosted.md) y el de este ADR.
- **`config/experiments.toml`** solo agrega la tabla descriptiva `[execution_hardware]`, que describe el equipo de las mediciones de tiempo. Ningún ajuste del experimento cambió.
- **Cambió la referencia de IS1004**, que no es una serie de evaluación.

El banco de preguntas, las transcripciones y la referencia de las once series de evaluación coinciden con el registro. El mismo rechazo afecta a las corridas de respuestas de la tercera y la cuarta enmienda del ADR 0026 (#342), que todavía no se habían lanzado.

### Decisión

1. **Excepción posterior al congelamiento.** Las corridas de la extensión pueden usar las series de evaluación con código posterior al congelamiento. Son las que corren en el entorno de la extensión: `--environment hosted`, `--c2-derived` o `--c3-derived`. Los nombres de la corrida formal siguen rechazados en ese entorno.
2. **Lo que se sigue exigiendo.**
   - El registro de congelamiento existe e incluye cada serie que se corre.
   - El banco de preguntas, las transcripciones y la referencia de las series de evaluación que se corren coinciden con el registro.
   - `config/corpus.toml` y `config/annotation.toml` no cambiaron.
   - La versión de OpenKOS y las huellas de los modelos de `[pinned_environment]` son las congeladas.
   - No se admiten variables `AFG_*` ni un `--runs` distinto de `runs_per_config`.
3. **Lo que se tolera y se registra.**
   - Los cambios de código.
   - La referencia de las series que no se corren.
   - Una diferencia de `config/experiments.toml`, solo si, leído como TOML, es igual a la versión del commit congelado salvo en `[execution_hardware]`.

   Cada corrida registra en su manifiesto `post_freeze: true` y la lista de diferencias toleradas.
4. **Lo que no cambia.** El comportamiento de la corrida formal y de los demás comandos (`experiment a`, `a-batch` y `c3 build`) no cambia. `config/freeze.json` y la corrida formal tampoco cambian.

Las corridas de este ADR ya eran descriptivas y posteriores al preinforme (punto 7). La excepción no cambia su lectura, pero deja escrito con qué código se hicieron.

Esta enmienda se decide antes de cualquier corrida con el chequeo relajado sobre las series de evaluación. No se vio ninguna respuesta.
