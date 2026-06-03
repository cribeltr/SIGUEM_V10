# SIGEM · Documentación completa

> Gestión de Equipos Críticos HHHA · Junio de 2026. Reúne la guía sencilla, los diagramas y el anexo de pseudocódigo.

# Parte 1 — Guía de funcionamiento (sin tecnicismos)

# SIGEM · Cómo funciona el programa (guía completa, sin tecnicismos)

> Explicación en lenguaje sencillo de todo lo que hace el programa de Gestión de Equipos Críticos HHHA. Junio de 2026.

## 1. La idea general

![Al registrar un evento, el programa actualiza tres cosas por ti.](diagramas/01_concepto.png)
*Al registrar un evento, el programa actualiza tres cosas por ti.*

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

![Las tres etapas de un caso de reparación.](diagramas/02_correctivo.png)
*Las tres etapas de un caso de reparación.*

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

![Los estados del equipo y qué los hace cambiar.](diagramas/03_estados.png)
*Los estados del equipo y qué los hace cambiar.*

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

![La vida de un registro: borrador, oficial, corregir o anular.](diagramas/04_registro.png)
*La vida de un registro: borrador, oficial, corregir o anular.*

Cuando registras un evento, nace como **borrador**. Cuando ya tiene su documentación de respaldo, se **oficializa**. En cualquier momento puedes **corregirlo** —por ejemplo, cambiar el resultado de una mantención de «C6» a «C3»—: el programa deshace lo anterior y aplica lo nuevo, sin crear duplicados. Si registras una mantención en un mes que ya tenía una, el programa **actualiza la existente** en lugar de duplicarla. Y si un evento se ingresó por error, se **anula**.

## 8. Qué pasa cuando anulas un evento

![Al anular, el programa revierte automáticamente los efectos.](diagramas/05_anular.png)
*Al anular, el programa revierte automáticamente los efectos.*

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


## Vista de conjunto

![Flujo unificado](diagramas/06_flujo_unificado.png)
*Flujo unificado: un evento alimenta el estado, los casos y los pendientes.*

---

# Parte 2 — Anexo técnico: pseudocódigo del núcleo


> Fiel a la lógica real de `src/hhha-core.js` (motor sin DOM). En lenguaje neutro.
> Gestión de Equipos Críticos HHHA · Junio de 2026.

## 0. Entorno y arranque

```text
// El núcleo no toca el navegador directamente: recibe ENV (almacenamiento,
// compresor LZ, parser XLSX) y UI (avisos, confirmaciones) por inyección.
ENV = { storage, compressor, xlsx }
UI  = { notify, confirm, prompt, onChange }

FUNCIÓN bootstrap_datos():
    state ← cargar()
    SI state existe:
        cambios ← limpiar_efectos_anulados()
                + reconstruir_ciclos()        // si el backup no traía ciclos
                + normalizar_tipos_evento()   // etiquetas antiguas
                + normalizar_estado_eventos() // estados deterministas
                + asignar_ids_equipos()
        SI cambios > 0:  guardar(interno)
    SINO:
        state ← init_desde_semilla()
        reconstruir_ciclos();  asignar_ids_equipos()
        PARA cada equipo: recalcular_estado(equipo)
        guardar(interno)
    normalizar_equipos()
    DEVOLVER state
```

## 1. Catálogos y constantes

```text
APP_VERSION = "0.62"
MESES = [Ene..Dic]
EJECUTORES = [ ...11 nombres... ]

TIPOS_EVENTO = [ Solicitud de trabajo, Visita técnica, Orden de Compra,
                 Envío a servicio técnico, Recepción, Reparación,
                 Mantención preventiva ]

CAUSALES = {                              // ¿exige reprogramar en 30 días?
   C1: reprog30=sí,  C2: no, C3: no, C4: no,
   C5: sí, C6: sí, C7: sí, C8: sí }

MAPA_CAUSAL_ESTADO = { C2→en_servicio_tecnico, C3→no_operativo,
                       FS→no_operativo, NU→no_operativo, Baja→baja }

RESULTADOS_MP = { Si, C1..C8, FS, NU, Baja, No }
ESTADOS       = { desconocido, operativo, no_operativo, en_servicio_tecnico, baja }
TIPO_PENDIENTE= { documento_faltante, firma_faltante, reprogramacion,
                  recomendacion_tecnica, pauta_monitoreo, gestion_general, seguimiento }
ESTADO_PEND   = { no_iniciado → en_proceso → cerrado(=Resuelto) }
```

## 2. Modelo de estado

```text
state = {
    equipos[]   : { inv, id, equipo, servicio, ..., estado, estadoDesde, subestado,
                    encargado, notas[], prog{mes→código}, registro{mes→{P,R}}, adjuntos[] }
    eventos[]   : { id, inv, tipo, fecha, fechaReg, resultado, ejecutor, estado,
                    obs, oficial(Sí/No), anulado, folio, nEnvio/nOC/nCotiz, ts }
    ciclos[]    : { id, folio, inv, fechaApertura, fechaCierre,
                    estado(abierto/cerrado/anulado), ingenieroAsignado }
    pendientes[]: { id, inv, tipo, desc, ejecutor, estado, fechaCrea, fechaComp,
                    proxRecord, fechaCierre, seguimientos[], tareas[], eventoOrigen, origen, anulado }
    tareas[]    : { id, pendId, inv, desc, estado(abierto/cerrado) }
    asignacionesMP{ "AAAA-MM" → { inv → ejecutor } }
    conflictos[], importaciones[], contactos[], actividad[], audit[], counters{}, prefs{}
}
```

## 3. Persistencia

```text
FUNCIÓN cargar():
    raw ← ENV.storage.get(STORAGE_KEY);   SI vacío: DEVOLVER nulo
    json ← (raw empieza con "LZv1:") ? descomprimir(raw) : raw
    d ← parse(json)
    DEVOLVER (d.__v ≠ APP_VERSION) ? migrar(d) : d

FUNCIÓN migrar(d):                     // no destructiva
    asegurar estructuras nuevas (conflictos, contactos, prefs, counters...)
    PARA cada pendiente: estado ← normalizar_estado_pend(estado)
    d.__v ← APP_VERSION;  DEVOLVER d

FUNCIÓN persistir():
    payload ← ENV.compressor ? "LZv1:"+comprimir(JSON(state)) : JSON(state)
    intentar ENV.storage.set(STORAGE_KEY, payload) → {ok, bytes | error}

FUNCIÓN guardar(opts):
    state.__updated ← ahora()
    SI no es interno: state.__userActions += 1
    res ← persistir()
    SI no ok:                                   // almacenamiento lleno
        podar conflictos ya resueltos;  res ← persistir()
        SI sigue fallando: UI.notify("Descarga el backup AHORA");  DEVOLVER
    SI cada 10 acciones del usuario: UI.notify("recuerda backup")
    UI.onChange()

FUNCIÓN init_desde_semilla():
    equipos ← SEMILLA.equipos con estado="desconocido"
    eventos ← SEMILLA.eventos con anulado=false
    pendientes ← SEMILLA.pendientes (derivar tipo si falta; expandir tareas inline)
    DEVOLVER { equipos, eventos, ciclos:[], pendientes, tareas, counters, prefs, ... }

FUNCIÓN resetear():
    SI UI.confirm: borrar storage; state ← init_desde_semilla(); guardar()
```

## 4. Utilidades y auditoría

```text
hoy_local()                 → "AAAA-MM-DD" en hora local (no UTC)
agregar_dias(fecha, n)      → fecha + n días
dias_entre(a, b)            → días enteros (b − a)
get_pref/set_pref(k, v)     → preferencias en state.prefs

FUNCIÓN audit(entidad, id, campo, antes, despues):
    state.audit.push({ id, entidad, campo, antes, despues, usuario, ts })
```

## 5. Consultas

```text
equipo(inv)             → primer equipo con ese inventario
eventos_de(inv)         → eventos NO anulados del equipo, ordenados por fecha
pendientes_de(inv)      → pendientes NO anulados del equipo
ciclos_abiertos_de(inv) → ciclos del equipo en estado "abierto"
ultima_gestion(eq)      → fecha+texto del último movimiento del equipo
```

## 6. Motor de estados

```text
FUNCIÓN estado_MP_desde_resultado(r):
    SEGÚN MAPA_CAUSAL_ESTADO[r]:
        en_servicio_tecnico → "en servicio técnico"
        no_operativo        → "no operativo"
        baja                → "baja"
        (ninguno)           → "operativo"

FUNCIÓN estado_MP(resultado, estadoSi):       // estado que declara una MP
    SI resultado = "Si":
        DEVOLVER (estadoSi = "no operativo") ? "no operativo" : "operativo"
    DEVOLVER estado_MP_desde_resultado(resultado)

FUNCIÓN recalcular_estado(eq):                // DETERMINISTA, desde los eventos
    evs ← eventos_de(eq.inv)                  // recorrido del más nuevo al más viejo
    SI existe MP con resultado="Baja":  eq.estado ← "baja";  DEVOLVER
    PARA ev DESDE el más reciente:
        SI ev es MP Y ev.resultado:
            SI "Si": eq.estado ← (ev.estado="no operativo")?no_operativo:operativo; DEVOLVER
            SI MAPA_CAUSAL_ESTADO[ev.resultado]: eq.estado ← ese valor; DEVOLVER
            SINO continuar                     // C1, C4–C8: no declara estado
        SINO SI ev.estado:  eq.estado ← normalizar(ev.estado);  DEVOLVER
    eq.estado ← inferir_de_matriz(eq)  ó  "operativo"

FUNCIÓN mp_estado_mes(eq, año, mes):           // para la matriz/cumplimiento
    r ← resultado_MP_mes(eq, año, mes)          // del evento MP o de registro[mes].R
    SI r="Si":"ejecutada" · SI r∈C1..C8:"reprogramada" · SI r:"otro" · SINO:"pendiente"
```

## 7. Ciclos correctivos

```text
FUNCIÓN abrir_ciclo(folio, inv, fecha, ingeniero, desc):
    SI ya hay ciclo abierto del inv: SI no UI.confirm("¿abrir otro?"): DEVOLVER nulo
    crear ciclo { folio, inv, fechaApertura=fecha, estado="abierto", ingeniero }
    audit("ciclo", ..., null, "abierto")

FUNCIÓN cerrar_ciclo(folio, fecha, motivo):
    c ← ciclo por folio;  c.estado ← "cerrado";  c.fechaCierre ← fecha; c.motivo ← motivo

FUNCIÓN cerrar_ciclo_manual(c, motivo):        // requiere justificación
    SI no motivo: DEVOLVER error;  cerrar_ciclo(c.folio, hoy, motivo); guardar()

FUNCIÓN reconstruir_ciclos():                  // solo si state.ciclos está vacío
    PARA cada Solicitud no anulada: crear ciclo abierto (si no existe)
    PARA cada Reparación/Recepción/Visita correctiva con estado="operativo":
        cerrar el ciclo abierto correspondiente (por folio o por equipo)
```

## 8. Efectos de un evento + pendiente automático

```text
FUNCIÓN aplicar_efectos(ev):
    eq ← equipo(ev.inv);  SI no existe: DEVOLVER
    SI ev.estado:                              // (a) estado declarado
        eq.estado ← normalizar(ev.estado);  eq.estado_desde ← ev.fecha
    SI ev.tipo = "Solicitud de trabajo":       // (b) abre caso
        abrir_ciclo(ev.folio, ev.inv, ev.fecha, ev.ejecutor, ev.obs)
    SINO SI ev.tipo ∈ {Reparación, Recepción, Visita correctiva} Y ev.estado="operativo":
        cerrar el ciclo abierto (por folio o por equipo)        // (b) cierra caso
    SI ev.tipo = "Mantención preventiva":      // (c) MP
        eq.registro[mes(ev.fecha)].R ← ev.resultado
        SI ev.resultado ∈ {C1..C8}:
            vence ← (reprog30[ev.resultado]) ? hoy+30 : ninguno
            crear_pendiente_auto("reprogramacion", desc, vence, origen=ev.id)
            marcar "R" en el mes SIGUIENTE (si está vacío)
        SI ev.resultado = "NU":  crear_pendiente_auto("gestion_general","Localizar equipo")
        SI ev.resultado = "Baja": eq.estado ← "baja"; eq.estado_desde ← ev.fecha

FUNCIÓN crear_pendiente_auto(tipo, desc, ejecutor, eventoOrigen, fechaComp):
    crear pendiente { estado="no_iniciado", origen="auto_mp_causal", eventoOrigen, fechaComp }
```

## 9. Operaciones de Mantención Preventiva

```text
FUNCIÓN aviso_MP_sin_programacion(eq, fecha):  // null si OK; texto si el mes no estaba programado

FUNCIÓN registrar_MP(d):                        // d={inv,fecha,resultado,ejecutor,obs,estadoSi,forzar}
    validar equipo, fecha, ejecutor
    SI no forzar Y aviso_MP_sin_programacion(eq, d.fecha): DEVOLVER requiere_confirmación
    ev ← MP { estado=estado_MP(d.resultado,d.estadoSi), oficial="No", anulado=false }
    push ev;  aplicar_efectos(ev);  fijar_responsable_del_mes(inv, fecha, ejecutor)
    guardar();  DEVOLVER ok(ev)

FUNCIÓN corregir_MP(ev, d):                     // p. ej. C6 → C3, en sitio
    revertir_efectos_MP(ev)
    ev.resultado ← d.resultado;  ev.fecha ← d.fecha ó ev.fecha
    ev.estado    ← estado_MP(d.resultado, d.estadoSi)
    aplicar_efectos(ev);  recalcular_estado(equipo(ev.inv))
    fijar_responsable_del_mes(...);  guardar()

FUNCIÓN revertir_efectos_MP(ev):                // NO toca el estado (lo hace recalcular_estado)
    anular pendientes auto creados por ev (origen=auto, no cerrados)
    SI ev.resultado ∈ C1..C8: quitar la marca "R" del mes siguiente (si la puso esta MP)
    R del mes ← resultado de otra MP no anulada del mismo mes  ó  borrar

FUNCIÓN registrar_MP_masiva(d):                 // d={invs[],fecha,resultado,ejecutor,omitirDuplicados}
    PARA cada inv:
        SI omitirDuplicados Y ya hay MP ese mes: omitidos++; continuar
        registrar_MP({...d, inv, forzar=sí})
    DEVOLVER { creados, omitidos, errores }

FUNCIÓN consolidar_MP_duplicadas():             // deja una por equipo+mes
    agrupar MP no anuladas por (inv, año-mes)
    PARA cada grupo con ≥2: ordenar por (oficial, fecha, id);
        anular_evento(todas menos la mejor)
    recalcular_estado de todos
```

## 10. Operaciones de eventos

```text
FUNCIÓN crear_evento(d):
    validar equipo y fecha
    SI d.tipo = "MP":                           // antiduplicado
        existente ← MP del mismo mes;  SI existe: DEVOLVER corregir_MP(existente, d)
    SI d.tipo = "MP" Y mes sin programación Y no forzado: DEVOLVER requiere_confirmación
    ev ← nuevo evento { oficial="No", anulado=false, ts=ahora }
    SI MP: ev.estado ← estado_MP(...)  ; SINO SI Solicitud: ev.estado ← "no operativo"
    push ev;  aplicar_efectos(ev);  SI MP: fijar_responsable_del_mes(...)
    guardar();  DEVOLVER ok(ev)

FUNCIÓN oficializar_evento(ev):     ev.oficial ← "Sí";  guardar()
FUNCIÓN editar_evento(ev, cambios): // fecha/obs/ejecutor/oficial + campos informativos
    NO toca estado ni resultado (esos cambian por su propio flujo);  guardar()

FUNCIÓN anular_evento(ev, motivo):              // MOTOR DE REVERSIÓN
    ev.anulado ← sí;  ev.motivo ← motivo;  revertidos ← []
    SI MP con resultado: limpiar R del mes (o tomar de otra MP no anulada)
    recalcular_estado(equipo(ev.inv))
    SI ev = Solicitud que abrió caso Y no quedan otros correctivos: caso ← "anulado"
    SI ev = cierre operativo Y no hay otro cierre: caso ← "abierto" (reabrir)
    SI MP con causal C1..C8: anular sus pendientes auto abiertos
    guardar();  DEVOLVER revertidos
```

## 11. Pendientes, tareas y seguimientos

```text
FUNCIÓN crear_pendiente(d):                     // manual
    validar equipo y descripción
    crear { estado="no_iniciado", origen="manual", seguimientos:[], tareas:[] };  guardar()

FUNCIÓN cambiar_estado_pend(p, nuevo):
    p.estado ← nuevo
    SI nuevo="cerrado": SI no p.fechaCierre: p.fechaCierre ← hoy
    SINO p.fechaCierre ← nulo                    // reabrir limpia el cierre
    guardar()

FUNCIÓN actualizar_pendiente(p, cambios):       // tipo/estado/ejecutor/desc/fechas
    aplicar cambios; (cerrado⇒fechaCierre; reabierto⇒limpiar);  guardar()

FUNCIÓN cerrar_pendiente(p, comentario):
    p.estado ← "cerrado";  p.fechaCierre ← hoy;  SI comentario: agregar seguimiento "Cierre: ..."

FUNCIÓN anular_pendiente(p):        p.anulado ← sí;  guardar()
FUNCIÓN agregar_seguimiento(p, txt): p.seguimientos.push({autor, fecha, texto})
FUNCIÓN agregar_tarea(p, desc):     crear tarea {estado="abierto"}; p.tareas.push(id)

FUNCIÓN toggle_tarea(t, cerrada):
    t.estado ← cerrada ? "cerrado" : "abierto"
    DEVOLVER { todasCerradas }   // si todas las hermanas están cerradas, la UI ofrece cerrar el pendiente

FUNCIÓN registrar_gestion_equipo(d):            // seguimiento de equipo caído
    p ← pendiente abierto del equipo  ó  crear_pendiente(tipo="seguimiento")
    agregar_seguimiento(p, "Contacto · Estado reportado · texto")
    SI p.estado="no_iniciado": p.estado ← "en_proceso"
    SI d.proxRecord: p.proxRecord ← d.proxRecord
    guardar()
```

## 12. Equipo

```text
asignar_encargado(eq, persona)
agregar_nota_equipo(eq, texto)

FUNCIÓN dar_de_baja(eq, motivo):
    SI no motivo: DEVOLVER error
    crear evento MP { resultado="Baja", estado="baja", oficial="Sí" }
    eq.registro[mes_actual] ← { R:"Baja" };  borrar meses posteriores
    eq.estado ← "baja"
    PARA cada ciclo ABIERTO del equipo:  cerrar_ciclo(motivo="Baja del equipo")
    PARA cada pendiente NO cerrado:      cerrar (seguimiento "cerrado por baja")
    guardar()
```

## 13. Contactos del servicio

```text
get_contactos() / contactos_de_servicio(servicio)    // del servicio + los generales
agregar_contacto(c) / actualizar_contacto(id,campos) / eliminar_contacto(id)
```

## 14. Conciliación con el maestro (Excel)

```text
FUNCIÓN parsear_maestro(archivo):
    leer hojas "PMP_AAAA" (programación P) y "Registro_MP-AAAA" (pares P/R por mes)
    DEVOLVER { pmp: {inv→prog}, reg: {inv→{mes→{P,R}}} }

FUNCIÓN comparar_maestro(parsed, importacionId):
    // 1) equipos NUEVOS (en maestro, no en programa)   → conflicto "equipo_nuevo"
    // 2) equipos FALTANTES (en programa, no en maestro) → conflicto "equipo_faltante"
    // 3) diferencias por celda P y R:
    PARA cada equipo, cada mes:
        SI coincide: (si es R válida) oficializar_MP_mes_por_maestro(...)
        SI programa vacío Y maestro con valor: AUTO-COMPLETAR
            SI es R del catálogo MP y no hay evento ese mes: crear EVENTO SINTÉTICO (oficial)
        SINO: registrar conflicto "mp_diferencia"
    DEVOLVER { conflictos, autoCompletados, eventosSinteticos, oficializados }

FUNCIÓN oficializar_MP_mes_por_maestro(inv, año, mes, resultadoMaestro):
    PARA cada MP no anulada de ese inv/mes cuyo resultado COINCIDE y está en borrador:
        ev.oficial ← "Sí"                       // solo confirma; no sobrescribe

FUNCIÓN resolver_conflicto(c, accion, valorManual):   // aceptar_maestro | manual | mantener_programa | posponer
    SI c es "mp_diferencia":
        SI aceptar_maestro Ó manual:
            escribir el valor (P en prog, R en registro)
            SI es R válida:
                anular las MP del mes que DIFIEREN del valor
                SI ya hay una que coincide: oficializarla   SINO: crear evento sintético + aplicar_efectos
        SI mantener_programa: conservar lo de la app (oficializar si la R coincide)
        marcar c.estado = resuelto_*/pospuesto
    SI c es "equipo_nuevo" Y aceptar_maestro:  ALTA del equipo (prog/registro del maestro)
    SI c es "equipo_faltante" Y aceptar_maestro: BAJA del equipo en el programa
    guardar()
```

## 15. Export / Import

```text
exportar_backup_JSON()         → JSON(state)            // la descarga la hace la UI
FUNCIÓN importar_backup(data):
    SI falta data.__v: DEVOLVER error
    state ← migrar(data);  fusionar actividad (telemetría append-only)
    normalizar_equipos(); reconstruir_ciclos(); normalizar_tipos_evento();
    normalizar_estado_eventos(); asignar_ids_equipos();  guardar()

construir_asignacion_MP(año, mes)   → planilla {header, filas} de responsables del mes
procesar_plantilla_MP(filas, año, mes) → carga state.asignacionesMP (valida inv y ejecutor)
mapear_evento_fila(ev)              → fila plana para exportar a Excel/CSV
```

## 16. Normalizadores de consistencia (migración/arranque)

```text
limpiar_efectos_anulados()   → borra R huérfanas, recalcula estados, anula ciclos/pendientes sin respaldo
normalizar_tipos_evento()    → unifica etiquetas antiguas ("Serv. Técnico" → "servicio técnico")
normalizar_estado_eventos()  → corrige estados DETERMINISTAS (MP causal, Solicitud, Envío) y recalcula
asignar_ids_equipos()        → ID correlativo persistente por equipo
consolidar_MP_duplicadas()   → una MP por equipo y mes
oficializar_todos_borradores() → marca todos los eventos en borrador como oficiales
```

## 17. Invariantes garantizadas

```text
1. equipo.estado  ==  recalcular_estado(equipo)         (siempre derivado, determinista)
2. IDs de evento y de pendiente únicos
3. ningún ciclo "abierto" con el equipo operativo ni en baja
4. MP con causal determinista (C2/C3/FS/NU/Baja) ⇒ estado coherente
5. pendiente cerrado ⇒ tiene fechaCierre;  reabierto ⇒ se limpia
6. una sola MP vigente por equipo y mes
7. anular un evento ⇒ revierte TODOS sus efectos (R, estado, ciclo, pendientes auto)
```

## Alcance

Esto cubre **todo el núcleo de negocio** (`hhha-core.js`). Quedan fuera, por ser otra capa:

- **`ui/app.js`** — presentación: router, tablas con filtros, ficha de 3 pestañas, command palette y la **regla de los 3 días** (priorización de pendientes), grabación de sesión.
- **`apps-script/Code.gs`** — backend opcional: `apiSave` / `apiRead` al Google Sheet (estado comprimido + hojas legibles) y adjuntos en Drive.
