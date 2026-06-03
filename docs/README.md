# Documentación · SIGEM

Documentación funcional de la app **Gestión de Equipos Críticos HHHA**.

## Documento principal

- **[documentacion-completa.md](documentacion-completa.md)** · **[.docx](documentacion-completa.docx)** — todo en uno: guía sencilla + diagramas + anexo de pseudocódigo.

## Para reconstruir el programa con una IA

- **[especificacion-construccion.md](especificacion-construccion.md)** · **[.docx](especificacion-construccion.docx)** — brief funcional para que una IA recree la **lógica** (sin la interfaz): modelo de datos con tipos, catálogos, reglas, operaciones, conciliación, contrato del backend, invariantes y **casos de prueba**.
- **[ejemplos/maestro-ejemplo.xlsx](ejemplos/maestro-ejemplo.xlsx)** — formato real del archivo maestro de conciliación (hojas `PMP_AAAA` y `Registro_MP-AAAA`).

## Por separado

| Documento | Para quién | Formatos |
|---|---|---|
| Guía de funcionamiento (sin tecnicismos) | Uso operativo | [.md](guia-no-tecnica.md) · [.docx](guia-no-tecnica.docx) |
| Pseudocódigo del núcleo | Perfil técnico | [.md](pseudocodigo.md) · [.docx](pseudocodigo.docx) |

## Diagramas

En [`diagramas/`](diagramas/):

| Archivo | Muestra |
|---|---|
| `01_concepto.png` | Qué hace un evento (3 efectos) |
| `02_correctivo.png` | El camino de una reparación |
| `03_estados.png` | Los estados del equipo |
| `04_registro.png` | Vida de un registro (borrador → oficial → anular) |
| `05_anular.png` | Qué revierte una anulación |
| `06_flujo_unificado.png` | Vista única: evento → estado, casos y pendientes |

## Reproducir

Los `.png` y los `.docx` son generados. Las fuentes editables son los `.md` y los scripts de
[`_fuentes/`](_fuentes/) (requieren `python3` con `matplotlib` y `python-docx`):

```bash
python3 docs/_fuentes/generar-diagramas.py            # 01–05
python3 docs/_fuentes/generar-diagrama-unificado.py   # 06
python3 docs/_fuentes/generar-documento-combinado.py  # documentacion-completa.docx/.md
```
