"""Final havuzu (Ünite 6 ve 8) sayısal sorular için parametreli şekiller (matplotlib).
Her çizim fonksiyonu cizim(v, yol) imzalıdır; v: soru parametreleri (sayılar etikete yazılır)."""
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle, Polygon, Arc

MAVI, KOYU, KIRMIZI, YESIL, GRI, SARI = "#2563eb", "#1e293b", "#dc2626", "#059669", "#94a3b8", "#fde68a"


def _g(v, k, fmt="g"):
    return format(v[k], fmt)


def _kaydet(fig, yol):
    fig.savefig(yol, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def _yeni(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=200)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def _yay(ax, x0, x1, y, n=8, h=0.13, renk=KOYU):
    xs = np.linspace(x0, x1, 2 * n + 3)
    ys = [y] + [y + (h if i % 2 == 0 else -h) for i in range(2 * n + 1)] + [y]
    ax.plot(xs, ys, color=renk, lw=1.6, solid_joinstyle="round", zorder=2)


def _yay_dusey(ax, x, y0, y1, n=8, h=0.13, renk=KOYU):
    ys = np.linspace(y0, y1, 2 * n + 3)
    xs = [x] + [x + (h if i % 2 == 0 else -h) for i in range(2 * n + 1)] + [x]
    ax.plot(xs, ys, color=renk, lw=1.6, zorder=2)


def _damper(ax, x0, x1, y, h=0.16):
    xm = (x0 + x1) / 2
    ax.plot([x0, xm - 0.15], [y, y], color=KOYU, lw=1.6)
    ax.add_patch(Rectangle((xm - 0.15, y - h), x1 - xm + 0.15 - 0.15, 2 * h, fc="none", ec=KOYU, lw=1.6))
    ax.plot([xm + 0.0, xm + 0.0], [y - h * 0.8, y + h * 0.8], color=KOYU, lw=3)
    ax.plot([xm, x1], [y, y], color=KOYU, lw=1.6)


def _duvar(ax, x, y0, y1, yon=-1):
    ax.plot([x, x], [y0, y1], color=KOYU, lw=2.5)
    for t in np.linspace(y0, y1, 9)[1:]:
        ax.plot([x, x + yon * 0.14], [t, t - 0.14], color=GRI, lw=1)


def _zemin(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=KOYU, lw=2.5)
    for t in np.linspace(x0, x1, int((x1 - x0) / 0.2))[1:]:
        ax.plot([t, t - 0.14], [y, y - 0.14], color=GRI, lw=1)


def _tavan(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=KOYU, lw=2.5)
    for t in np.linspace(x0, x1, int((x1 - x0) / 0.2))[1:]:
        ax.plot([t, t + 0.14], [y, y + 0.14], color=GRI, lw=1)


def _ok(ax, p, q, renk=KIRMIZI, lw=1.8):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="->", color=renk, lw=lw))


def _donus(ax, merkez, r, a0, a1, renk=KIRMIZI, lw=1.8):
    """merkez etrafında a0'dan a1'e (derece, saat yönünün tersi) yay + ok."""
    ax.add_patch(Arc(merkez, 2 * r, 2 * r, theta1=a0, theta2=a1, color=renk, lw=lw))
    a = math.radians(a1)
    x, y = merkez[0] + r * math.cos(a), merkez[1] + r * math.sin(a)
    t = (-math.sin(a), math.cos(a))
    ax.annotate("", xy=(x + 0.02 * t[0], y + 0.02 * t[1]), xytext=(x - 0.12 * t[0], y - 0.12 * t[1]),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw))


# ================================================================ ÜNİTE 8
def ym_fabrika(etiket, damper=False, kuvvet=False, yay2=False, x0=False):
    """Yatay yay-kütle şekli. etiket(v) -> dict(m, k, c, F, x0, v0, k2) metinleri."""
    def cizim(v, yol):
        e = etiket(v)
        fig, ax = _yeni(4.4, 2.1)
        bx = 3.7 if x0 else 3.1
        bw, bh = 1.7, (1.4 if damper else 0.95)
        sag = 7.3 if yay2 else 6.4
        _duvar(ax, 0, 0, 1.7)
        _zemin(ax, 0, sag, 0)
        ya = 1.05 if damper else bh / 2
        _yay(ax, 0, bx, ya)
        ax.text(bx / 2, ya + 0.27, e.get("k", ""), ha="center", fontsize=9, color=MAVI)
        if damper:
            _damper(ax, 0, bx, 0.3)
            ax.text(bx / 2, 0.62, e.get("c", ""), ha="center", fontsize=9, color=YESIL)
        ax.add_patch(Rectangle((bx, 0), bw, bh, fc=SARI, ec="#92400e", lw=1.6, zorder=3))
        ax.text(bx + bw / 2, bh / 2, e.get("m", "m"), ha="center", va="center", fontsize=8.5, zorder=4)
        if yay2:
            _yay(ax, bx + bw, sag - 0.2, bh / 2)
            _duvar(ax, sag - 0.2, 0, 1.7, yon=1)
            ax.text((bx + bw + sag - 0.2) / 2, bh / 2 + 0.27, e.get("k2", ""), ha="center", fontsize=9, color=MAVI)
        if kuvvet:
            if yay2:
                _ok(ax, (bx + 0.2, bh + 0.25), (bx + 1.2, bh + 0.25))
                ax.text(bx + 1.3, bh + 0.25, e.get("F", ""), va="center", fontsize=9, color=KIRMIZI)
            else:
                _ok(ax, (bx + bw + 0.05, bh / 2), (bx + bw + 0.85, bh / 2))
                ax.text(bx + bw + 0.9, bh / 2, e.get("F", ""), va="center", fontsize=9, color=KIRMIZI)
        if x0:
            ax.plot([3.1, 3.1], [-0.05, 1.25], color=GRI, lw=1, ls="--")
            ax.annotate("", xy=(bx, -0.35), xytext=(3.1, -0.35), arrowprops=dict(arrowstyle="<->", color="#475569"))
            ax.text((3.1 + bx) / 2, -0.62, e.get("x0", ""), ha="center", fontsize=9, color="#475569")
            _ok(ax, (bx + 0.2, bh + 0.2), (bx + 1.0, bh + 0.2))
            ax.text(bx + 0.6, bh + 0.38, e.get("v0", ""), ha="center", fontsize=9, color=KIRMIZI)
        ax.set_xlim(-0.3, sag + (1.9 if kuvvet and not yay2 else 1.0 if kuvvet else 0.3))
        ax.set_ylim(-0.8, 1.9)
        _kaydet(fig, yol)
    return cizim


cizim_ym1 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"k = {_g(v, 'k')} N/m"))
cizim_ym2 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"$k_1$ = {_g(v, 'k1')} N/m", k2=f"$k_2$ = {_g(v, 'k2')} N/m"), yay2=True)
cizim_ym4 = ym_fabrika(lambda v: dict(m="m = ?", k=f"k = {_g(v, 'k')} N/m", k2=f"k = {_g(v, 'k')} N/m", F=f"$F(t)$ = 8cos({_g(v, 'w')}t) N"),
                       yay2=True, kuvvet=True)
cizim_ym5 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"k = {_g(v, 'k')} kN/m", c="c"), damper=True)
cizim_ym7 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"k = {_g(v, 'k')} N/m",
                                       x0=f"$x_0$ = {_g(v, 'x0')} m", v0=f"$v_0$ = {_g(v, 'v0')} m/s"), x0=True)
cizim_ym9 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"k = {_g(v, 'k')} kN/m", c=f"c = {_g(v, 'c')} N·s/m"), damper=True)
cizim_ym10 = ym_fabrika(lambda v: dict(m=f"m = {_g(v, 'm')} kg", k=f"k = {_g(v, 'k')} kN/m",
                                        F=f"{_g(v, 'F0')}sin({_g(v, 'w')}t) N"), kuvvet=True)


def cizim_dusey_yay(v, yol):
    fig, ax = _yeni(2.6, 2.6)
    _tavan(ax, -1.2, 1.2, 3.0)
    d = 1.6
    _yay_dusey(ax, 0, 3.0, 3.0 - d, n=7)
    ax.plot([-0.5, 0.5], [3.0 - d, 3.0 - d], color="none")
    ax.add_patch(Rectangle((-0.45, 3.0 - d - 0.7), 0.9, 0.7, fc=SARI, ec="#92400e", lw=1.6, zorder=3))
    ax.text(0, 3.0 - d - 0.35, "m", ha="center", va="center", fontsize=10, zorder=4)
    ax.plot([0.6, 1.1], [3.0, 3.0], color=GRI, lw=1, ls="--")
    ax.plot([0.6, 1.1], [3.0 - d, 3.0 - d], color=GRI, lw=1, ls="--")
    ax.annotate("", xy=(0.95, 3.0 - d), xytext=(0.95, 3.0), arrowprops=dict(arrowstyle="<->", color="#475569"))
    ax.text(1.05, 3.0 - d / 2, f"$\\delta_{{st}}$ = {_g(v, 'd')} m", va="center", fontsize=9, color="#475569")
    ax.text(-0.25, 3.0 - d / 2, "k", ha="right", fontsize=10, color=MAVI)
    ax.text(0, 3.0 - d - 1.0, "denge konumu", ha="center", fontsize=8, color=GRI)
    ax.set_xlim(-1.3, 2.6)
    ax.set_ylim(0.7, 3.4)
    _kaydet(fig, yol)


def cizim_plaka(v, yol):
    fig, ax = _yeni(3.0, 2.8)
    _tavan(ax, -1.2, 1.2, 3.0)
    ax.plot([0, 0], [3.0, 0.9], color=KOYU, lw=3)
    pl = Polygon([[-1.1, 0.5], [0.7, 0.5], [1.1, 0.95], [-0.7, 0.95]], closed=True, fc=SARI, ec="#92400e", lw=1.6, zorder=3, alpha=0.95)
    ax.add_patch(pl)
    ax.plot([0], [0.725], "o", color=KOYU, ms=4, zorder=4)
    ax.text(0, 0.1, f"$a$ = {_g(v, 'a')} m,  $b$ = {_g(v, 'b')} m", ha="center", fontsize=9)
    ax.text(1.25, 0.725, f"m = {_g(v, 'm')} kg", ha="left", va="center", fontsize=9)
    ax.text(-1.25, 0.725, "ince plaka", ha="right", va="center", fontsize=8, color="#64748b")
    ax.add_patch(Arc((0, 2.0), 1.0, 0.35, theta1=20, theta2=330, color=KIRMIZI, lw=1.8))
    ax.annotate("", xy=(0.5, 2.03), xytext=(0.48, 1.9), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
    ax.text(0.65, 2.0, f"$k_t$ = {_g(v, 'kt')} N·m/rad", fontsize=9, color=KIRMIZI, va="center")
    ax.set_xlim(-2.3, 3.3)
    ax.set_ylim(-0.1, 3.3)
    _kaydet(fig, yol)


def cizim_sarkac(v, yol):
    fig, ax = _yeni(2.4, 2.8)
    _tavan(ax, -1.0, 1.0, 3.0)
    th = math.radians(20)
    L = 2.4
    ax.plot([0, 0], [3.0, 3.0 - L], color=GRI, lw=1, ls="--")
    x, y = L * math.sin(th), 3.0 - L * math.cos(th)
    ax.plot([0, x], [3.0, y], color=MAVI, lw=6, solid_capstyle="round")
    ax.plot([0], [3.0], "o", color=KOYU, ms=7, zorder=4)
    ax.text(-0.15, 3.12, "O", fontsize=10, fontweight="bold", ha="right")
    ax.add_patch(Arc((0, 3.0), 1.0, 1.0, theta1=270, theta2=270 + 20, color=KIRMIZI, lw=1.5))
    ax.text(0.35, 2.35, r"$\theta$", color=KIRMIZI, fontsize=10)
    ax.text(x / 2 + 0.25, 3.0 + (y - 3.0) / 2 + 0.05, f"$L$ = {_g(v, 'L')} m", fontsize=9, ha="left")
    ax.text(x + 0.2, y - 0.1, f"m = {_g(v, 'm')} kg", fontsize=9, va="center")
    ax.set_xlim(-1.1, 2.6)
    ax.set_ylim(0.4, 3.4)
    _kaydet(fig, yol)


def cizim_disk_yay(v, yol):
    fig, ax = _yeni(4.0, 1.9)
    r = 0.62
    _duvar(ax, 0, 0, 1.5)
    _zemin(ax, 0, 6.0, 0)
    cx = 3.4
    _yay(ax, 0, cx - r * 0 - 0.0, r, n=8)
    ax.text(1.7, r + 0.25, f"k = {_g(v, 'k')} N/m", ha="center", fontsize=9, color=MAVI)
    ax.add_patch(Circle((cx, r), r, fc=SARI, ec="#92400e", lw=1.6, zorder=3))
    ax.plot([cx], [r], "o", color=KOYU, ms=4, zorder=4)
    ax.plot([cx, cx + r], [r, r], color="#92400e", lw=1)
    ax.text(cx + r / 2, r + 0.1, "r", fontsize=9, ha="center")
    ax.text(cx + r + 0.15, r + 0.45, f"m = {_g(v, 'm')} kg", fontsize=9)
    ax.text(cx + r + 0.15, r + 0.15, "(homojen disk)", fontsize=8, color="#64748b")
    _ok(ax, (cx + 0.1, r * 2 + 0.2), (cx + 0.9, r * 2 + 0.2))
    ax.text(cx + 1.0, r * 2 + 0.2, "x", fontsize=9, color=KIRMIZI, va="center")
    ax.set_xlim(-0.3, 6.0)
    ax.set_ylim(-0.3, 1.9)
    _kaydet(fig, yol)


# ================================================================ ÜNİTE 6
def cizim_disli(v, yol):
    fig, ax = _yeni(3.8, 2.4)
    rA, rB = v["rA"], v["rB"]
    k = 1.0 / rB
    a, b = max(rA * k * 1.5, 0.55), rB * k * 1.5
    ax.add_patch(Circle((0, 0), a, fc="#dbeafe", ec=MAVI, lw=2))
    ax.add_patch(Circle((a + b, 0), b, fc="#dcfce7", ec=YESIL, lw=2))
    for c, rr, ec in (((0, 0), a, MAVI), ((a + b, 0), b, YESIL)):
        for t in range(0, 360, 20):
            q = math.radians(t)
            ax.plot([c[0] + rr * math.cos(q), c[0] + (rr + 0.07) * math.cos(q)], [c[1] + rr * math.sin(q), c[1] + (rr + 0.07) * math.sin(q)], color=ec, lw=2)
    ax.plot([0, a + b], [0, 0], "o", color=KOYU, ms=4, zorder=4)
    ax.text(0, -0.15, "A", ha="center", va="top", fontweight="bold", fontsize=10)
    ax.text(a + b, -0.15, "B", ha="center", va="top", fontweight="bold", fontsize=10)
    ax.text(0, -a - 0.2, f"$r_A$ = {_g(v, 'rA')} mm", ha="center", va="top", fontsize=8.5, color=MAVI)
    ax.text(a + b, b * 0.45, f"$r_B$ = {_g(v, 'rB')} mm", ha="center", fontsize=8, color=YESIL)
    _donus(ax, (0, 0), a + 0.25, 40, 140)
    ax.text(-0.2, a + 0.45, f"$\\omega_A$ = {_g(v, 'wA')} rad/s", ha="right", fontsize=9, color=KIRMIZI)
    _donus(ax, (a + b, 0), b + 0.25, 40, 140, renk="#f59e0b")
    ax.text(a + b, b + 0.42, r"$\omega_B$ = ?", ha="center", fontsize=9, color="#b45309")
    ax.set_xlim(-a - 2.2, a + 2 * b + 0.5)
    ax.set_ylim(-b - 0.4, b + 0.8)
    _kaydet(fig, yol)


def disk_fabrika(etiketler, nokta=True):
    """Sabit eksen etrafında dönen disk. etiketler(v) -> (omega_metni, alpha_metni, r_metni, ek)."""
    def cizim(v, yol):
        w, al, rm, ek = etiketler(v)
        fig, ax = _yeni(3.0, 2.8)
        ax.add_patch(Circle((0, 0), 1, fc="#dbeafe", ec=MAVI, lw=2))
        ax.plot([0], [0], "o", color=KOYU, ms=5, zorder=4)
        ax.text(-0.1, -0.15, "O", ha="right", va="top", fontsize=10, fontweight="bold")
        q = math.radians(35)
        px, py = math.cos(q), math.sin(q)
        ax.plot([0, px], [0, py], color="#334155", lw=1.2)
        ax.plot([px], [py], "o", color=KIRMIZI, ms=6, zorder=5)
        ax.text(px / 2 - 0.03, py / 2 + 0.1, rm, fontsize=9, ha="center", rotation=35)
        ax.text(px + 0.1, py + 0.05, "P", fontsize=10, fontweight="bold", color=KIRMIZI)
        _donus(ax, (0, 0), 1.3, 120, 220)
        ax.text(-1.45, 0.9, w, ha="right", fontsize=9, color=KIRMIZI)
        if al:
            ax.text(-1.45, 0.55, al, ha="right", fontsize=9, color="#b45309")
        if ek:
            ax.text(0, -1.45, ek, ha="center", fontsize=9, color="#475569")
        ax.set_xlim(-3.2, 1.6)
        ax.set_ylim(-1.8, 1.7)
        _kaydet(fig, yol)
    return cizim


cizim_disk2 = disk_fabrika(lambda v: (f"$\\omega_0$ = {_g(v, 'w0')} rad/s", f"$\\alpha$ = {_g(v, 'al')} rad/s²", f"r = {_g(v, 'r')} m", f"t = {_g(v, 't')} s"))
cizim_disk4 = disk_fabrika(lambda v: (f"$\\omega_0$ = {_g(v, 'w0')} rad/s", f"$\\alpha$ = {_g(v, 'al')} rad/s²", "r", f"{_g(v, 'N')} tur"))
cizim_disk5 = disk_fabrika(lambda v: (f"$\\omega_0$ = {_g(v, 'w0')} rad/s", f"$\\alpha$ = {_g(v, 'al')} rad/s²", f"r = {_g(v, 'r')} m", f"t = {_g(v, 't')} s"))


def cizim_teker(v, yol):
    fig, ax = _yeni(3.6, 2.7)
    r = 1.0
    _zemin(ax, -1.8, 3.6, 0)
    ax.add_patch(Circle((0, r), r, fc="#dbeafe", ec=MAVI, lw=2))
    ax.plot([0, 0], [0, 2 * r], color="#334155", lw=1, ls="--")
    ax.plot([0], [r], "o", color=KOYU, ms=5, zorder=4)
    ax.plot([0], [2 * r], "o", color=KIRMIZI, ms=6, zorder=4)
    ax.text(0.12, 2 * r + 0.05, "B", fontsize=10, fontweight="bold", color=KIRMIZI)
    ax.text(0.12, r - 0.25, "O", fontsize=10, fontweight="bold")
    ax.text(0.12, 0.08, "C", fontsize=10, fontweight="bold")
    ax.plot([0, -0.82], [r, r - 0.57], color="#334155", lw=1)
    ax.text(-1.0, 0.4, f"r = {_g(v, 'r')} m", fontsize=9, ha="right")
    _donus(ax, (0, r), 1.3, 110, 190)
    ax.text(-1.45, 2.2, f"$\\omega$ = {_g(v, 'w')} rad/s", ha="right", fontsize=9, color=KIRMIZI)
    _ok(ax, (0.1, -0.35), (1.2, -0.35), KOYU)
    ax.text(1.3, -0.35, "kaymadan yuvarlanma", fontsize=8, va="center", color="#475569")
    ax.set_xlim(-3.3, 4.8)
    ax.set_ylim(-0.7, 2.7)
    _kaydet(fig, yol)


def cizim_radyal(v, yol):
    fig, ax = _yeni(3.4, 2.9)
    ax.add_patch(Circle((0, 0), 1.25, fc="#dbeafe", ec=MAVI, lw=2))
    q = math.radians(30)
    ux, uy = math.cos(q), math.sin(q)
    nx, ny = -uy, ux
    ax.add_patch(Polygon([[0, 0], [1.2 * ux + 0.07 * nx, 1.2 * uy + 0.07 * ny], [1.2 * ux - 0.07 * nx, 1.2 * uy - 0.07 * ny]],
                         closed=True, fc="white", ec=KOYU, lw=1))
    ax.plot([0], [0], "o", color=KOYU, ms=5, zorder=4)
    ax.text(-0.1, -0.12, "O", ha="right", va="top", fontsize=10, fontweight="bold")
    r = 0.8
    ax.plot([r * ux], [r * uy], "o", color=KIRMIZI, ms=8, zorder=5)
    ax.text(r * ux * 0.5 + 0.35, r * uy * 0.5 - 0.62, f"r = {_g(v, 'r')} m", fontsize=9)
    _ok(ax, (r * ux, r * uy), (r * ux + 0.55 * ux, r * uy + 0.55 * uy))
    ax.text(1.55 * ux + 0.45, 1.55 * uy + 0.1, f"$v_{{rel}}$ = {_g(v, 'vr')} m/s", fontsize=9, color=KIRMIZI)
    _donus(ax, (0, 0), 1.55, 120, 210)
    ax.text(-1.75, 0.6, f"$\\omega$ = {_g(v, 'w')} rad/s", ha="right", fontsize=9, color=KIRMIZI)
    ax.text(-1.75, 0.25, f"$\\alpha$ = {_g(v, 'al')} rad/s²", ha="right", fontsize=9, color="#b45309")
    ax.set_xlim(-3.8, 4.4)
    ax.set_ylim(-1.5, 1.8)
    _kaydet(fig, yol)


def cizim_makara(v, yol):
    fig, ax = _yeni(3.8, 2.7)
    R = 1.0
    r = R * v["r"] / v["R"]
    _zemin(ax, -2.0, 4.2, 0)
    ax.add_patch(Circle((0, R), R, fc="#dbeafe", ec=MAVI, lw=2))
    ax.add_patch(Circle((0, R), r, fc="#fde68a", ec="#92400e", lw=1.8))
    ax.plot([0], [R], "o", color=KOYU, ms=5, zorder=4)
    ax.text(-0.12, R + 0.1, "G", ha="right", fontsize=10, fontweight="bold")
    ax.plot([0, 0.75], [R, R + R * 0.75], color="#334155", lw=1)
    ax.text(0.35, R + 0.62, f"R = {_g(v, 'R')} m", fontsize=8, rotation=45, ha="center")
    ax.plot([0, -r * 0.7], [R, R + r * 0.7], color="#92400e", lw=1)
    ax.annotate(f"r = {_g(v, 'r')} m", xy=(-r * 0.7, R + r * 0.7), xytext=(-1.25, R + 0.95), fontsize=8, ha="right", color="#92400e",
                arrowprops=dict(arrowstyle="-", color="#92400e", lw=0.8))
    ax.plot([0, 3.0], [R - r, R - r], color=KOYU, lw=2)
    _ok(ax, (2.4, R - r), (3.3, R - r))
    ax.text(3.0, R - r + 0.25, f"v = {_g(v, 'v')} m/s", ha="center", fontsize=9, color=KIRMIZI)
    ax.text(0.1, 0.1, "C", fontsize=9, fontweight="bold")
    ax.set_xlim(-2.6, 4.4)
    ax.set_ylim(-0.4, 2.5)
    _kaydet(fig, yol)


if __name__ == "__main__":
    import tempfile
    from pathlib import Path
    d = Path(tempfile.mkdtemp())
    ornek = dict(m=10, k=100, k1=100, k2=200, c=600, F0=500, w=10, x0=0.1, v0=1.0, d=0.1, a=0.2, b=0.3, kt=1.5, L=1.0,
                 rA=20, rB=50, wA=40, w0=2, al=3, t=2, r=0.3, N=2, vr=3, R=0.4, v=0.6)
    for ad, f in list(globals().items()):
        if ad.startswith("cizim_"):
            f(ornek, d / f"{ad}.png")
    print(d)
