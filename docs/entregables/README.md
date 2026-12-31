# docs/entregables/

Lo que **efectivamente se entrega** al curso: guiones de video, contenido de presentaciones,
informes enviados, y cualquier documento que salga del repositorio hacia la universidad.

## La diferencia con `avances/`

| | [`../avances/`](../avances/) | `entregables/` (aquí) |
|---|---|---|
| **Qué es** | El contenido del proyecto | Lo que se envía |
| **Cambia** | Sí, a medida que el proyecto avanza | No: se congela al entregar |
| **Versionado** | Cabecera de versión + historial de cambios | Cabecera de versión + historial de cambios, más la fecha de envío |
| **Ejemplos** | Problema, objetivos, metodología | Guion de video, presentación, informe |

Un entregable **se construye a partir de los avances**, no al revés. Si al preparar una
presentación descubres que un objetivo está mal redactado, el arreglo va en
[`../avances/03-jss-objetivos.md`](../avances/03-jss-objetivos.md) —subiendo su versión— y
recién después se refleja aquí.

## La regla que hace que esto funcione

**Ninguna cifra se calcula en un entregable.** Todo número que aparezca en un guion o una
presentación tiene que existir en un notebook que lo reproduzca
([`../../CONTRIBUTING.md`](../../CONTRIBUTING.md) §7.1). Un entregable que cita una cifra que
ningún notebook respalda es una afirmación sin evidencia, y en una defensa eso se nota.

Cuando un entregable se envía, la cifra que contiene queda fija. Si después esa cifra se
corrige, hay que saber dónde quedó publicada la versión vieja — por eso los entregables se
conservan aquí en vez de sobrescribirse.

## Convención de nombres

```
NN-{iniciales}-{nombre}.md
```

Las iniciales de cada autor están en la tabla de
[`../../CONTRIBUTING.md`](../../CONTRIBUTING.md) §1. Conviene que el nombre diga qué es y
para cuándo, por ejemplo `04-jss-guion-video-semana8.md`.

Cada entregable debería abrir declarando: **a qué entrega corresponde, en qué fecha se envió,
en qué versión está y de qué versión de los avances se construyó.** Eso último es lo que permite, meses después,
saber qué sabíamos cuando lo entregamos.

## Versiones

Cada entregable lleva una fila **Versión** en su cabecera y una sección **Historial de
versiones**, con la misma regla que los avances: un cambio de redacción sube el decimal
(1.0 → 1.1); un cambio que altera una cifra, un objetivo o una decisión sube el entero
(1.x → 2.0). El historial nunca se reescribe: se agrega una fila.

Antes del envío, un entregable puede cambiar y cada cambio sube su versión. Después del
envío queda congelado: solo se admiten correcciones de ruta en enlaces que dejaron de
existir, sin tocar la prosa, y también suben el decimal. Así la versión dice, de un vistazo,
si lo que está en el repositorio es exactamente lo que se entregó.

Si después de la entrega conviene volver a escribir un entregable, por ejemplo porque la
retroalimentación mostró que no se entendió, no se edita el archivo congelado: se crea uno
nuevo con el sufijo `-v2` (`04-jss-guion-video-semana8-v2.md`), que declara en su cabecera que
no fue enviado y de qué versión de los avances se construyó. Esa versión de estudio es la base
de las próximas presentaciones; la entregada sigue siendo el registro de lo que se envió.

## Carpetas de apoyo

| Carpeta | Contenido |
|---|---|
| [`figuras/`](figuras/) | Cinco PNG del video de avance #1 de AFG2, exportados por el [notebook 11](../../notebooks/11-jss-figuras-video-eda.ipynb): `eda-estructura-de-los-datos.png`, `eda-decisiones-por-posicion.png`, `eda-decisiones-sin-evidencia-por-posicion.png`, `eda-filtro-segun-longitud-de-frase.png` y `eda-embudo-del-filtro-lexico.png`. Las de videos posteriores llevan otro prefijo; las `final-*` de la presentación final de AFG2 salen del [notebook 41](../../notebooks/41-jss-figuras-video-final.ipynb) |

## Estado

| Entregable | Archivo | Estado |
|---|---|---|
| Video de avance #1 (semana 2) | [`00-jss-guion-video-semana2.md`](00-jss-guion-video-semana2.md) | Enviado el 2026-09-28; congelado |
| Video de avance #2 (semana 3) | [`01-jss-guion-video-semana3.md`](01-jss-guion-video-semana3.md) | Enviado el 2026-09-28; congelado |
| Presentación formal del problema (semana 4) | [`02-jss-informe-semana4.md`](02-jss-informe-semana4.md) | Enviado el 2026-09-28; congelado |
| Video de avance #3 (semana 7): propuesta metodológica + datos disponibles | [`03-jss-guion-video-semana7.md`](03-jss-guion-video-semana7.md) | Enviado el 2026-09-28; congelado |
| Presentación final (semana 8) | [`04-jss-guion-video-semana8.md`](04-jss-guion-video-semana8.md) | Enviado el 2026-09-28; congelado |
| Presentación final (semana 8), versión de estudio | [`04-jss-guion-video-semana8-v2.md`](04-jss-guion-video-semana8-v2.md) | Versión de estudio posterior a la entrega; no enviada |
| Video de avance #1 de AFG2 (semana 2): análisis exploratorio | [`05-jss-guion-video-afg2-semana2.md`](05-jss-guion-video-afg2-semana2.md) | Borrador v1.4; envío pendiente |
| Video de avance #2 de AFG2 (semana 4): modelado de datos | [`06-jss-guion-video-afg2-semana4.md`](06-jss-guion-video-afg2-semana4.md) | Borrador v2.0; envío pendiente |
| Video de avance #3 de AFG2 (semana 7): resultados preliminares | [`07-jss-guion-video-afg2-semana7.md`](07-jss-guion-video-afg2-semana7.md) | Borrador v1.3, envío pendiente |
| Presentación final de AFG2 (semana 8) | [`08-jss-guion-video-afg2-semana8.md`](08-jss-guion-video-afg2-semana8.md) | Borrador v1.3, propuesta de ajustes en revisión; envío pendiente |
| Presentación final de AFG3 (video de 16:00; máximo del curso 18:00) | [`09-jss-guion-video-afg3-final.md`](09-jss-guion-video-afg3-final.md) | Borrador v1.1, para revisión del equipo; envío pendiente |

Todos los entregables de AFG1 se enviaron el 2026-09-28. La versión de estudio del guion de
la semana 8 recoge la retroalimentación de la revisión entre equipos y es el punto de partida
de las presentaciones de los cursos siguientes.
