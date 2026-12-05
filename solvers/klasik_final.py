"""Final sınavı klasik soruları (parametrik, gruba özel sayılar).

  zor   (Ünite 7): ucuna nokta kütle bağlı çubuk sarkaç - atalet momenti, açısal ivme, pim tepkileri, enerji
  kolay (Ünite 8): yay-kütle sistemi - doğal frekans, hareket denklemi, genlik, maksimum hız/ivme, sönüm oranı
uret(tur, grup, cikis, no) -> (soru md, çözüm md); şekilleri cikis klasörüne yazar.
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

G = 9.81
# zor: (m çubuk kg, M uç kütle kg, L m)
ZOR = {"A": (6, 4, 1.2), "B": (8, 2, 1.5), "C": (5, 5, 1.0), "D": (9, 3, 0.8)}
# kolay: (m kg, k N/m, x0 m, v0 m/s, c N·s/m)
KOLAY = {"A": (2, 800, 0.05, 1.0, 40), "B": (5, 500, 0.08, 0.6, 30), "C": (4, 900, 0.04, 0.9, 24), "D": (10, 1000, 0.05, 0.9, 160)}
PUAN = 20


def f(v, n=2):
    return f"{v:.{n}f}"


# ================================================================ ZOR (Ünite 7)
def zor_coz(p):
    m, M, L = p
    c = dict(m=m, M=M, L=L, mt=m + M)
    c["d"] = (m * L / 2 + M * L) / c["mt"]
    c["IA"] = m * L * L / 3 + M * L * L
    c["Ig"] = m * L * L / 12 + m * (L / 2 - c["d"]) ** 2 + M * (L - c["d"]) ** 2  # G'ye göre (kontrol)
    c["MA"] = (m / 2 + M) * G * L            # yatayda A'ya göre moment
    c["al"] = c["MA"] / c["IA"]
    c["aGy"] = c["d"] * c["al"]
    c["Ay0"] = c["mt"] * (G - c["aGy"])
    c["w2"] = (m + 2 * M) * G * L / c["IA"]
    c["w"] = math.sqrt(c["w2"])
    c["an"] = c["d"] * c["w2"]
    c["Ay1"] = c["mt"] * (G + c["an"])
    c["vB"] = c["w"] * L
    return c


def zor_sekil(p, yol):
    c = zor_coz(p)
    L = c["L"]
    fig, ax = plt.subplots(figsize=(6.0, 3.0), dpi=200)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([-0.25, 0.25], [0, 0], color="#334155", lw=3)
    for x in np.linspace(-0.25, 0.25, 8):
        ax.plot([x, x - 0.08], [0, 0.09], color="#94a3b8", lw=1)
    ax.plot([0, L], [0, 0], color="#2563eb", lw=6, solid_capstyle="round")
    ax.plot(L, 0, "o", ms=17, color="#dc2626", mec="#7f1d1d")
    ax.plot([0, 0], [0, -L], color="#2563eb", lw=6, ls=(0, (2, 2)), alpha=0.35, solid_capstyle="round")
    ax.plot(0, -L, "o", ms=17, color="#dc2626", alpha=0.35)
    ax.plot(0, 0, "o", ms=8, color="#0f172a", zorder=5)
    ax.text(-0.05, 0.1, "A", fontsize=13, fontweight="bold", ha="right")
    ax.text(L, 0.14, "B", fontsize=13, fontweight="bold", ha="center")
    ax.text(L / 2, 0.34, rf"$m = {c['m']:g}$ kg, $L = {L:g}$ m", ha="center", fontsize=10.5)
    ax.text(L + 0.15, 0.0, rf"$M = {c['M']:g}$ kg (nokta kütle)", fontsize=10.5, color="#991b1b", va="center")
    ax.text(L + 0.15, -0.28, "(1) yatay konum: ilk hızsız bırakılır", fontsize=9, color="#475569", va="center")
    ax.text(0.12, -L, "(2) düşey konum", fontsize=9, color="#475569", va="center")
    th = np.linspace(0, -math.pi / 2, 30)
    ax.plot(0.45 * L * np.cos(th), 0.45 * L * np.sin(th), color="#64748b", lw=1.2)
    ax.annotate("", xy=(0.45 * L * math.cos(th[-1]), 0.45 * L * math.sin(th[-1])), xytext=(0.45 * L * math.cos(th[-3]), 0.45 * L * math.sin(th[-3])),
                arrowprops=dict(arrowstyle="->", color="#64748b"))
    ax.set_xlim(-0.35, L + 2.6)
    ax.set_ylim(-L - 0.2, 0.6)
    fig.savefig(yol, bbox_inches="tight")
    plt.close(fig)


def zor_soru(p, sekil):
    c = zor_coz(p)
    return f"""Kütlesi $m = {c['m']:g}\\ \\mathrm{{kg}}$ ve uzunluğu $L = {c['L']:g}\\ \\mathrm{{m}}$ olan homojen ince bir AB çubuğunun B ucuna, kütlesi $M = {c['M']:g}\\ \\mathrm{{kg}}$ olan küçük bir top (nokta kütle) sıkıca bağlanmıştır. Sistem, A ucundan sürtünmesiz bir pimle düşey düzlemde dönebilecek şekilde mesnetlenmiştir ve **(1) yatay konumdan ilk hızsız ($\\omega = 0$)** serbest bırakılmaktadır. $g = 9.81\\ \\mathrm{{m/s^2}}$ alınız ve çubuğun kalınlığını ihmal ediniz.

![Şekil: Sistem]({sekil}){{width=4.6in}}

**(a) Serbest Cisim ve Kinetik Diyagram [5 Puan]**
Bırakıldığı andaki serbest cisim diyagramını ve kinetik diyagramı ($m a_G$, $I\\alpha$) çiziniz. A noktasına göre toplam kütle atalet momentini ($I_A$), sistemin ağırlık merkezinin A'dan uzaklığını ($d$) ve bırakıldığı andaki açısal ivmeyi ($\\alpha$) bulunuz.

**(b) Pim Tepkileri [5 Puan]**
Bırakıldığı anda A pimindeki yatay ve düşey tepki bileşenlerini ($A_x$, $A_y$) hesaplayınız.

**(c) Düşey Konumdaki Açısal Hız [5 Puan]**
Sistem düşey konuma (2) geldiği anda ($\\theta = 90^\\circ$) iş-enerji ilkesini kullanarak açısal hızını ($\\omega$) ve B ucunun hızını ($v_B$) bulunuz.

**(d) Düşey Konumdaki Pim Tepkisi [5 Puan]**
Düşey konumda açısal ivmeyi ($\\alpha$) ve A pimindeki tepki bileşenlerini ($A_x$, $A_y$) bulunuz.
"""


def zor_cozum(p, sekil):
    c = zor_coz(p)
    m, M, L = c["m"], c["M"], c["L"]
    return f"""**KLASİK SORU (Ünite 7, zor) — ÇÖZÜM VE PUANLAMA ANAHTARI ({PUAN} PUAN)**

$m = {m:g}$ kg, $M = {M:g}$ kg, $L = {L:g}$ m, $W_{{toplam}} = (m+M)g = {f(c['mt'] * G)}\\ \\mathrm{{N}}$

**(a) [5 puan]**

$I_A = \\frac{{1}}{{3}}mL^2 + ML^2 = \\frac{{1}}{{3}}({m:g})({L:g})^2 + ({M:g})({L:g})^2 = \\mathbf{{{f(c['IA'], 3)}\\ kg\\cdot m^2}}$

$d = \\dfrac{{m(L/2) + M L}}{{m+M}} = \\dfrac{{{m:g}({L / 2:g}) + {M:g}({L:g})}}{{{c['mt']:g}}} = \\mathbf{{{f(c['d'], 4)}\\ m}}$

Yatayda $\\omega=0$: $\\Sigma M_A = I_A\\alpha$ (A noktasında $A_x, A_y$ moment yapmaz):

$mg\\dfrac{{L}}{{2}} + MgL = I_A\\alpha \\Rightarrow {f(c['MA'], 3)} = {f(c['IA'], 3)}\\,\\alpha \\Rightarrow \\alpha = \\mathbf{{{f(c['al'], 3)}\\ rad/s^2}}$ (saat yönü)

**(b) [5 puan]** Bırakıldığı anda $\\omega = 0$ olduğundan $a_{{G,n}} = 0$, $a_{{G,t}} = d\\alpha = {f(c['aGy'], 3)}\\ \\mathrm{{m/s^2}}$ (aşağı).

$\\Sigma F_x = 0 \\Rightarrow A_x = \\mathbf{{0}}$

$\\Sigma F_y:\\ (m+M)g - A_y = (m+M)\\,d\\alpha \\Rightarrow A_y = {f(c['mt'] * G)} - {c['mt']:g}({f(c['aGy'], 3)}) = \\mathbf{{{f(c['Ay0'])}\\ N}}$ (yukarı)

**(c) [5 puan]** Düşey konuma inerken çubuğun ağırlık merkezi $L/2$, top ise $L$ kadar alçalır. $T_1 = 0$, $T_2 = \\frac{{1}}{{2}}I_A\\omega^2$:

$mg\\dfrac{{L}}{{2}} + MgL = \\tfrac{{1}}{{2}}I_A\\omega^2 \\Rightarrow {f(c['MA'], 3)} = \\tfrac{{1}}{{2}}({f(c['IA'], 3)})\\omega^2$

$\\omega^2 = {f(c['w2'], 3)} \\Rightarrow \\omega = \\mathbf{{{f(c['w'], 3)}\\ rad/s}}$, $v_B = \\omega L = \\mathbf{{{f(c['vB'], 3)}\\ m/s}}$

**(d) [5 puan]** Düşey konumda yerçekimi kuvvetinin A'ya göre momenti sıfırdır: $\\alpha = \\mathbf{{0}}$ ($a_{{G,t}} = 0$).

$a_{{G,n}} = d\\omega^2 = {f(c['d'], 4)}\\cdot{f(c['w2'], 3)} = {f(c['an'], 3)}\\ \\mathrm{{m/s^2}}$ (A'ya doğru, yukarı)

$\\Sigma F_x = 0 \\Rightarrow A_x = \\mathbf{{0}}$

$\\Sigma F_y:\\ A_y - (m+M)g = (m+M)\\,d\\omega^2 \\Rightarrow A_y = {f(c['mt'] * G)} + {c['mt']:g}({f(c['an'], 3)}) = \\mathbf{{{f(c['Ay1'])}\\ N}}$ (yukarı)

**Puanlama**

| Bölüm | Adım | Puan |
| :-- | :-- | :-: |
| (a) 5 | SCD ve kinetik diyagram ($mg$, $Mg$, $A_x$, $A_y$, $I_A\\alpha$) | 2 |
| | $I_A = {f(c['IA'], 3)}$ ve $d = {f(c['d'], 3)}$ | 1.5 |
| | $\\alpha = {f(c['al'], 2)}\\ \\mathrm{{rad/s^2}}$ | 1.5 |
| (b) 5 | $A_x = 0$ | 1 |
| | $a_G = d\\alpha$ ve $\\Sigma F_y$ denklemi | 2 |
| | $A_y = {f(c['Ay0'], 1)}\\ \\mathrm{{N}}$ | 2 |
| (c) 5 | İş-enerji denkleminin kurulması (iş: $mgL/2 + MgL$) | 2.5 |
| | $\\omega = {f(c['w'], 2)}\\ \\mathrm{{rad/s}}$, $v_B = {f(c['vB'], 2)}\\ \\mathrm{{m/s}}$ | 2.5 |
| (d) 5 | $\\alpha = 0$ ve $a_{{G,n}} = d\\omega^2$ | 2 |
| | $A_x = 0$, $A_y = {f(c['Ay1'], 1)}\\ \\mathrm{{N}}$ | 3 |
| **Toplam** | | **{PUAN}** |
"""


# ================================================================ KOLAY (Ünite 8)
def kolay_coz(p):
    m, k, x0, v0, c = p
    d = dict(m=m, k=k, x0=x0, v0=v0, c=c)
    d["wn"] = math.sqrt(k / m)
    d["fn"] = d["wn"] / (2 * math.pi)
    d["T"] = 1 / d["fn"]
    d["B"] = v0 / d["wn"]
    d["A"] = math.hypot(x0, d["B"])
    d["phi"] = math.degrees(math.atan2(d["B"], x0))
    d["vmax"] = d["A"] * d["wn"]
    d["amax"] = d["A"] * d["wn"] ** 2
    d["cc"] = 2 * math.sqrt(k * m)
    d["z"] = c / d["cc"]
    d["wd"] = d["wn"] * math.sqrt(1 - d["z"] ** 2) if d["z"] < 1 else 0.0
    return d


def kolay_sekil(p, yol):
    d = kolay_coz(p)
    fig, ax = plt.subplots(figsize=(6.0, 1.9), dpi=200)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([0, 0], [-0.15, 1.1], color="#0f172a", lw=4)
    for y in np.linspace(-0.15, 1.1, 8):
        ax.plot([0, -0.12], [y, y - 0.12], color="#64748b", lw=1.2)
    ax.plot([0, 4.6], [0, 0], color="#0f172a", lw=3)
    xs = np.linspace(0, 2.4, 33)
    ys = np.zeros_like(xs) + 0.45
    for i in range(2, 31):
        ys[i] += 0.17 * (1 if i % 2 else -1)
    ax.plot(xs, ys, color="#dc2626", lw=2)
    ax.add_patch(plt.Rectangle((2.4, 0), 0.9, 0.8, fc="#93c5fd", ec="#1d4ed8", lw=2))
    ax.text(2.85, 0.4, f"m = {d['m']:g} kg", ha="center", va="center", fontsize=10, fontweight="bold", color="#1e3a8a")
    ax.text(1.2, 0.95, f"k = {d['k']:g} N/m", ha="center", fontsize=10, color="#dc2626")
    ax.annotate("", xy=(4.0, 0.4), xytext=(3.3, 0.4), arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.6))
    ax.text(4.05, 0.4, "x", fontsize=11, va="center")
    ax.text(2.85, -0.28, "denge konumu: x = 0", ha="center", fontsize=8.5, color="#475569")
    ax.set_xlim(-0.3, 4.5)
    ax.set_ylim(-0.5, 1.25)
    fig.savefig(yol, bbox_inches="tight")
    plt.close(fig)


def kolay_soru(p, sekil):
    d = kolay_coz(p)
    return f"""Kütlesi $m = {d['m']:g}\\ \\mathrm{{kg}}$ olan bir blok, yay sabiti $k = {d['k']:g}\\ \\mathrm{{N/m}}$ olan doğrusal bir yaya bağlanmış ve sürtünmesiz yatay düzlemde hareket etmektedir. Blok, $t = 0$ anında denge konumundan $x_0 = {d['x0'] * 1000:g}\\ \\mathrm{{mm}}$ uzaktayken ($x$ pozitif yönde) $v_0 = {d['v0']:g}\\ \\mathrm{{m/s}}$ hızla ($x$ pozitif yönde) harekete bırakılmaktadır.

![Şekil: Yay-kütle sistemi]({sekil}){{width=4.6in}}

**(a) Hareket Denklemi ve Doğal Frekans [6 Puan]**
Bloğun serbest cisim diyagramını çiziniz. Newton'un 2. yasasından hareket denklemini yazınız; doğal açısal frekansı ($\\omega_n$), doğal frekansı ($f_n$) ve periyodu ($T$) bulunuz.

**(b) Titreşim Denklemi ve Genlik [6 Puan]**
Başlangıç şartlarını kullanarak $x(t)$ yer değiştirme denklemini bulunuz ve titreşimin genliğini ($A$) hesaplayınız.

**(c) Maksimum Hız ve İvme [4 Puan]**
Bloğun maksimum hızını ($v_{{maks}}$) ve maksimum ivmesini ($a_{{maks}}$) bulunuz.

**(d) Sönüm [4 Puan]**
Sisteme sönüm katsayısı $c = {d['c']:g}\\ \\mathrm{{N\\cdot s/m}}$ olan viskoz bir sönümleyici ekleniyor. Kritik sönüm katsayısını ($c_{{cr}}$) ve sönüm oranını ($\\zeta$) bulunuz; sistemin hareketinin türünü (az sönümlü / kritik / aşırı sönümlü) belirtiniz.
"""


def kolay_cozum(p, sekil):
    d = kolay_coz(p)
    tur = "az sönümlü (titreşimli, $\\zeta < 1$)" if d["z"] < 1 else ("kritik sönümlü" if d["z"] == 1 else "aşırı sönümlü (titreşimsiz, $\\zeta > 1$)")
    return f"""**KLASİK SORU (Ünite 8, kolay) — ÇÖZÜM VE PUANLAMA ANAHTARI ({PUAN} PUAN)**

$m = {d['m']:g}$ kg, $k = {d['k']:g}$ N/m, $x_0 = {d['x0']:g}$ m, $v_0 = {d['v0']:g}$ m/s

**(a) [6 puan]** $\\Sigma F_x = m\\ddot x:\\ -kx = m\\ddot x \\Rightarrow m\\ddot x + kx = 0 \\Rightarrow \\ddot x + \\omega_n^2 x = 0$

$\\omega_n = \\sqrt{{k/m}} = \\sqrt{{{d['k']:g}/{d['m']:g}}} = \\mathbf{{{f(d['wn'], 3)}\\ rad/s}}$

$f_n = \\omega_n/2\\pi = \\mathbf{{{f(d['fn'], 3)}\\ Hz}}$, $T = 1/f_n = \\mathbf{{{f(d['T'], 3)}\\ s}}$

**(b) [6 puan]** $x(t) = x_0\\cos\\omega_n t + \\dfrac{{v_0}}{{\\omega_n}}\\sin\\omega_n t = {d['x0']:g}\\cos({f(d['wn'], 3)}t) + {f(d['B'], 4)}\\sin({f(d['wn'], 3)}t)$ m

$A = \\sqrt{{x_0^2 + (v_0/\\omega_n)^2}} = \\sqrt{{{d['x0']:g}^2 + {f(d['B'], 4)}^2}} = \\mathbf{{{f(d['A'], 4)}\\ m}}$ ($x = A\\cos(\\omega_n t - \\phi)$, $\\phi = {f(d['phi'], 1)}^\\circ$)

**(c) [4 puan]** $v_{{maks}} = A\\omega_n = {f(d['A'], 4)}\\cdot{f(d['wn'], 3)} = \\mathbf{{{f(d['vmax'], 3)}\\ m/s}}$

$a_{{maks}} = A\\omega_n^2 = {f(d['A'], 4)}\\cdot{f(d['wn'], 3)}^2 = \\mathbf{{{f(d['amax'], 2)}\\ m/s^2}}$

**(d) [4 puan]** $c_{{cr}} = 2\\sqrt{{km}} = 2\\sqrt{{{d['k']:g}\\cdot{d['m']:g}}} = \\mathbf{{{f(d['cc'], 2)}\\ N\\cdot s/m}}$

$\\zeta = c/c_{{cr}} = {d['c']:g}/{f(d['cc'], 2)} = \\mathbf{{{f(d['z'], 3)}}}$ ⇒ {tur}

**Puanlama**

| Bölüm | Adım | Puan |
| :-- | :-- | :-: |
| (a) 6 | SCD ve hareket denklemi $m\\ddot x + kx = 0$ | 3 |
| | $\\omega_n = {f(d['wn'], 2)}\\ \\mathrm{{rad/s}}$ | 1 |
| | $f_n = {f(d['fn'], 2)}\\ \\mathrm{{Hz}}$, $T = {f(d['T'], 3)}\\ \\mathrm{{s}}$ | 2 |
| (b) 6 | $x(t)$ genel çözümü ve başlangıç şartlarının uygulanması | 3 |
| | $A = {f(d['A'], 4)}\\ \\mathrm{{m}}$ | 3 |
| (c) 4 | $v_{{maks}} = {f(d['vmax'], 2)}\\ \\mathrm{{m/s}}$ | 2 |
| | $a_{{maks}} = {f(d['amax'], 1)}\\ \\mathrm{{m/s^2}}$ | 2 |
| (d) 4 | $c_{{cr}} = {f(d['cc'], 1)}\\ \\mathrm{{N\\cdot s/m}}$ | 2 |
| | $\\zeta = {f(d['z'], 3)}$ ve hareket türü | 2 |
| **Toplam** | | **{PUAN}** |
"""


MODUL = {"zor": (ZOR, zor_sekil, zor_soru, zor_cozum), "kolay": (KOLAY, kolay_sekil, kolay_soru, kolay_cozum)}


def uret(tur, grup, cikis, no):
    """(soru md parçası, çözüm md parçası). Şekil dosyaları: klasik_<tur>_<grup>.png"""
    setler, sekil_f, soru_f, cozum_f = MODUL[tur]
    p = setler[grup]
    cikis = Path(cikis)
    dosya = f"klasik_{tur}_{grup}.png"
    sekil_f(p, cikis / dosya)
    soru = f"**{no}. KLASİK SORU ({PUAN} puan).** " + soru_f(p, dosya)
    cozum = cozum_f(p, dosya)
    return soru, cozum


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for g in "ABCD":
        z, k = zor_coz(ZOR[g]), kolay_coz(KOLAY[g])
        print(g, "zor:", {x: round(z[x], 3) for x in ("IA", "d", "al", "Ay0", "w", "Ay1")}, "| kolay:", {x: round(k[x], 3) for x in ("wn", "A", "vmax", "cc", "z")})
