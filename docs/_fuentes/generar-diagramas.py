#!/usr/bin/env python3
# Genera los diagramas (no tecnicos) como PNG para el documento Word.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

plt.rcParams["font.family"] = "DejaVu Sans"
OUT = "/tmp/sigem_doc"
os.makedirs(OUT, exist_ok=True)

# Paleta suave y profesional
AZUL   = ("#DCEBF7", "#2E6DA4", "#173A5E")
VERDE  = ("#D7F0DB", "#2E8B57", "#1E5E3A")
ROJO   = ("#F8D7DA", "#C0392B", "#7B241C")
NARANJ = ("#FCE8CF", "#E08E0B", "#8A5208")
GRIS   = ("#E2E3E5", "#6C757D", "#3B4148")
NEUTRO = ("#EEF1F4", "#8895A7", "#3A4250")
AMAR   = ("#FCF3CF", "#C9A227", "#7D6608")

def box(ax, x, y, w, h, text, color, fontsize=11, bold=False):
    fc, ec, tc = color
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle="round,pad=0.015,rounding_size=0.14",
                       linewidth=1.6, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha="center", va="center",
            fontsize=fontsize, color=tc, weight="bold" if bold else "normal",
            linespacing=1.35)

def arrow(ax, x1, y1, x2, y2, text=None, color="#4A4A4A", fontsize=9.5,
          rad=0.0, fs_bg="white"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                        mutation_scale=18, linewidth=1.8, color=color,
                        shrinkA=3, shrinkB=3,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)
    if text:
        ax.text((x1+x2)/2, (y1+y2)/2 + (0.12 if rad == 0 else 0.0), text,
                ha="center", va="center", fontsize=fontsize, color=color,
                bbox=dict(boxstyle="round,pad=0.18", fc=fs_bg, ec="none", alpha=0.95))

def setup(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 10); ax.set_ylim(0, h/ (w/10))
    ax.set_aspect("equal"); ax.axis("off")
    return fig, ax

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches="tight",
                pad_inches=0.12, facecolor="white")
    plt.close(fig)

# ---------------------------------------------------------------------------
# 1) Que hace un evento
fig, ax = plt.subplots(figsize=(10, 4.4)); ax.set_xlim(0,10); ax.set_ylim(0,4.4)
ax.set_aspect("equal"); ax.axis("off")
box(ax, 2.7, 3.25, 4.6, 0.95,
    "Registras un EVENTO\n(algo que le pasó al equipo)", AZUL, 12.5, bold=True)
box(ax, 0.25, 0.45, 2.95, 1.5,
    "Actualiza el\nESTADO del equipo\n(operativo, no\noperativo, etc.)", VERDE, 11)
box(ax, 3.52, 0.45, 2.95, 1.5,
    "Abre o cierra un\nCASO de reparación\n(seguimiento del\nequipo con falla)", NARANJ, 11)
box(ax, 6.80, 0.45, 2.95, 1.5,
    "Crea TAREAS\npendientes\n(reprogramar,\nlocalizar, etc.)", AMAR, 11)
arrow(ax, 4.6, 3.25, 1.72, 1.98)
arrow(ax, 5.0, 3.25, 5.0, 1.98)
arrow(ax, 5.4, 3.25, 8.28, 1.98)
save(fig, "01_concepto.png")

# ---------------------------------------------------------------------------
# 2) El camino de una reparacion (ciclo correctivo)
fig, ax = plt.subplots(figsize=(10, 3.5)); ax.set_xlim(0,10); ax.set_ylim(0,3.5)
ax.set_aspect("equal"); ax.axis("off")
box(ax, 0.20, 1.15, 2.95, 1.75,
    "1) Solicitud de\ntrabajo\n\nSe ABRE el caso.\nEl equipo queda\n«No operativo».", ROJO, 10.5)
box(ax, 3.52, 1.15, 2.95, 1.75,
    "2) Gestiones\ndel caso\n\nVisita técnica,\norden de compra,\nenvío y recepción.", NEUTRO, 10.5)
box(ax, 6.84, 1.15, 2.95, 1.75,
    "3) Reparación\n\nEl equipo vuelve a\n«Operativo» y el\ncaso se CIERRA.", VERDE, 10.5)
arrow(ax, 3.18, 2.02, 3.50, 2.02)
arrow(ax, 6.50, 2.02, 6.82, 2.02)
ax.text(5.0, 0.55, "Un «caso» reúne todo lo hecho para reparar el equipo, desde la solicitud hasta el cierre.",
        ha="center", va="center", fontsize=9.5, color="#555", style="italic")
save(fig, "02_correctivo.png")

# ---------------------------------------------------------------------------
# 3) Estados del equipo
fig, ax = plt.subplots(figsize=(10, 6.0)); ax.set_xlim(0,10); ax.set_ylim(0,6.0)
ax.set_aspect("equal"); ax.axis("off")
box(ax, 1.30, 4.05, 2.65, 1.05, "OPERATIVO", VERDE, 13, bold=True)
box(ax, 6.05, 4.05, 2.65, 1.05, "NO OPERATIVO", ROJO, 13, bold=True)
box(ax, 6.05, 1.55, 2.65, 1.05, "EN SERVICIO\nTÉCNICO", NARANJ, 12.5, bold=True)
box(ax, 1.30, 1.55, 2.65, 1.05, "BAJA", GRIS, 13, bold=True)
ax.text(2.62, 5.32, "estado inicial / por defecto", ha="center", fontsize=8.5,
        color="#2E8B57", style="italic")
# Operativo <-> No operativo
arrow(ax, 3.95, 4.86, 6.05, 4.86, "se reporta una falla")
arrow(ax, 6.05, 4.30, 3.95, 4.30, "se repara · MP = «Si»")
# No operativo -> En servicio tecnico
arrow(ax, 7.38, 4.05, 7.38, 2.60, "se envía afuera (C2)")
# En servicio tecnico -> Operativo
arrow(ax, 6.05, 2.05, 3.95, 4.10, "vuelve reparado\n(Recepción)", rad=-0.18)
# Operativo -> Baja
arrow(ax, 2.62, 4.05, 2.62, 2.60, "se da de baja\nMP = «Baja»")
ax.text(2.62, 0.95, "(se llega a «Baja» desde cualquier estado)", ha="center",
        fontsize=8.5, color="#6C757D", style="italic")
save(fig, "03_estados.png")

# ---------------------------------------------------------------------------
# 4) Vida de un registro
fig, ax = plt.subplots(figsize=(10, 4.0)); ax.set_xlim(0,10); ax.set_ylim(0,4.0)
ax.set_aspect("equal"); ax.axis("off")
box(ax, 0.55, 2.45, 2.7, 1.05, "BORRADOR\n(recién registrado)", AMAR, 11.5, bold=True)
box(ax, 4.05, 2.45, 2.7, 1.05, "OFICIAL\n(validado)", VERDE, 11.5, bold=True)
box(ax, 7.55, 2.45, 2.0, 1.05, "ANULADO", ROJO, 11.5, bold=True)
arrow(ax, 3.27, 2.97, 4.03, 2.97, "Oficializar")
arrow(ax, 6.77, 2.97, 7.53, 2.97, "Anular")
ax.text(8.55, 3.66, "(un borrador también se puede anular)", ha="center",
        fontsize=8.3, color="#C0392B", style="italic")
box(ax, 0.55, 0.45, 9.0, 1.05,
    "CORREGIR en cualquier momento: cambiar el resultado de la MP (p. ej. «C6» → «C3»);\n"
    "el sistema deshace lo anterior y aplica lo nuevo, sin crear duplicados.", AZUL, 10.5)
arrow(ax, 1.90, 2.45, 1.90, 1.52, color="#2E6DA4")
arrow(ax, 5.40, 2.45, 5.40, 1.52, color="#2E6DA4")
save(fig, "04_registro.png")

# ---------------------------------------------------------------------------
# 5) Anular = deshacer (reversion) en lenguaje simple
fig, ax = plt.subplots(figsize=(10, 4.3)); ax.set_xlim(0,10); ax.set_ylim(0,4.3)
ax.set_aspect("equal"); ax.axis("off")
box(ax, 2.25, 3.25, 5.5, 0.9,
    "ANULAR un evento  →  deshace todos sus efectos:", ROJO, 12, bold=True)
items = [
    ("Borra el resultado\nde la MP del mes\n(o toma otra MP\nválida del mes)", VERDE),
    ("Recalcula el\nESTADO del\nequipo", VERDE),
    ("Anula o reabre\nel CASO de\nreparación", NARANJ),
    ("Cancela las\nTAREAS que ese\nevento había\ncreado", AMAR),
]
xs = [0.20, 2.62, 5.04, 7.46]
for px, (txt, col) in zip(xs, items):
    box(ax, px, 0.45, 2.25, 1.65, txt, col, 9.8)
    arrow(ax, 5.0, 3.25, px + 1.125, 2.10)
save(fig, "05_anular.png")

print("Diagramas generados:", sorted([f for f in os.listdir(OUT) if f.endswith('.png')]))
