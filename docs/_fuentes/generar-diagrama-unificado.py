#!/usr/bin/env python3
# Diagrama UNICO: flujo unificado (eventos -> estado, casos, pendientes)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.family"] = "DejaVu Sans"
OUT = "/tmp/sigem_doc/06_flujo_unificado.png"

AZUL   = ("#DCEBF7", "#2E6DA4", "#173A5E")
VERDE  = ("#D7F0DB", "#2E8B57", "#1E5E3A")
ROJO   = ("#F8D7DA", "#C0392B", "#7B241C")
NARANJ = ("#FCE8CF", "#E08E0B", "#8A5208")
GRIS   = ("#E2E3E5", "#6C757D", "#3B4148")
NEUTRO = ("#EEF1F4", "#8895A7", "#3A4250")
AMAR   = ("#FCF3CF", "#C9A227", "#7D6608")

def box(ax, x, y, w, h, text, color, fs=10, bold=False, ha="center"):
    fc, ec, tc = color
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.015,rounding_size=0.10",
                 linewidth=1.6, edgecolor=ec, facecolor=fc))
    if ha == "center":
        ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fs,
                color=tc, weight="bold" if bold else "normal", linespacing=1.35)
    else:
        ax.text(x+0.22, y+h/2, text, ha="left", va="center", fontsize=fs,
                color=tc, weight="bold" if bold else "normal", linespacing=1.45)

def arrow(ax, x1, y1, x2, y2, text=None, color="#4A4A4A", fs=8.5, rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                 mutation_scale=16, linewidth=1.7, color=color,
                 shrinkA=2, shrinkB=2, connectionstyle=f"arc3,rad={rad}"))
    if text:
        ax.text((x1+x2)/2, (y1+y2)/2, text, ha="center", va="center", fontsize=fs,
                color=color, bbox=dict(boxstyle="round,pad=0.16", fc="white",
                ec="none", alpha=0.95))

fig, ax = plt.subplots(figsize=(13, 10.6))
ax.set_xlim(0, 13); ax.set_ylim(0, 10.6); ax.set_aspect("equal"); ax.axis("off")

ax.text(6.5, 10.25, "SIGEM · Flujo unificado:  un EVENTO alimenta el estado, los casos y los pendientes",
        ha="center", va="center", fontsize=13, weight="bold", color="#173A5E")

# Entrada
box(ax, 4.8, 9.5, 3.4, 0.62, "Registras un EVENTO", AZUL, 11.5, bold=True)

# Cabeceras de carril
box(ax, 0.4, 8.65, 5.7, 0.5, "FLUJO CORRECTIVO  ·  equipo con falla", NEUTRO, 10.3, bold=True)
box(ax, 6.9, 8.65, 5.7, 0.5, "FLUJO PREVENTIVO  ·  MP programada", NEUTRO, 10.3, bold=True)
arrow(ax, 6.1, 9.5, 3.4, 9.17)
arrow(ax, 6.9, 9.5, 9.6, 9.17)

# Carril CORRECTIVO
box(ax, 0.5, 7.55, 5.5, 0.78, "1) Solicitud de trabajo\nAbre el CASO · equipo «No operativo»", ROJO, 9.7)
box(ax, 0.5, 6.5, 5.5, 0.78, "2) Gestiones del caso\nVisita · Orden de compra · Envío · Recepción", NEUTRO, 9.7)
box(ax, 0.5, 5.45, 5.5, 0.78, "3) Reparación / Recepción operativa\nCIERRA el caso · equipo «Operativo»", VERDE, 9.7)
arrow(ax, 3.25, 8.65, 3.25, 8.35)
arrow(ax, 3.25, 7.55, 3.25, 7.30)
arrow(ax, 3.25, 6.5, 3.25, 6.25)
ax.text(3.25, 5.18, "El CASO (ciclo correctivo):  abierto → cerrado", ha="center",
        fontsize=8.6, color="#6C757D", style="italic")

# Carril PREVENTIVO
box(ax, 6.9, 7.7, 5.7, 0.58, "MP · resultado", AZUL, 10.5, bold=True)
arrow(ax, 9.75, 8.65, 9.75, 8.30)
arrow(ax, 9.75, 7.7, 9.75, 7.42)
r1 = ("«Si»  →  Operativo\n"
      "«C2»  →  En servicio técnico\n"
      "«C3 / FS / NU»  →  No operativo\n"
      "«Baja»  →  Baja\n"
      "«C1–C8»  →  tarea «Reprogramar» (C1,C5–C8: +30 días)\n"
      "«NU»  →  tarea «Localizar equipo»\n"
      "«No»  →  sin cambios")
box(ax, 6.9, 5.30, 5.7, 2.10, r1, NEUTRO, 9.4, ha="left")

# Bandas compartidas
box(ax, 0.5, 3.55, 10.9, 0.88,
    "ESTADO del equipo  (se recalcula solo)\nOperativo · No operativo · En servicio técnico · Baja",
    VERDE, 10.5, bold=True)
box(ax, 0.5, 2.25, 12.1, 0.88,
    "PENDIENTES  (tareas de seguimiento; también se crean a mano)\nno iniciado → en proceso → resuelto",
    AMAR, 10.5, bold=True)

# Flujos hacia las bandas
arrow(ax, 3.25, 5.45, 3.25, 4.45, "operativo /\nno operativo", fs=8.2)
arrow(ax, 8.30, 5.30, 8.30, 4.45, "estado", fs=8.2)
arrow(ax, 11.80, 5.30, 11.80, 3.15, "tareas", fs=8.2)

# Nota de reversibilidad
box(ax, 0.5, 1.0, 12.1, 0.72,
    "Anular un evento  →  REVIERTE todos estos efectos (estado, caso y tareas). "
    "El estado del equipo siempre queda coherente con lo registrado.", ROJO, 9.6, bold=True)

fig.savefig(OUT, dpi=200, bbox_inches="tight", pad_inches=0.15, facecolor="white")
plt.close(fig)
print("OK ->", OUT)
