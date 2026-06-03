# SIGEM · Cómo funciona el programa (guía completa, sin tecnicismos)

> Explicación en lenguaje sencillo de todo lo que hace el programa de Gestión de Equipos Críticos HHHA. Junio de 2026.

## 1. La idea general

El programa lleva el control diario de los equipos biomédicos. Tú solo **registras lo que pasa** con cada equipo (una mantención, una falla, un envío a reparación, una recepción…). A partir de eso, el programa **mantiene solo** tres cosas: el **estado** de cada equipo, los **casos de reparación** abiertos y las **tareas pendientes**. Nunca tienes que escribir el estado a mano: el programa lo deduce de lo que registras.

## 2. Qué información maneja

- **Equipos:** cada aparato, con sus datos (servicio, ubicación, marca, modelo…), su estado actual, su programación anual de mantenciones, sus notas y sus archivos adjuntos.
- **Eventos:** cada hecho que registras sobre un equipo (mantención, visita, falla, etc.).
- **Casos de reparación:** agrupan todo el trabajo para dejar operativo un equipo con falla (también llamados “ciclos correctivos”).
- **Pendientes:** tareas de seguimiento, con sus subtareas y su historial de gestiones.
- **Contactos:** las personas de cada servicio clínico (encargado, supervisor, jefe).

## 3. Los tipos de evento

Hay siete. Seis describen el camino de una reparación (cuando un equipo falla) y uno es el mantenimiento programado.

| Tipo de evento | Para qué sirve | Qué provoca |
|---|---|---|
| Solicitud de trabajo | Se reporta que un equipo tiene una falla. | Abre un caso de reparación; el equipo queda «No operativo». |
| Visita técnica | El técnico revisa el equipo (para diagnosticar o reparar). | Si es correctiva y deja el equipo operativo, cierra el caso. |
| Orden de compra | Gestión de compra de repuestos o de un servicio. | Queda registrada dentro del caso. |
| Envío a servicio técnico | El equipo sale del hospital a reparación externa. | El equipo pasa a «En servicio técnico». |
| Recepción | El equipo regresa al hospital. | Si vuelve operativo, cierra el caso. |
| Reparación | Se repara el equipo. | Cierre típico del caso; el equipo queda «Operativo». |
| Mantención preventiva | Mantenimiento programado del equipo. | Su resultado define qué pasa (ver sección 5). |

## 4. Cuando un equipo falla: el camino de una reparación

Todo el trabajo se agrupa en un **caso**. Empieza con una **Solicitud de trabajo** (se abre el caso y el equipo queda «No operativo»), sigue con las **gestiones** (visita, orden de compra, envío y recepción) y termina cuando el equipo vuelve a estar operativo, normalmente con una **Reparación** o una **Recepción** (ahí el caso se cierra).

Un equipo solo debería tener un caso abierto a la vez; si intentas abrir otro, el programa te lo advierte.

## 5. La mantención preventiva y sus resultados

La mantención preventiva es el mantenimiento programado de cada equipo. Al registrarla indicas un **resultado**, y ese resultado define qué pasa con el equipo y si se genera alguna tarea. «Si» significa que se realizó; los códigos C1 a C8 son las causales por las que no se pudo hacer y obligan a reprogramarla.

| Resultado | Qué significa | Estado del equipo | Tarea que genera |
|---|---|---|---|
| Si | La mantención se realizó. | Operativo (o No operativo si se indica). | — |
| C1 | No se pudo desocupar el equipo del paciente. | No cambia. | Reprogramar dentro de 30 días. |
| C2 | Equipo en servicio técnico. | En servicio técnico. | Reprogramar al reintegrarse. |
| C3 | No operativo, espera de repuestos. | No operativo. | Reprogramar al reintegrarse. |
| C4 | Equipo en préstamo a otro hospital. | No cambia. | Reprogramar al reintegrarse. |
| C5 | No hay horas del funcionario (carga laboral). | No cambia. | Reprogramar dentro de 30 días. |
| C6 | No hay disponibilidad del servicio técnico externo. | No cambia. | Reprogramar dentro de 30 días. |
| C7 | Ausencia del funcionario por más de 15 días. | No cambia. | Reprogramar dentro de 30 días. |
| C8 | Contingencia hospitalaria. | No cambia. | Reprogramar dentro de 30 días. |
| FS | Equipo fuera de servicio. | No operativo. | — |
| NU | Equipo no ubicado. | No operativo. | «Localizar equipo». |
| Baja | El equipo se retira de servicio. | Baja. | Cierra casos y tareas del equipo. |
| No | La mantención no se realizó. | No cambia. | — |

Además, al registrar una causal C1–C8 el programa marca el mes siguiente como reprogramado en la programación anual.

## 6. Cómo se decide el estado del equipo

Cada equipo está siempre en uno de cuatro estados, y el programa lo **deduce automáticamente**:

- Primero, si alguna mantención lo dio de **baja**, manda la baja (tiene prioridad sobre todo).
- Si no, toma el **último hecho relevante** que registraste.
- Si ningún hecho lo indica, lo **deduce de la programación** del año.
- Si tampoco, lo deja en **Operativo** por defecto.

Los cuatro estados:

- **Operativo:** funciona con normalidad y puede usarse.
- **No operativo:** tiene una falla y no puede usarse.
- **En servicio técnico:** salió del hospital a reparación externa.
- **Baja:** se retiró de servicio de forma definitiva.

## 7. Borrador, oficial, corregir y anular

Cuando registras un evento, nace como **borrador**. Cuando ya tiene su documentación de respaldo, se **oficializa**. En cualquier momento puedes **corregirlo** —por ejemplo, cambiar el resultado de una mantención de «C6» a «C3»—: el programa deshace lo anterior y aplica lo nuevo, sin crear duplicados. Si registras una mantención en un mes que ya tenía una, el programa **actualiza la existente** en lugar de duplicarla. Y si un evento se ingresó por error, se **anula**.

## 8. Qué pasa cuando anulas un evento

Anular no es solo marcar el evento: el programa **deshace todo** lo que ese evento había provocado:

- Borra el resultado de la mantención del mes (o toma otra mantención válida del mes).
- Vuelve a calcular el estado del equipo.
- Anula o reabre el caso de reparación, según corresponda.
- Cancela las tareas que ese evento había creado.

Por eso es seguro corregir errores: no quedan rastros incorrectos.

## 9. Dar de baja un equipo

Al dar de baja un equipo, el programa registra la baja, deja el equipo en **«Baja»**, **cierra los casos de reparación abiertos** y **cierra sus tareas pendientes**, y limpia los meses siguientes de la programación. Un equipo en baja no puede tener trabajos en curso.

## 10. Cómo se siguen los pendientes

Los pendientes son tareas de seguimiento. Nacen **a mano** (las creas tú) o **solas** (por ejemplo, “reprogramar” o “localizar equipo”). Avanzan por tres estados: **no iniciado → en proceso → resuelto** (y se pueden reabrir; al reabrir se limpia la fecha de cierre). Cada pendiente puede tener **subtareas** (al marcarlas todas, el programa ofrece cerrarlo) y un **historial de gestiones**.

- **Regla de los 3 días:** un pendiente sin avance durante 3 días o más sube al inicio con un recordatorio («recuérdale a…»), y puedes delegar o enviar recordatorios en lote por responsable.
- **Registrar una gestión** sobre un equipo caído deja constancia de a quién se contactó y qué se reportó, y fija el próximo recordatorio para que el equipo no quede sin seguimiento.

## 11. Contactos del servicio

El programa guarda las personas de cada servicio clínico (encargado de equipos, supervisor, jefe). Al ver un equipo, muestra los contactos de su servicio más los contactos generales, para saber a quién acudir.

## 12. Cuadrar con el archivo maestro (Excel)

Puedes importar el Excel oficial de mantenciones (con la programación y el registro del año). El programa lo **compara** con lo que tiene y:

- **Completa** automáticamente lo que esté vacío en el programa.
- **Confirma como oficial** lo que coincide.
- **Marca las diferencias** para que tú decidas.
- Detecta **equipos nuevos** (están en el Excel pero no en el programa) y **equipos faltantes** (están en el programa pero no en el Excel).

Para cada diferencia eliges una opción: **aceptar el Excel**, **escribir un valor a mano**, **mantener lo del programa**, o **posponer**. Un equipo nuevo se da de alta; un equipo que ya no está en el Excel se da de baja.

## 13. Respaldos, exportaciones e importaciones

- **Respaldo principal:** la planilla de Google (si la conectas), que se guarda en cada cambio.
- **Respaldo de emergencia:** un archivo que descargas y puedes volver a cargar; importar un respaldo **fusiona** la información sin perder lo que ya tenías.
- **Exportar a Excel:** desde cada vista (respeta el filtro que tengas puesto).
- **Plantilla de responsables:** puedes descargar y subir la planilla con el responsable de la mantención de cada mes.

## 14. Dónde se guardan los datos y la puesta a punto al abrir

El programa guarda todo **automáticamente** en el propio navegador (comprimido, funciona sin internet) y, si lo conectas, en una **planilla de Google** con hojas legibles (Inventario, Pendientes, Bitácora, un “Registro” ordenado por fecha de creación…) y los archivos adjuntos en **Google Drive**.

Cada cierto número de cambios te **recuerda descargar un respaldo**; si el espacio del navegador se llena, libera lo más antiguo y te avisa. Al abrir, el programa hace una **puesta a punto**: revisa y corrige inconsistencias heredadas (etiquetas antiguas, estados, duplicados) para que todo quede coherente.

## 15. Las garantías del programa

- El estado de un equipo **siempre refleja lo registrado** (se recalcula solo).
- **No hay casos de reparación abiertos** en equipos operativos o dados de baja.
- **Una sola mantención** por equipo y por mes.
- **Anular deshace siempre** todos los efectos.
- Un pendiente resuelto queda con su fecha de cierre; si se reabre, se limpia.

## 16. Qué cubre esta guía

Esto describe **cómo funciona el programa** (su lógica). La **apariencia** (pantallas, tablas, atajos de teclado) y la **conexión opcional** con Google Sheet y Drive son partes complementarias que no cambian estas reglas.
