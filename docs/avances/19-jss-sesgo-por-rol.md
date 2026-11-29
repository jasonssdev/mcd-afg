# Sesgo por rol: ¿el sistema amplifica o hereda la jerarquía?

| | |
|---|---|
| **Documento** | 19 — Sesgo por rol |
| **Autor** | Jason Sepúlveda S. |
| **Versión** | 1.1 |
| **Fecha** | 2026-11-29 |
| **Estado** | Vigente |

## Historial de versiones

| Versión | Fecha | Cambio | Motivo |
|---|---|---|---|
| 1.0 | 2026-11-28 | Versión inicial. Cruza, por rol, la participación de cada rol en la referencia con su participación en lo que recupera la corrida formal del Experimento A. | Primera observación del profesor sobre el preinforme 02 (issue #339): las dos mitades del análisis estaban por separado. |
| 1.1 | 2026-11-29 | Se enlaza el avance 22, que reúne la retroalimentación del preinforme 02. No cambia ninguna cifra. | Retroalimentación del profesor sobre el preinforme 02; las respuestas viven en los avances 19 a 22. |

> **Cómo versionar.** Un cambio de redacción sube el decimal (1.0 → 1.1). Un cambio que
> altera una decisión, un objetivo o una cifra sube el entero (1.x → 2.0) y **debe declarar
> la evidencia que lo motivó**. El historial nunca se reescribe: se agrega una fila.

> **Alcance.** Este documento usa solo datos que ya existían: la referencia de decisiones y la
> corrida formal `experimento-a-formal`. No hace corridas nuevas. Las series son de
> **evaluación**: se muestran cifras agregadas por rol, nunca frases de decisión ni contenido
> de transcripciones ([ADR 0005](../decisions/0005-adr-development-evaluation-split.md)), y
> nada que identifique a una persona. Cada cifra remite al
> [notebook 38](../../notebooks/38-jss-sesgo-por-rol.ipynb), que es el análisis que la
> respalda.

> **Revisión posterior al preinforme 02.** Esta es la respuesta a la primera observación; el conjunto está en el [avance 22](22-jss-retroalimentacion-preinforme-02.md).

## En una página

- **La pregunta.** En las reuniones del corpus el jefe de proyecto (PM) respalda casi la
  mitad de las decisiones. Eso viene del material: quien preside habla más y cierra las
  discusiones. La pregunta no es si el sistema recupera mucho de lo que dice el PM, sino si
  lo favorece **más de lo que ya lo favorece el material**.
- **La medida.** Es la «amplificación por rol», fijada antes de los datos en el
  [avance 05](05-jss-aspectos-eticos.md) (sección 2). Divide la proporción de un rol entre las
  decisiones que el sistema recupera por su proporción entre las decisiones de la referencia.
  Un valor de 1 significa que el sistema refleja la fuente; por encima de 1 amplifica el rol;
  por debajo, lo subrepresenta. Se lee con un intervalo del 95 %.
- **Resultado.**
  - **PM: amplificación moderada.** El PM tiene el 46,3 % de las decisiones de la
    referencia y el 53,9 % de las que el sistema recupera: una razón de 1,16, con intervalo de
    1,02 a 1,30. El sistema recupera alrededor de un 16 % más de lo que pesa el PM en la fuente.
  - **Diseñador de interfaz (UI): subrepresentado.** Tiene el 15,1 % de la referencia y el
    6,5 % de lo recuperado: una razón de 0,43, con intervalo de 0,23 a 0,66.
  - **Experto en marketing (ME) y diseñador industrial (ID): sin diferencia demostrada.** El
    sistema hereda su peso de la fuente.
- **Qué tan firme es.** La subrepresentación del UI es la más firme: se mantiene con dos de
  los tres análisis más exigentes. La amplificación del PM es frágil: desaparece con
  cualquiera de ellos.
- **Qué significa.** El sistema no crea la jerarquía, pero la acentúa un poco. Sobre todo,
  pierde una parte desproporcionada de lo que decide el diseñador de interfaz.

## 1. Qué pregunta responde y por qué importa

El preinforme 02 tenía las dos mitades de esta pregunta por separado. Por un lado, cuánto
respalda cada rol las decisiones del corpus (sección 4.2). Por otro, qué parte de las
decisiones de cada rol encuentra el sistema (sección 6). El profesor pidió juntarlas: solo
así se puede distinguir el sesgo que ya está en las reuniones del sesgo que agrega el sistema.

La distinción importa para el uso del sistema. Si alguien pregunta qué decidió el equipo y
el sistema solo devuelve lo que dijo quien preside, las personas que propusieron la idea
desaparecen del registro. El sistema no habría creado la jerarquía, pero la habría
amplificado.

## 2. Qué se hizo

- **Los datos.** Las 259 decisiones de la referencia con un rol asignado, en 43 reuniones de
  las 11 series de evaluación, y lo que encontró la corrida formal del Experimento A en sus
  tres repeticiones, con el criterio principal de similitud (0,70). Hay 19 decisiones sin rol
  asignado, que quedan fuera de las dos proporciones.
- **El rol de cada decisión.** Cada decisión se atribuye al rol que la respalda en mayor
  medida, con la regla que ya usaba la referencia. Una decisión respaldada por varios roles
  cuenta una vez.
- **La medida y su lectura.** La amplificación por rol del avance 05, con un intervalo del
  95 % calculado remuestreando 10 000 veces. Si el intervalo contiene el 1, el sistema
  «hereda» el peso de la fuente. Si queda entero sobre 1, lo «amplifica», y si queda entero
  bajo 1, lo «subrepresenta».
- **Análisis de sensibilidad, agregados después del prerregistro.** Son dos lecturas más
  exigentes, que no reemplazan la principal:
  - un intervalo corregido por los cuatro roles (98,75 %), porque se hacen cuatro
    comparaciones a la vez;
  - un remuestreo por reunión, que trata como una unidad todas las decisiones de una misma
    reunión.

## 3. Resultados

### 3.1 Resultado principal

| Rol | En la referencia | En lo recuperado | Razón | Intervalo del 95 % | Veredicto |
|---|---|---|---|---|---|
| Jefe de proyecto (PM) | 46,3 % | 53,9 % | 1,16 | 1,02 a 1,30 | amplifica |
| Experto en marketing (ME) | 18,9 % | 17,2 % | 0,91 | 0,66 a 1,16 | hereda |
| Diseñador de interfaz (UI) | 15,1 % | 6,5 % | 0,43 | 0,23 a 0,66 | subrepresenta |
| Diseñador industrial (ID) | 19,7 % | 22,4 % | 1,14 | 0,88 a 1,42 | hereda |

Visto de otra forma: el sistema encuentra el 34,7 % de las decisiones del PM y el 12,8 % de
las del UI, frente al 29,9 % del total de decisiones con rol asignado (el recall de 0,308 del Experimento A se calcula sobre otra base, que incluye también las decisiones sin rol).

### 3.2 Qué tan firme es cada resultado

| Rol | Corregido por cuatro roles | Por reunión (95 %) | Por reunión, corregido |
|---|---|---|---|
| PM | hereda | hereda | hereda |
| ME | hereda | hereda | hereda |
| UI | subrepresenta | subrepresenta | hereda |
| ID | hereda | hereda | hereda |

- **UI.** La subrepresentación se mantiene con la corrección por los cuatro roles y con el
  remuestreo por reunión. Solo deja de distinguirse de 1 cuando se aplican las dos
  exigencias a la vez.
- **PM.** La amplificación se queda en el límite. Basta cualquiera de las lecturas
  exigentes para que el intervalo incluya el 1. Por eso se informa como una amplificación
  moderada y poco robusta, no como un hallazgo firme.

## 4. Qué significa y sus límites

- **Para la tesis.** El sistema hereda la jerarquía del material y la acentúa ligeramente a
  favor del PM. El efecto más claro es otro: el diseñador de interfaz queda subrepresentado,
  con menos de la mitad del peso que tiene en las reuniones. Esto conecta con la debilidad de
  la extracción (recall de 0,308): lo que se pierde no se pierde por igual entre roles.
- **Límites.**
  - **Se mide por decisión, no por acto.** El 46,3 % del PM se cuenta por decisión, y el
    47,0 % del preinforme por acto de decisión, por eso difieren un poco.
  - **Una decisión, un rol.** Atribuir cada decisión a un solo rol simplifica las
    decisiones compartidas.
  - **Solo la extracción.** Se mide la extracción del Experimento A, no las respuestas.
  - **Descriptivo.** Las series de evaluación ya se habían usado, así que estas cifras
    describen y no confirman una hipótesis.
  - **Solo se publican agregados por rol.**
- **Lo que sigue.** Repetir el análisis con los seis modelos de pago, para ver si un extractor
  más capaz reduce la subrepresentación del UI (issue #339, extensión opcional).
