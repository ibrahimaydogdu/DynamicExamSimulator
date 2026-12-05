"""Parametrik klasik soru (Ünite 3-4 sentezi: rampa + sürtünmesiz kavis + yatay yol + tampon yay).

sinavlar/klasik_soru/ içindeki sabit sorunun aynısı; yalnızca sayılar gruba göre değişir.
Şekil, çözüm ve soru metni verilen parametrelerden üretilir.
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import matplotlib.transforms as mtransforms
import numpy as np

G = 9.81
# (m kg, teta °, L m, R m, mu1, d m, mu2, k N/m)
SETLER = {
    "telafi": {
        "A": (25, 30, 5.0, 5.0, 0.15, 4.0, 0.20, 2000),
        "B": (15, 45, 4.0, 3.0, 0.20, 2.5, 0.10, 1200),
        "C": (30, 37, 8.0, 6.0, 0.25, 5.0, 0.20, 2500),
    }
}


def coz(p):
    m, th, L, R, mu1, d, mu2, k = p
    t = math.radians(th)
    W = m * G
    c = {"m": m, "th": th, "L": L, "R": R, "mu1": mu1, "d": d, "mu2": mu2, "k": k, "W": W}
    c["sin"], c["cos"] = math.sin(t), math.cos(t)
    c["h1"] = L * c["sin"]
    c["h2"] = R * (1 - c["cos"])
    c["h"] = c["h1"] + c["h2"]
    c["N1"] = W * c["cos"]
    c["Fs1"] = mu1 * c["N1"]
    c["a"] = (W * c["sin"] - c["Fs1"]) / m
    c["Ug"] = W * c["h"]
    c["Uf1"] = c["Fs1"] * L
    c["TB"] = c["Ug"] - c["Uf1"]
    c["vB2"] = 2 * c["TB"] / m
    c["vB"] = math.sqrt(c["vB2"])
    c["an"] = c["vB2"] / R
    c["NB"] = W + m * c["an"]
    c["Fs2"] = mu2 * W
    c["Uf2"] = c["Fs2"] * d
    c["TC"] = c["TB"] - c["Uf2"]
    c["vC2"] = 2 * c["TC"] / m
    c["vC"] = math.sqrt(c["vC2"])
    c["x"] = math.sqrt(2 * c["TC"] / k)
    # yayın altında da sürtünme sürerse: (k/2)x² + Fs2·x − TC = 0
    c["x_alt"] = (-c["Fs2"] + math.sqrt(c["Fs2"] ** 2 + 2 * k * c["TC"])) / k
    c["Fy"] = k * c["x"]
    c["amaks"] = c["Fy"] / m
    # sık hata: kavisin düşey inişini unutmak
    c["vB_hata"] = math.sqrt(2 * (W * c["h1"] - c["Uf1"]) / m)
    c["NB_hata"] = W + m * c["vB_hata"] ** 2 / R
    return c


def f(v, n=2):
    return f"{v:.{n}f}"


def metin(p):
    """(başlık satırı, problem metni + istenenler) — şekil dosya adı 'SEKIL' yer tutucusu."""
    c = coz(p)
    th, m = c["th"], c["m"]
    return f"""
### PROBLEM METNİ

Kütlesi $m = {m:g}\\ \\mathrm{{kg}}$ olan bir blok, yatayla $\\theta = {th:g}^\\circ$ eğim yapan pürüzlü bir rampanın tepesindeki **$A$ noktasından ilk hızsız ($v_A = 0$)** serbest bırakılmaktadır.

Blok, eğik rampa boyunca $L = {c['L']:.1f}\\ \\mathrm{{m}}$ mesafe katettikten sonra, yarıçapı $R = {c['R']:.1f}\\ \\mathrm{{m}}$ olan dairesel bir kavisle teğetsel olarak birleşen pistin en alt seviyesi olan **$B$ dip noktasına** yumuşak bir geçiş yapmaktadır (rampa ile $B$ arasındaki kavisli bölüm sürtünmesizdir; kavis, rampanın ${th:g}^\\circ$'lik eğimiyle teğet başlar ve $B$'de yataylaşır). Blok $B$ noktasını geçtikten sonra, uzunluğu $d = {c['d']:.1f}\\ \\mathrm{{m}}$ olan pürüzlü yatay $BC$ yolunu katederek $C$ noktasında, yay sabiti $k = {c['k']:g}\\ \\mathrm{{N/m}}$ olan doğrusal tampon bir yaya çarpmakta ve yayı sıkıştırarak anlık olarak durmaktadır.

**Sistem Parametreleri:**

- Blok kütlesi: $m = {m:g}\\ \\mathrm{{kg}}$
- Eğim açısı: $\\theta = {th:g}^\\circ$, Rampa eğik boyu: $L = {c['L']:.1f}\\ \\mathrm{{m}}$
- Rampa üzerindeki kinetik sürtünme katsayısı: $\\mu_{{k1}} = {c['mu1']:.2f}$
- Dip geçiş kavis yarıçapı: $R = {c['R']:.1f}\\ \\mathrm{{m}}$
- Yatay $BC$ bölümü uzunluğu: $d = {c['d']:.1f}\\ \\mathrm{{m}}$
- Yatay $BC$ yolu kinetik sürtünme katsayısı: $\\mu_{{k2}} = {c['mu2']:.2f}$
- Tampon yay rijitliği: $k = {c['k']:g}\\ \\mathrm{{N/m}}$ (Yayın sıkıştığı kılavuz taban sürtünmesizdir, $\\mu = 0$)

![Şekil: Soru Düzeneği](SEKIL){{width=5.6in}}

**(a) Eğik Düzlemde Hareket ve İvme [8 Puan]**
Bloğun eğik rampa üzerinde kaydığı andaki **Serbest Cisim Diyagramını (SCD)** ve **Kinetik Diyagramını** eksiksiz çiziniz. Newton'un 2. Hareket Yasası ($\\Sigma \\vec{{F}} = m \\vec{{a}}$) denklemlerini kurarak:
1. Yüzeyin bloğa uyguladığı normal kuvveti ($N_1$),
2. Bloğun rampa aşağı kayma ivmesini ($a$) hesaplayınız.

**(b) En Alt Noktadaki Sürat ve Dinamik Zemin Tepkisi [10 Puan]**
$A$ noktasından $B$ (dip) noktasına kadar olan hareket için **İş ve Enerji İlkesini** ($T_A + \\Sigma U_{{A-B}} = T_B$) uygulayınız:

1. Bloğun tam $B$ noktasına ulaştığı andaki süratini ($v_B$) bulunuz.
2. Tam $B$ noktasında, pistin dairesel geometrisini ($R = {c['R']:.1f}\\ \\mathrm{{m}}$) ve normal (merkezcil) ivmeyi dikkate alarak zeminin bloğa uyguladığı toplam dinamik normal kuvveti ($N_B$) hesaplayınız.

**(c) Yatay Yol ve Yay Sıkışması [8 Puan]**
Blok yatay $BC$ yolunu geçerek yaya temas etmektedir:

1. Bloğun $C$ noktasına ulaştığı andaki süratini ($v_C$) bulunuz.
2. Tampon yayın maruz kalacağı maksimum sıkışma miktarını ($x_{{\\text{{maks}}}}$) hesaplayınız.

**(d) Maksimum Yay Kuvveti ve Yavaşlama İvmesi [4 Puan]**
Yayın maksimum sıkıştığı anda:
1. Yayın bloğa uyguladığı maksimum itme kuvvetini ($F_{{\\text{{yay,maks}}}}$),
2. Bloğun bu andaki anlık maksimum yavaşlama ivmesini ($a_{{\\text{{maks}}}}$) hesaplayınız.
"""


def cozum(p, scd_dosya):
    c = coz(p)
    th, m = c["th"], c["m"]
    return f"""**15. KLASİK SORU — ÇÖZÜM VE PUANLAMA ANAHTARI (30 PUAN)**

$g = 9.81\\ \\mathrm{{m/s^2}}$, $W = mg = {m:g} \\times 9.81 = {f(c['W'])}\\ \\mathrm{{N}}$

**Geometri:** Rampanın düşey yüksekliği $h_1 = L\\sin {th:g}^\\circ = {f(c['h1'], 3)}\\ \\mathrm{{m}}$. Kavis rampaya ${th:g}^\\circ$'de teğet başlayıp $B$'de yataylaştığından kavisin düşey inişi $h_2 = R(1-\\cos {th:g}^\\circ) = {c['R']:.1f}\\,(1-{f(c['cos'], 4)}) = {f(c['h2'], 3)}\\ \\mathrm{{m}}$. Toplam iniş: $h = h_1 + h_2 = {f(c['h'], 3)}\\ \\mathrm{{m}}$ (kavis sürtünmesiz).

![]({scd_dosya}){{width=6.5in}}

**(a) Eğik düzlem [8 puan]** — eksenler: $+x$ rampa aşağı, $+y$ rampaya dik.

$\\Sigma F_y = 0:\\ N_1 - W\\cos {th:g}^\\circ = 0 \\Rightarrow N_1 = {f(c['W'])} \\times {f(c['cos'], 4)} = \\mathbf{{{f(c['N1'])}\\ N}}$

$F_{{s1}} = \\mu_{{k1}}N_1 = {c['mu1']:.2f} \\times {f(c['N1'])} = {f(c['Fs1'])}\\ \\mathrm{{N}}$

$\\Sigma F_x = ma:\\ W\\sin {th:g}^\\circ - F_{{s1}} = ma \\Rightarrow {f(c['W'] * c['sin'])} - {f(c['Fs1'])} = {m:g}\\,a \\Rightarrow a = \\mathbf{{{f(c['a'], 3)}\\ m/s^2}}$

**(b) $B$ dip noktası [10 puan]**

$T_A + \\Sigma U_{{A-B}} = T_B$, $T_A = 0$

- Yerçekimi: $U_g = mgh = {f(c['W'])} \\times {f(c['h'], 3)} = +{f(c['Ug'])}\\ \\mathrm{{J}}$
- Rampadaki sürtünme: $U_{{f1}} = -{f(c['Fs1'])} \\times {c['L']:.1f} = -{f(c['Uf1'])}\\ \\mathrm{{J}}$
- Kavis sürtünmesiz, normal kuvvet iş yapmaz.

$\\Sigma U = {f(c['Ug'])} - {f(c['Uf1'])} = {f(c['TB'])}\\ \\mathrm{{J}} = \\tfrac12({m:g})v_B^2 \\Rightarrow v_B^2 = {f(c['vB2'], 3)} \\Rightarrow v_B = \\mathbf{{{f(c['vB'], 3)}\\ m/s}}$

$B$'de eğrilik merkezi yukarıdadır: $a_n = v_B^2/R = {f(c['vB2'], 3)}/{c['R']:.1f} = {f(c['an'], 3)}\\ \\mathrm{{m/s^2}}$

$\\Sigma F_n = ma_n:\\ N_B - W = m a_n \\Rightarrow N_B = {f(c['W'])} + {m:g} \\times {f(c['an'], 3)} = \\mathbf{{{f(c['NB'])}\\ N}}$

*(Hata: kavisin düşey inişini unutup $h = {f(c['h1'], 1)}\\ \\mathrm{{m}}$ alanlar $v_B = {f(c['vB_hata'])}\\ \\mathrm{{m/s}}$, $N_B = {f(c['NB_hata'])}\\ \\mathrm{{N}}$ bulur.)*

**(c) Yatay yol ve yay [8 puan]**

$F_{{s2}} = \\mu_{{k2}}W = {c['mu2']:.2f} \\times {f(c['W'])} = {f(c['Fs2'])}\\ \\mathrm{{N}}$, $U_{{f2}} = -{f(c['Fs2'])} \\times {c['d']:.1f} = -{f(c['Uf2'])}\\ \\mathrm{{J}}$

$T_C = T_B + U_{{f2}} = {f(c['TB'])} - {f(c['Uf2'])} = {f(c['TC'])}\\ \\mathrm{{J}} = {m / 2:g}\\,v_C^2 \\Rightarrow v_C^2 = {f(c['vC2'], 3)} \\Rightarrow v_C = \\mathbf{{{f(c['vC'], 3)}\\ m/s}}$

$T_C - \\tfrac12 k x_{{maks}}^2 = 0 \\Rightarrow x_{{maks}}^2 = {f(c['TC'])}/{c['k'] / 2:g} = {f(c['x'] ** 2, 4)} \\Rightarrow x_{{maks}} = \\mathbf{{{f(c['x'], 3)}\\ m}}$

*(Yayın altında da $\\mu_{{k2}} = {c['mu2']:.2f}$ sürtünmesi sürdü kabul eden: ${c['k'] / 2:g}x^2 + {f(c['Fs2'])}x - {f(c['TC'])} = 0 \\Rightarrow x_{{maks}} = {f(c['x_alt'], 3)}\\ \\mathrm{{m}}$; tam puan.)*

**(d) Maksimum yay kuvveti ve ivme [4 puan]**

$F_{{yay,maks}} = kx_{{maks}} = {c['k']:g} \\times {f(c['x'], 4)} = \\mathbf{{{f(c['Fy'], 1)}\\ N}}$

$a_{{maks}} = F_{{yay,maks}}/m = {f(c['Fy'], 1)}/{m:g} = \\mathbf{{{f(c['amaks'])}\\ m/s^2}}$ ($\\approx {c['amaks'] / G:.1f}\\,g$)

**Puanlama**

| Bölüm | Adım | Puan |
| :-- | :-- | :-: |
| (a) 8 | SCD ve kinetik diyagram (kuvvet yönleri, açılar) | 3 |
| | $N_1 = {f(c['N1'])}\\ \\mathrm{{N}}$ | 2 |
| | $F_{{s1}}$ hesabı | 1 |
| | $a = {f(c['a'])}\\ \\mathrm{{m/s^2}}$ | 2 |
| (b) 10 | İş-enerji denkleminin kurulması | 2 |
| | Yerçekimi işi (kavis inişi dahil, $+{f(c['Ug'])}\\ \\mathrm{{J}}$) ve sürtünme işi ($-{f(c['Uf1'])}\\ \\mathrm{{J}}$) | 3 |
| | $v_B = {f(c['vB'])}\\ \\mathrm{{m/s}}$ | 2 |
| | $a_n = v^2/R$ | 1 |
| | $N_B = {f(c['NB'], 1)}\\ \\mathrm{{N}}$ | 2 |
| (c) 8 | $U_{{f2}} = -{f(c['Uf2'])}\\ \\mathrm{{J}}$ | 2 |
| | $v_C = {f(c['vC'])}\\ \\mathrm{{m/s}}$ | 2 |
| | Yay işi $-\\tfrac12 kx^2$ | 2 |
| | $x_{{maks}} = {f(c['x'], 3)}\\ \\mathrm{{m}}$ | 2 |
| (d) 4 | $F_{{yay,maks}} = {f(c['Fy'], 0)}\\ \\mathrm{{N}}$ | 2 |
| | $a_{{maks}} = {f(c['amaks'], 1)}\\ \\mathrm{{m/s^2}}$ | 2 |
| **Toplam** | | **30** |
"""


# ---------------------------------------------------------------- şekiller
def sekil_soru(p, yol):
    c = coz(p)
    theta = math.radians(c["th"])
    L, R, d_BC, th = c["L"], c["R"], c["d"], c["th"]
    CT, CG, CS, CD = "#0f172a", "#94a3b8", "#dc2626", "#334155"
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")
    x_tan, y_tan = -R * math.sin(theta), R * (1 - math.cos(theta))
    x_A, y_A = x_tan - L * math.cos(theta), y_tan + L * math.sin(theta)
    x_C = d_BC
    x_wall = x_C + 2.2
    ph = np.linspace(-np.pi / 2 - theta, -np.pi / 2, 80)
    ax.plot([x_A, x_tan], [y_A, y_tan], color=CT, lw=3.2, zorder=3)
    ax.plot(R * np.cos(ph), R + R * np.sin(ph), color=CT, lw=3.2, zorder=3)
    ax.plot([0, x_wall], [0, 0], color=CT, lw=3.2, zorder=3)
    for x in np.arange(0, x_wall + 0.1, 0.22):
        ax.plot([x, x - 0.22], [0, -0.22], color=CG, lw=1.2)
    for s in np.linspace(0, 1, int(L * 4.5) + 4):
        px, py = x_A + s * (x_tan - x_A), y_A + s * (y_tan - y_A)
        ax.plot([px, px - math.sin(theta) * 0.25 - math.cos(theta) * 0.15],
                [py, py - math.cos(theta) * 0.25 + math.sin(theta) * 0.15], color=CG, lw=1.2)
    for q in np.linspace(-np.pi / 2 - theta, -np.pi / 2, 12):
        px, py = R * np.cos(q), R + R * np.sin(q)
        ax.plot([px, px + np.cos(q) * 0.25 - 0.1], [py, py + np.sin(q) * 0.25 - 0.1], color=CG, lw=1.2)
    ax.plot([x_wall, x_wall], [-0.25, 1.3], color=CT, lw=4, zorder=4)
    for y in np.arange(-0.25, 1.3, 0.18):
        ax.plot([x_wall, x_wall + 0.22], [y, y + 0.18], color="#64748b", lw=1.5)
    sx = np.linspace(x_C, x_wall, 9 * 4 + 2)
    sy = np.zeros_like(sx)
    for i in range(1, len(sx) - 1):
        sy[i] = {1: 0.25, 3: -0.25}.get(i % 4, 0.0)
    ax.plot(sx, sy + 0.40, color=CS, lw=2.4, zorder=4)
    ax.add_patch(patches.Rectangle((x_C - 0.10, 0.08), 0.10, 0.65, facecolor="#334155", edgecolor=CT, lw=1.5, zorder=5))
    bw, bh, sb = 0.95, 0.65, 0.25
    bx, by = x_A + sb * (x_tan - x_A), y_A + sb * (y_tan - y_A)
    tr = mtransforms.Affine2D().rotate_deg_around(bx, by, -th) + ax.transData
    bp = patches.Rectangle((bx - bw / 2, by), bw, bh, facecolor="#93c5fd", edgecolor="#1d4ed8", lw=2.2, zorder=6)
    bp.set_transform(tr)
    ax.add_patch(bp)
    ax.text(bx, by + bh / 2, f"m = {c['m']:g} kg", color="#1e3a8a", fontsize=10.5, fontweight="bold",
            ha="center", va="center", transform=tr, zorder=7)
    ax.plot(x_A, y_A, "o", ms=6, color="#1d4ed8", zorder=7)
    ax.text(x_A - 0.35, y_A + 0.15, "A", fontsize=14, fontweight="bold", color="#1d4ed8")
    ax.plot(0, 0, "o", ms=6, color="#1d4ed8", zorder=7)
    ax.text(0, -0.45, "B (Dip Nokta)", fontsize=11.5, fontweight="bold", color="#1d4ed8", ha="center")
    ax.plot(x_C, 0, "o", ms=6, color="#1d4ed8", zorder=7)
    ax.text(x_C, -0.45, "C", fontsize=13, fontweight="bold", color="#1d4ed8", ha="center")
    # L ölçüsü
    dist = 1.35
    nx, ny = math.sin(theta), math.cos(theta)
    p1 = (x_A + nx * dist, y_A + ny * dist)
    p2 = (x_tan + nx * dist, y_tan + ny * dist)
    for (px, py) in ((x_A, y_A), (x_tan, y_tan)):
        ax.plot([px, px + nx * (dist + 0.25)], [py, py + ny * (dist + 0.25)], color=CG, ls="--", lw=1.2)
    ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="<->", color=CD, lw=1.6))
    ax.text((p1[0] + p2[0]) / 2 + 0.18 * nx, (p1[1] + p2[1]) / 2 + 0.18 * ny, rf"$L = {L:.1f}\ \mathrm{{m}}$",
            color=CD, fontsize=11.5, fontweight="bold", rotation=-th, ha="center", va="bottom")
    # h ölçüsü
    ax.plot([x_A, x_A - 1.4], [y_A, y_A], color=CG, ls=":", lw=1.1)
    ax.plot([x_tan, x_A - 1.4], [y_tan, y_tan], color=CG, ls=":", lw=1.1)
    ax.annotate("", xy=(x_A - 1.0, y_A), xytext=(x_A - 1.0, y_tan), arrowprops=dict(arrowstyle="<->", color=CD, lw=1.6))
    ax.text(x_A - 1.25, (y_A + y_tan) / 2, rf"$h = {c['h1']:.2f}\ \mathrm{{m}}$", color=CD, fontsize=11,
            fontweight="bold", va="center", ha="right", rotation=90)
    # açı
    ax.plot([x_tan - 3.2, x_tan], [y_tan, y_tan], color=CG, ls="--", lw=1.2)
    ax.add_patch(patches.Arc((x_tan, y_tan), 2.2, 2.2, theta1=180 - th, theta2=180, color="#0284c7", lw=2, zorder=5))
    ax.text(x_tan - 1.65, y_tan + 0.42, rf"$\theta = {th:g}^\circ$", color="#0284c7", fontsize=11.5,
            fontweight="bold", ha="center", va="center")
    ax.plot(x_tan, y_tan, "o", ms=4.5, color="#d97706", zorder=6)
    ax.plot(0, R, "o", ms=5, color="#d97706")
    ax.plot([0, 0], [R, 0], color="#d97706", ls=":", lw=1.5)
    ax.plot([0, x_tan], [R, y_tan], color="#d97706", ls=":", lw=1.5)
    ax.text(0.18, R - 1.7, rf"$R = {R:.1f}\ \mathrm{{m}}$", color="#d97706", fontsize=11, fontweight="bold")
    ax.annotate("", xy=(x_C, -0.2), xytext=(0, -0.2), arrowprops=dict(arrowstyle="<->", color=CD, lw=1.6))
    ax.text(d_BC / 2, -0.45, rf"$d = {d_BC:.1f}\ \mathrm{{m}}$", color=CD, fontsize=11, fontweight="bold", ha="center")
    mx = x_A + 0.28 * (x_tan - x_A) - nx * 0.55
    my = y_A + 0.28 * (y_tan - y_A) - ny * 0.55
    ax.text(mx, my, rf"$\mu_{{k1}} = {c['mu1']:.2f}$", fontsize=11.5, fontweight="bold", color="#b45309",
            rotation=-th, ha="center", va="top")
    ax.text(d_BC / 2, 0.35, rf"$\mu_{{k2}} = {c['mu2']:.2f}$", fontsize=11.5, fontweight="bold", color="#b45309", ha="center")
    ax.text((x_C + x_wall) / 2, 1.15, rf"$k = {c['k']:g}\ \mathrm{{N/m}}$", fontsize=11.5, fontweight="bold",
            color=CS, ha="center")
    ax.text((x_C + x_wall) / 2, 0.85, r"$(\mu = 0\text{, sürtünmesiz kılavuz})$", fontsize=9, fontstyle="italic",
            color="#475569", ha="center")
    ax.set_xlim(x_A - 2.1, x_wall + 0.9)
    ax.set_ylim(-0.85, max(y_A + ny * (dist + 0.5), R) + 0.5)
    plt.tight_layout()
    plt.savefig(yol, dpi=300, bbox_inches="tight")
    plt.close()


def sekil_scd(p, yol):
    c = coz(p)
    th = c["th"]
    theta = math.radians(th)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), dpi=300)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-2.5, 2.5)
        ax.set_ylim(-2.2, 2.6)
    ax1.set_title("Serbest Cisim Diyagramı (SCD)", fontsize=13, fontweight="bold", pad=15, color="#1e293b")
    ax2.set_title("Kinetik Diyagram", fontsize=13, fontweight="bold", pad=15, color="#1e293b")
    for ax in (ax1, ax2):
        rx = np.linspace(-2.2, 2.2, 50)
        ax.plot(rx, -math.tan(theta) * rx - 0.55, color="#cbd5e1", ls="--", lw=1.5, zorder=1)
        tb = mtransforms.Affine2D().rotate_deg(-th) + ax.transData
        bp = patches.Rectangle((-0.7, -0.45), 1.4, 0.9, facecolor="#e0f2fe", edgecolor="#0284c7", lw=2, zorder=2)
        bp.set_transform(tb)
        ax.add_patch(bp)
        ax.plot(0, 0, "o", color="#0284c7", ms=5, zorder=3)
    nx, ny = math.sin(theta), math.cos(theta)
    tx, ty = math.cos(theta), -math.sin(theta)
    ar = lambda ax, xy, col, lw, **k: ax.annotate("", xy=xy, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=col, lw=lw, **k))
    ar(ax1, (nx * 1.8, ny * 1.8), "#16a34a", 2.4)
    ax1.text(nx * 1.95, ny * 1.95, rf"$N_1 = {c['N1']:.2f}\ \mathrm{{N}}$", color="#16a34a", fontsize=11, fontweight="bold", ha="left", va="bottom")
    ar(ax1, (0, -1.8), "#dc2626", 2.4)
    ax1.text(0.15, -1.85, rf"$W = mg = {c['W']:.2f}\ \mathrm{{N}}$", color="#dc2626", fontsize=11, fontweight="bold", ha="left", va="center")
    ar(ax1, (-nx * 1.5, -ny * 1.5), "#f87171", 1.6, ls=":")
    ax1.text(-nx * 1.6, -ny * 1.6 - 0.1, rf"$W_y = W\cos {th:g}^\circ$", color="#b91c1c", fontsize=9.5, ha="right")
    ar(ax1, (tx * 1.4, ty * 1.4), "#f87171", 1.6, ls=":")
    ax1.text(tx * 1.45, ty * 1.45 - 0.25, rf"$W_x = W\sin {th:g}^\circ$", color="#b91c1c", fontsize=9.5, ha="left")
    ar(ax1, (-tx * 1.4, ty * -1.4), "#d97706", 2.4)
    ax1.text(-tx * 1.45 - 0.1, -ty * 1.45 + 0.15, rf"$F_{{s1}} = \mu_{{k1}} N_1 = {c['Fs1']:.2f}\ \mathrm{{N}}$",
             color="#b45309", fontsize=10.5, fontweight="bold", ha="right")
    ar(ax2, (tx * 1.8, ty * 1.8), "#2563eb", 3.0)
    ax2.text(tx * 1.9, ty * 1.9 - 0.2, r"$m \cdot a$", color="#1d4ed8", fontsize=13, fontweight="bold", ha="left", va="center")
    ax2.text(tx * 1.9, ty * 1.9 - 0.55, rf"$(a = {c['a']:.2f}\ \mathrm{{m/s^2}})$", color="#1e40af", fontsize=10.5, fontstyle="italic")
    fig.text(0.505, 0.48, "=", fontsize=26, fontweight="bold", color="#475569", ha="center", va="center")
    plt.tight_layout()
    plt.savefig(yol, dpi=300, bbox_inches="tight")
    plt.close()


def uret(set_adi, grup, cikis):
    """(soru md parçası, çözüm md parçası) döndürür; şekilleri cikis klasörüne yazar."""
    p = SETLER[set_adi][grup]
    cikis = Path(cikis)
    s1, s2 = f"sekil_klasik_{grup}.png", f"sekil_scd_{grup}.png"
    sekil_soru(p, cikis / s1)
    sekil_scd(p, cikis / s2)
    m = metin(p).replace(":\n1. ", ":\n\n1. ")
    return m.replace("SEKIL", s1), cozum(p, s2)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for g, p in SETLER["telafi"].items():
        c = coz(p)
        print(g, {k: round(c[k], 3) for k in ("N1", "a", "vB", "NB", "vC", "x", "Fy", "amaks")})
