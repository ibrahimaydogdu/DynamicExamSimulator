"""Ünite 6 (Rijit cismin düzlemsel kinematiği) parametrik sayısal sorular - final sınavı havuzu.
Sorular md bankasındaki konulardan esinlenmiştir; sayıları değiştirilebilir, şekil gerekenler matplotlib ile çizilir.
Çalıştır: python u6.py (varsayılan değerlerle beklenen sonuçları doğrular)."""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from core import P, Soru, calistir
import cizimler_f as cf

U = 6
S = []


def ekle(**kw):
    kw.setdefault("md_kontrol", False)
    S.append(Soru(unite=U, **kw))


rad = math.radians


# ---------------------------------------------------------------- şekiller
def cizim_merdiven(v, yol):
    """Duvara/yere dayalı kayan çubuk: A yerde (sağa v_A), B duvarda."""
    th, L = rad(v["th"]), v["L"]
    fig, ax = plt.subplots(figsize=(3.4, 2.8), dpi=200)
    ax.set_aspect("equal")
    ax.axis("off")
    xa, yb = L * math.cos(th), L * math.sin(th)
    ax.plot([0, 0], [0, yb * 1.25], color="#334155", lw=3)
    ax.plot([0, xa * 1.3], [0, 0], color="#334155", lw=3)
    for t in range(0, 11):
        ax.plot([0, -0.07 * L], [yb * 1.25 * t / 10, yb * 1.25 * t / 10 - 0.07 * L], color="#94a3b8", lw=1)
    ax.plot([0, xa], [yb, 0], color="#2563eb", lw=4, solid_capstyle="round")
    ax.plot([0, xa], [yb, 0], "o", color="#1e3a8a", ms=6)
    ax.text(xa + 0.04 * L, 0.06 * L, "A", fontsize=12, fontweight="bold")
    ax.text(0.05 * L, yb + 0.02 * L, "B", fontsize=12, fontweight="bold")
    ax.annotate("", xy=(xa + 0.45 * L, -0.12 * L), xytext=(xa, -0.12 * L), arrowprops=dict(arrowstyle="->", color="#dc2626", lw=2))
    ax.text(xa + 0.22 * L, -0.30 * L, f"$v_A = {v['vA']:g}$ m/s", color="#dc2626", ha="center", fontsize=10)
    ax.text(xa / 2 + 0.07 * L, yb / 2 + 0.07 * L, f"$L = {L:g}$ m", rotation=-v["th"], fontsize=10, color="#1e293b")
    ax.text(xa - 0.28 * L, 0.04 * L, rf"$\theta = {v['th']:g}^\circ$", fontsize=10, color="#0284c7", ha="right")
    ax.set_xlim(-0.2 * L, xa + 0.7 * L)
    ax.set_ylim(-0.45 * L, yb * 1.3)
    fig.savefig(yol, bbox_inches="tight")
    plt.close(fig)


def cizim_krank(v, yol):
    """Krank AB yatay, B'den C kayıcısına bağlı BC çubuğu; C yatay kılavuzda h kadar aşağıda."""
    r, l, h = v["r"], v["l"], v["h"]
    xc = r + math.sqrt(l * l - h * h)
    fig, ax = plt.subplots(figsize=(4.2, 2.4), dpi=200)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([-0.3 * r, xc + 0.5 * r], [-h, -h], color="#334155", lw=3)
    ax.plot([0, r], [0, 0], color="#2563eb", lw=5, solid_capstyle="round")
    ax.plot([r, xc], [0, -h], color="#059669", lw=4, solid_capstyle="round")
    ax.plot([0, r, xc], [0, 0, -h], "o", color="#1e3a8a", ms=6)
    ax.add_patch(plt.Rectangle((xc - 0.12 * r, -h - 0.1 * r), 0.24 * r, 0.2 * r, fc="#fde68a", ec="#92400e", lw=1.5, zorder=3))
    ax.text(-0.08 * r, 0.08 * r, "A", fontsize=12, fontweight="bold", ha="right")
    ax.text(r + 0.03 * r, 0.1 * r, "B", fontsize=12, fontweight="bold")
    ax.text(xc + 0.05 * r, -h + 0.18 * r, "C", fontsize=12, fontweight="bold")
    ax.text(r / 2, 0.12 * r, f"AB = {r:g} m", ha="center", fontsize=9)
    ax.text((r + xc) / 2 + 0.1 * r, -h / 2 + 0.1 * r, f"BC = {l:g} m", fontsize=9, color="#065f46")
    ax.annotate("", xy=(r, -h), xytext=(r, 0), arrowprops=dict(arrowstyle="<->", color="#64748b"))
    ax.text(r - 0.04 * r, -h / 2, f"h = {h:g} m", ha="right", fontsize=9, color="#475569")
    ax.annotate("", xy=(r * 0.5, 0.45 * r), xytext=(r * 0.85, 0.3 * r),
                arrowprops=dict(arrowstyle="->", color="#dc2626", connectionstyle="arc3,rad=0.4", lw=1.8))
    ax.text(r * 0.55, 0.55 * r, rf"$\omega_{{AB}} = {v['w']:g}$ rad/s", color="#dc2626", fontsize=9, ha="center")
    ax.set_xlim(-0.4 * r, xc + 0.6 * r)
    ax.set_ylim(-h - 0.4 * r, 0.9 * r)
    fig.savefig(yol, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- KOLAY
ekle(no=1, zorluk="kolay",
     sekil={"cizim": cf.cizim_disli},
     params={"wA": P(40, "rad/s", 20, 60, 10), "rA": P(20, "mm", 20, 40, 10), "rB": P(50, "mm", 50, 100, 10)},
     kisit=lambda wA, rA, rB: rB > rA and (wA * rA / rB) == round(wA * rA / rB, 2),
     metin="Bir elektrik motoru A dişlisini $\\omega_A = {wA}$ rad/s sabit açısal hızla döndürmektedir. A dişlisinin yarıçapı {rA} mm, ona temas eden B dişlisinin yarıçapı {rB} mm'dir. B dişlisinin açısal hızı kaç rad/s'dir?",
     hesap=lambda wA, rA, rB: dict(wB=wA * rA / rB, v=wA * rA / 1000),
     cevap=("wB", "rad/s", 2),
     celdirici=lambda v: [v["wA"] * v["rB"] / v["rA"], v["wA"] * (v["rA"] / v["rB"]) ** 2, v["wA"] * v["rA"] / (v["rA"] + v["rB"]),
                          v["wA"] * (v["rB"] - v["rA"]) / v["rB"], v["wA"] * v["rA"] / 1000],
     beklenen={"wB": 16.0},
     cozum="""Temas noktasında iki dişlinin çizgisel hızı eşittir: $v = \\omega_A r_A = \\omega_B r_B$\\
$\\omega_B = \\omega_A r_A / r_B = {wA} \\cdot {rA} / {rB} = {wB:.2f}$ rad/s""")

ekle(no=2, zorluk="kolay",
     sekil={"cizim": cf.cizim_disk2},
     params={"w0": P(2, "rad/s", 2, 8, 2), "al": P(1, "rad/s²", 1, 4, 1), "t": P(2, "s", 1, 4, 1), "r": P(0.15, "m", 0.1, 0.5, 0.05)},
     metin="Yarıçapı $r = {r}$ m olan bir disk, $\\omega_0 = {w0}$ rad/s ilk açısal hızıyla dönmekte ve $\\alpha = {al}$ rad/s² sabit açısal ivmeyle hızlanmaktadır. $t = {t}$ s sonra diskin kenarındaki bir noktanın hızı kaç m/s olur?",
     hesap=lambda w0, al, t, r: dict(w=w0 + al * t, v=(w0 + al * t) * r),
     cevap=("v", "m/s", 3),
     celdirici=lambda v: [v["w0"] * v["r"], v["al"] * v["t"] * v["r"], (v["w0"] + v["al"] * v["t"]) / v["r"],
                          (v["w0"] * v["t"] + 0.5 * v["al"] * v["t"] ** 2) * v["r"], (v["w0"] + v["al"] * v["t"]) ** 2 * v["r"]],
     beklenen={"v": 0.6},
     cozum="""$\\omega = \\omega_0 + \\alpha t = {w0} + {al}\\cdot{t} = {w:.2f}$ rad/s\\
$v = \\omega r = {w:.2f}\\cdot{r} = {v:.3f}$ m/s""")

ekle(no=3, zorluk="kolay",
     sekil={"cizim": cf.cizim_teker},
     params={"r": P(0.3, "m", 0.2, 0.6, 0.1), "w": P(5, "rad/s", 4, 12, 2)},
     metin="Yarıçapı $r = {r}$ m olan bir tekerlek yatay yolda kaymadan yuvarlanmaktadır ve açısal hızı $\\omega = {w}$ rad/s'dir. Tekerleğin en üst noktasının yere göre hızı kaç m/s'dir?",
     hesap=lambda r, w: dict(vO=w * r, vB=2 * w * r),
     cevap=("vB", "m/s", 3),
     celdirici=lambda v: [v["vO"], 3 * v["vO"], 4 * v["vO"], 0.5 * v["vO"], v["w"] * v["r"] * math.sqrt(2)],
     beklenen={"vB": 3.0},
     cozum="""Kaymadan yuvarlanmada yerle temas noktası anlık dönme merkezidir (IC). Merkez: $v_O = \\omega r = {w}\\cdot{r} = {vO:.3f}$ m/s\\
En üst nokta IC'ye $2r$ uzaklıktadır: $v_B = \\omega (2r) = {vB:.3f}$ m/s""")

# ---------------------------------------------------------------- ORTA
ekle(no=4, zorluk="orta",
     sekil={"cizim": cf.cizim_disk4},
     params={"w0": P(8, "rad/s", 4, 10, 2), "al": P(6, "rad/s²", 2, 8, 2), "N": P(2, "tur", 1, 4, 1)},
     metin="$\\omega_0 = {w0}$ rad/s ilk açısal hızıyla dönmekte olan bir disk, $\\alpha = {al}$ rad/s² sabit açısal ivmeyle hızlanmaktadır. Disk {N} tam tur attıktan sonraki açısal hızı kaç rad/s olur?",
     hesap=lambda w0, al, N: dict(th=2 * math.pi * N, w=math.sqrt(w0 ** 2 + 2 * al * 2 * math.pi * N)),
     cevap=("w", "rad/s", 2),
     celdirici=lambda v: [math.sqrt(v["w0"] ** 2 + 2 * v["al"] * v["N"]), v["w0"] + v["al"] * v["N"], math.sqrt(v["w0"] ** 2 + v["al"] * v["th"]),
                          v["w0"] ** 2 + 2 * v["al"] * v["th"], math.sqrt(2 * v["al"] * v["th"])],
     beklenen={"w": 14.657},
     cozum="""$\\theta = {N}\\cdot 2\\pi = {th:.3f}$ rad\\
$\\omega^2 = \\omega_0^2 + 2\\alpha\\theta = {w0}^2 + 2\\cdot{al}\\cdot{th:.3f}$\\
$\\omega = {w:.2f}$ rad/s""")

ekle(no=5, zorluk="orta",
     sekil={"cizim": cf.cizim_disk5},
     params={"w0": P(2, "rad/s", 2, 6, 2), "al": P(3, "rad/s²", 2, 6, 2), "t": P(2, "s", 1, 3, 1), "r": P(0.5, "m", 0.4, 1.0, 0.1)},
     metin="Yarıçapı $r = {r}$ m olan bir disk $\\omega_0 = {w0}$ rad/s ilk açısal hızıyla dönmekte ve $\\alpha = {al}$ rad/s² sabit açısal ivmeyle hızlanmaktadır. $t = {t}$ s anında diskin kenarındaki bir noktanın toplam ivmesinin büyüklüğü kaç m/s²'dir?",
     hesap=lambda w0, al, t, r: dict(w=w0 + al * t, at=al * r, an=(w0 + al * t) ** 2 * r,
                                     a=r * math.sqrt(al ** 2 + (w0 + al * t) ** 4)),
     cevap=("a", "m/s²", 2),
     celdirici=lambda v: [v["an"], v["at"], v["at"] + v["an"], v["r"] * math.sqrt(v["al"] ** 2 + v["w"] ** 2),
                          v["r"] * math.sqrt(v["al"] ** 2 + v["w0"] ** 4)],
     beklenen={"a": 32.035},
     cozum="""$\\omega = \\omega_0 + \\alpha t = {w:.2f}$ rad/s\\
$a_t = \\alpha r = {at:.3f}$ m/s², $a_n = \\omega^2 r = {an:.3f}$ m/s²\\
$a = \\sqrt{{a_t^2 + a_n^2}} = {a:.2f}$ m/s²""")

ekle(no=6, zorluk="orta",
     params={"L": P(2, "m", 1.5, 4, 0.5), "vA": P(2, "m/s", 1, 4, 1), "th": P(60, "°", 30, 60, 15)},
     sekil={"cizim": cizim_merdiven},
     metin="Şekildeki $L = {L}$ m uzunluğundaki çubuğun A ucu yatay zeminde, B ucu düşey duvarda kaymaktadır. A ucu duvardan uzaklaşarak $v_A = {vA}$ m/s hızla hareket etmektedir. Çubuk yatayla $\\theta = {th}^\\circ$ açı yaptığı anda B ucunun hızı kaç m/s'dir?",
     hesap=lambda L, vA, th: dict(w=vA / (L * math.sin(rad(th))), vB=vA / math.tan(rad(th))),
     cevap=("vB", "m/s", 3),
     celdirici=lambda v: [v["vA"] * math.tan(rad(v["th"])), v["vA"] * math.cos(rad(v["th"])), v["vA"] * math.sin(rad(v["th"])),
                          v["w"], v["vA"] * v["L"] / math.tan(rad(v["th"]))],
     beklenen={"vB": 1.155},
     cozum="""IC: A'daki hız yataydır, B'deki hız düşeydir. IC noktası A'nın üstünde, B'nin yanındadır.\\
$r_{{A/IC}} = L\\sin\\theta$, $r_{{B/IC}} = L\\cos\\theta$\\
$\\omega = v_A / (L\\sin\\theta) = {vA}/({L}\\cdot\\sin{th}^\\circ) = {w:.3f}$ rad/s\\
$v_B = \\omega L\\cos\\theta = v_A/\\tan\\theta = {vB:.3f}$ m/s""")

ekle(no=7, zorluk="orta",
     sekil={"cizim": cf.cizim_radyal},
     params={"w": P(8, "rad/s", 4, 10, 2), "al": P(5, "rad/s²", 2, 6, 1), "vr": P(3, "m/s", 1, 4, 1), "r": P(0.3, "m", 0.2, 0.5, 0.1)},
     metin="Düzlemde sabit O noktası etrafında dönen bir disk üzerindeki radyal kanalda küçük bir bilye merkezden dışarı doğru hareket etmektedir. Diskin açısal hızı $\\omega = {w}$ rad/s, açısal ivmesi $\\alpha = {al}$ rad/s²'dir. Bilye O'dan $r = {r}$ m uzaktayken diske göre radyal hızı $v_{{rel}} = {vr}$ m/s'dir (diske göre radyal ivmesi sıfırdır). Bilyenin mutlak ivmesinin enine ($\\theta$ yönündeki) bileşeni kaç m/s²'dir?",
     hesap=lambda w, al, vr, r: dict(a_th=r * al + 2 * w * vr, ar=-w ** 2 * r),
     cevap=("a_th", "m/s²", 2),
     celdirici=lambda v: [v["r"] * v["al"], 2 * v["w"] * v["vr"], v["r"] * v["al"] - 2 * v["w"] * v["vr"], v["w"] ** 2 * v["r"],
                          v["r"] * v["al"] + v["w"] * v["vr"]],
     beklenen={"a_th": 49.5},
     cozum="""Dönen eksenlerde (polar) ivme: $a_\\theta = r\\alpha + 2\\omega v_{{rel}}$ (Coriolis terimi dahil)\\
$a_\\theta = {r}\\cdot{al} + 2\\cdot{w}\\cdot{vr} = {a_th:.2f}$ m/s²""")

# ---------------------------------------------------------------- ZOR

ekle(no=8, zorluk="zor",
     params={"w": P(10, "rad/s", 6, 12, 2), "r": P(0.3, "m", 0.2, 0.4, 0.1),
             "l": P(0.5, "m", 0.5, 1.3, 0.1, liste=(0.5, 0.5, 1.0, 1.0, 1.3)),
             "h": P(0.3, "m", 0.3, 0.8, 0.1, liste=(0.3, 0.4, 0.6, 0.8, 0.5))},
     kisit=lambda w, r, l, h: (l, h) in {(0.5, 0.3), (0.5, 0.4), (1.0, 0.6), (1.0, 0.8), (1.3, 0.5)},
     sekil={"cizim": cizim_krank},
     metin="Şekildeki mekanizmada AB koluna $\\omega_{{AB}} = {w}$ rad/s sabit açısal hız verilmiştir. Gösterilen anda AB kolu yataydır ve $AB = {r}$ m, $BC = {l}$ m'dir. C kayıcısı, A'nın $h = {h}$ m altındaki yatay kılavuzda hareket etmektedir. Bu anda kayıcının (C) hızı kaç m/s'dir?",
     hesap=lambda w, r, l, h: dict(vB=w * r, d=math.sqrt(l * l - h * h), wBC=w * r / math.sqrt(l * l - h * h),
                                   vC=w * r / math.sqrt(l * l - h * h) * h),
     cevap=("vC", "m/s", 3),
     celdirici=lambda v: [v["vB"], v["wBC"], v["vB"] * v["h"] / v["l"], v["vB"] * v["d"] / v["h"], v["wBC"] * v["l"]],
     beklenen={"vC": 2.25},
     cozum="""$v_B = \\omega_{{AB}} r_{{AB}} = {w}\\cdot{r} = {vB:.3f}$ m/s (AB yatay olduğu için düşeydir).\\
C'nin hızı yatay olduğundan BC çubuğunun IC'si: B'den yatay, C'den düşey çizilen doğruların kesişimidir.\\
$r_{{B/IC}} = \\sqrt{{BC^2 - h^2}} = {d:.3f}$ m, $r_{{C/IC}} = h = {h}$ m\\
$\\omega_{{BC}} = v_B / r_{{B/IC}} = {wBC:.3f}$ rad/s\\
$v_C = \\omega_{{BC}} r_{{C/IC}} = {vC:.3f}$ m/s""")

ekle(no=9, zorluk="zor",
     params={"L": P(2, "m", 2, 5, 1), "vA": P(2, "m/s", 1, 4, 1), "th": P(60, "°", 30, 60, 15)},
     sekil={"cizim": cizim_merdiven},
     metin="Şekildeki $L = {L}$ m uzunluğundaki çubuğun A ucu yatay zeminde, B ucu düşey duvarda kaymaktadır. A ucu duvardan uzaklaşırken sabit $v_A = {vA}$ m/s hızına sahiptir ($a_A = 0$). Çubuk yatayla $\\theta = {th}^\\circ$ açı yaptığı anda çubuğun açısal ivmesinin büyüklüğü kaç rad/s²'dir?",
     hesap=lambda L, vA, th: dict(w=vA / (L * math.sin(rad(th))), al=(vA / (L * math.sin(rad(th)))) ** 2 / math.tan(rad(th))),
     cevap=("al", "rad/s²", 3),
     celdirici=lambda v: [v["w"] ** 2, v["w"] ** 2 * math.tan(rad(v["th"])), v["w"] / math.tan(rad(v["th"])), v["w"] ** 2 * math.sin(rad(v["th"])),
                          v["w"] ** 2 * math.cos(rad(v["th"]))],
     beklenen={"al": 0.7698},
     cozum="""$\\omega = v_A/(L\\sin\\theta) = {w:.3f}$ rad/s\\
A noktası için bağıl ivme: $a_A = a_B + \\alpha\\times r_{{A/B}} - \\omega^2 r_{{A/B}}$. $a_A = 0$ ve $a_B$ düşey olduğundan yatay bileşen denklemi:\\
$0 = \\alpha L\\sin\\theta - \\omega^2 L\\cos\\theta \\Rightarrow \\alpha = \\omega^2\\cot\\theta$\\
$\\alpha = {w:.3f}^2/\\tan{th}^\\circ = {al:.3f}$ rad/s²""")

ekle(no=10, zorluk="zor",
     sekil={"cizim": cf.cizim_makara},
     params={"R": P(0.3, "m", 0.2, 0.4, 0.1), "r": P(0.15, "m", 0.1, 0.15, 0.05), "v": P(0.6, "m/s", 0.3, 0.9, 0.3)},
     kisit=lambda R, r, v: r < R,
     metin="Yarıçapı $R = {R}$ m olan ve iç göbeğinin yarıçapı $r = {r}$ m olan bir makara yatay zeminde kaymadan yuvarlanabilmektedir. İç göbeğin alt noktasından yatay olarak sarılı ip, sağa doğru $v = {v}$ m/s hızla çekilmektedir. Makara merkezinin hızı kaç m/s'dir?",
     hesap=lambda R, r, v: dict(w=v / (R - r), vG=v / (R - r) * R),
     cevap=("vG", "m/s", 3),
     celdirici=lambda v: [v["v"] * v["R"] / (v["R"] + v["r"]), v["v"], v["v"] * v["r"] / (v["R"] - v["r"]), v["v"] * (v["R"] - v["r"]) / v["R"], 0.5 * v["v"]],
     beklenen={"vG": 1.2},
     cozum="""Yerle temas noktası IC'dir. İpin çekildiği nokta (iç göbeğin alt noktası) IC'ye $R-r = {R}-{r}$ m uzaklıktadır.\\
$\\omega = v/(R-r) = {v}/({R}-{r}) = {w:.3f}$ rad/s\\
$v_G = \\omega R = {w:.3f}\\cdot{R} = {vG:.3f}$ m/s""")


if __name__ == "__main__":
    import sys
    from core import MD
    sys.stdout.reconfigure(encoding="utf-8")
    from core import render, varsayilan
    kotu = 0
    for s in S:
        p = varsayilan(s)
        try:
            metin, cozum, vals = render(s, p)
        except Exception as e:
            print("HATA", s.id, e); kotu += 1; continue
        h = [f"{k}: {vals[k]} != {b}" for k, b in s.beklenen.items() if abs(vals[k] - b) > 1e-3 * max(1, abs(b))]
        ced = s.celdirici(vals) if s.celdirici else []
        print(("OK   " if not h else "HATA ") + s.id, *h, f"| cevap={vals[s.cevap[0]]:.4f}")
        kotu += bool(h)
    print("hatalı:", kotu)
