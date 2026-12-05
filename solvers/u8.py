"""Ünite 8 (Mekanik titreşimler) parametrik sayısal sorular - final sınavı havuzu.
Çalıştır: python u8.py (varsayılan değerlerle beklenen sonuçları doğrular)."""
import math

from core import P, Soru, render, varsayilan
import cizimler_f as cf

U = 8
g = 9.81
S = []


def ekle(**kw):
    kw.setdefault("md_kontrol", False)
    S.append(Soru(unite=U, **kw))


pi = math.pi

# ---------------------------------------------------------------- KOLAY
ekle(no=1, zorluk="kolay",
     sekil={"cizim": cf.cizim_ym1},
     params={"m": P(10, "kg", 5, 40, 5), "k": P(10, "N/m", 10, 160, 10)},
     metin="Kütlesi $m = {m}$ kg olan bir blok, yay sabiti $k = {k}$ N/m olan bir yaya bağlanmış ve sürtünmesiz yatay düzlemde sönümsüz serbest titreşim yapmaktadır. Sistemin doğal periyodu kaç saniyedir?",
     hesap=lambda m, k: dict(wn=math.sqrt(k / m), T=2 * pi * math.sqrt(m / k)),
     cevap=("T", "s", 3),
     celdirici=lambda v: [2 * pi * math.sqrt(v["k"] / v["m"]), math.sqrt(v["m"] / v["k"]), 2 * pi * v["m"] / v["k"], v["wn"], 1 / v["wn"]],
     beklenen={"T": 6.283},
     cozum="""$\\omega_n = \\sqrt{{k/m}} = \\sqrt{{{k}/{m}}} = {wn:.3f}$ rad/s\\
$T = 2\\pi/\\omega_n = {T:.3f}$ s""")

ekle(no=2, zorluk="kolay",
     sekil={"cizim": cf.cizim_ym2},
     params={"m": P(100, "kg", 50, 200, 50), "k1": P(100, "N/m", 100, 400, 100), "k2": P(200, "N/m", 100, 400, 100)},
     metin="Kütlesi $m = {m}$ kg olan bir araba, yatay düzlemde iki yay arasına şekildeki gibi bağlıdır (yaylar arabanın iki yanında, paralel çalışmaktadır). Yay sabitleri $k_1 = {k1}$ N/m ve $k_2 = {k2}$ N/m'dir. Sürtünme yoktur. Sistemin doğal açısal frekansı $\\omega_n$ kaç rad/s'dir?",
     hesap=lambda m, k1, k2: dict(ke=k1 + k2, wn=math.sqrt((k1 + k2) / m)),
     cevap=("wn", "rad/s", 3),
     celdirici=lambda v: [math.sqrt(v["k1"] * v["k2"] / (v["k1"] + v["k2"]) / v["m"]), math.sqrt(v["k1"] / v["m"]), (v["k1"] + v["k2"]) / v["m"],
                          math.sqrt(abs(v["k2"] - v["k1"]) / v["m"] + 1), 2 * pi * v["wn"]],
     beklenen={"wn": 1.732},
     cozum="""Yaylar paralel: $k_e = k_1 + k_2 = {k1} + {k2} = {ke}$ N/m\\
$\\omega_n = \\sqrt{{k_e/m}} = \\sqrt{{{ke}/{m}}} = {wn:.3f}$ rad/s""")

ekle(no=3, zorluk="kolay",
     sekil={"cizim": cf.cizim_dusey_yay},
     params={"d": P(0.1, "m", 0.04, 0.25, 0.01, liste=(0.04, 0.09, 0.1, 0.16, 0.25))},
     metin="Bir yaya asılan blok denge konumunda yayı $\\delta_{{st}} = {d}$ m uzatmaktadır ($g = 9.81$ m/s²). Bloğun dikey serbest titreşiminin doğal frekansı $f_n$ kaç Hz'dir?",
     hesap=lambda d: dict(wn=math.sqrt(g / d), fn=math.sqrt(g / d) / (2 * pi)),
     cevap=("fn", "Hz", 3),
     celdirici=lambda v: [v["wn"], 1 / v["fn"], math.sqrt(g * v["d"]) / (2 * pi), v["fn"] ** 2, v["wn"] / pi],
     beklenen={"fn": 1.576},
     cozum="""$\\delta_{{st}} = mg/k \\Rightarrow k/m = g/\\delta_{{st}}$\\
$\\omega_n = \\sqrt{{g/\\delta_{{st}}}} = \\sqrt{{9.81/{d}}} = {wn:.3f}$ rad/s\\
$f_n = \\omega_n/2\\pi = {fn:.3f}$ Hz""")

# ---------------------------------------------------------------- ORTA
ekle(no=4, zorluk="orta",
     sekil={"cizim": cf.cizim_ym4},
     params={"k": P(10, "N/m", 10, 40, 10), "w": P(3, "rad/s", 2, 4, 1)},
     metin="Her birinin yay sabiti $k = {k}$ N/m olan iki yay paralel bağlanmış ve bir m kütlesini taşımaktadır. Kütleye $F(t) = 8\\cos({w}t)$ N'luk dış kuvvet etki etmektedir. Sistemde rezonans (göçme) olabilmesi için m kaç kg olmalıdır?",
     hesap=lambda k, w: dict(ke=2 * k, m=2 * k / w ** 2),
     cevap=("m", "kg", 3),
     celdirici=lambda v: [v["k"] / v["w"] ** 2, v["ke"] / v["w"], math.sqrt(v["ke"]) / v["w"], v["ke"] * v["w"] ** 2, 4 * v["k"] / v["w"] ** 2],
     beklenen={"m": 2.222},
     cozum="""Paralel yaylar: $k_e = 2k = {ke}$ N/m\\
Rezonans: $\\omega = \\omega_n = \\sqrt{{k_e/m}} \\Rightarrow m = k_e/\\omega^2 = {ke}/{w}^2 = {m:.3f}$ kg""")

ekle(no=5, zorluk="orta",
     sekil={"cizim": cf.cizim_ym5},
     params={"m": P(35, "kg", 20, 60, 5), "k": P(30, "kN/m", 20, 50, 10)},
     metin="Kütlesi $m = {m}$ kg olan bir cisim $k = {k}$ kN/m yay sabitli bir yaya bağlıdır ve sistemde viskoz sönümleyici ($c$) bulunmaktadır. Sistemin sönümlü serbest titreşim (salınım) yapabilmesi için sönüm katsayısı $c$ en çok kaç N·s/m olabilir (kritik sönüm katsayısı)?",
     hesap=lambda m, k: dict(wn=math.sqrt(k * 1000 / m), cc=2 * math.sqrt(k * 1000 * m)),
     cevap=("cc", "N·s/m", 1),
     celdirici=lambda v: [math.sqrt(v["k"] * 1000 * v["m"]), 2 * math.sqrt(v["k"] * v["m"]), 2 * v["k"] * 1000 / v["m"], 2 * v["m"] * v["wn"] ** 2,
                          v["m"] * v["wn"]],
     beklenen={"cc": 2049.39},
     cozum="""Salınım için sönüm oranı $\\zeta < 1$, yani $c < c_{{cr}} = 2\\sqrt{{km}}$\\
$c_{{cr}} = 2\\sqrt{{{k}\\cdot 10^3\\cdot{m}}} = {cc:.1f}$ N·s/m""")

ekle(no=6, zorluk="orta",
     sekil={"cizim": cf.cizim_plaka},
     params={"m": P(10, "kg", 5, 20, 5), "a": P(0.2, "m", 0.2, 0.4, 0.1), "b": P(0.3, "m", 0.3, 0.6, 0.1), "kt": P(1.5, "N·m/rad", 1, 6, 0.5)},
     metin="Kütlesi $m = {m}$ kg olan, $a = {a}$ m $\\times$ $b = {b}$ m boyutlarındaki ince dikdörtgen plaka, ağırlık merkezinden geçen düşey ve kütlesiz bir çubuğa saplanmıştır (plaka yatay düzlemde, çubuk ekseni etrafında dönebilir). Çubuğun burulma (dönme) rijitliği $k_t = {kt}$ N·m/rad'dır. Sistemin doğal periyodu kaç saniyedir? ($I_G = \\frac{{1}}{{12}}m(a^2+b^2)$)",
     hesap=lambda m, a, b, kt: dict(I=m * (a * a + b * b) / 12, wn=math.sqrt(kt / (m * (a * a + b * b) / 12)),
                                    T=2 * pi * math.sqrt((m * (a * a + b * b) / 12) / kt)),
     cevap=("T", "s", 3),
     celdirici=lambda v: [2 * pi * math.sqrt(v["kt"] / v["I"]), v["wn"], 2 * pi * math.sqrt(v["m"] * (v["a"] + v["b"]) ** 2 / 12 / v["kt"]),
                          2 * pi * math.sqrt(v["m"] * v["a"] ** 2 / 12 / v["kt"]), 2 * pi * math.sqrt(v["m"] * (v["a"] ** 2 + v["b"] ** 2) / v["kt"])],
     beklenen={"T": 1.6886},
     cozum="""$I_G = \\frac{{1}}{{12}}m(a^2+b^2) = \\frac{{1}}{{12}}\\cdot{m}\\cdot({a}^2+{b}^2) = {I:.4f}$ kg·m²\\
Hareket denklemi: $I_G\\ddot\\theta + k_t\\theta = 0 \\Rightarrow \\omega_n = \\sqrt{{k_t/I_G}} = {wn:.3f}$ rad/s\\
$T = 2\\pi/\\omega_n = {T:.3f}$ s""")

ekle(no=7, zorluk="orta",
     sekil={"cizim": cf.cizim_ym7},
     params={"m": P(4, "kg", 1, 9, 1, liste=(1, 4, 9)), "k": P(100, "N/m", 100, 400, 100), "x0": P(0.1, "m", 0.05, 0.2, 0.05), "v0": P(1.0, "m/s", 0.5, 2.0, 0.5)},
     metin="Kütlesi $m = {m}$ kg olan blok $k = {k}$ N/m'lik yaya bağlıdır (sürtünmesiz yatay düzlem). Blok denge konumundan $x_0 = {x0}$ m uzakta iken $v_0 = {v0}$ m/s hızla fırlatılıyor. Titreşimin genliği kaç metredir?",
     hesap=lambda m, k, x0, v0: dict(wn=math.sqrt(k / m), A=math.sqrt(x0 ** 2 + (v0 / math.sqrt(k / m)) ** 2)),
     cevap=("A", "m", 4),
     celdirici=lambda v: [v["x0"] + v["v0"] / v["wn"], v["x0"], v["v0"] / v["wn"], math.sqrt(v["x0"] ** 2 + v["v0"] ** 2), v["x0"] + v["v0"]],
     beklenen={"A": 0.2236},
     cozum="""$\\omega_n = \\sqrt{{k/m}} = {wn:.3f}$ rad/s\\
$x(t) = x_0\\cos\\omega_n t + (v_0/\\omega_n)\\sin\\omega_n t$ ⇒ genlik $A = \\sqrt{{x_0^2 + (v_0/\\omega_n)^2}}$\\
$A = \\sqrt{{{x0}^2 + ({v0}/{wn:.3f})^2}} = {A:.4f}$ m""")

ekle(no=8, zorluk="orta",
     sekil={"cizim": cf.cizim_sarkac},
     params={"L": P(1.0, "m", 0.6, 2.0, 0.2), "m": P(3, "kg", 2, 6, 1)},
     metin="Kütlesi $m = {m}$ kg ve uzunluğu $L = {L}$ m olan homojen ince bir çubuk, bir ucundan sürtünmesiz bir menteşeye asılmış olup düşey düzlemde küçük genlikli salınım yapmaktadır ($g = 9.81$ m/s², $I_O = \\frac{{1}}{{3}}mL^2$). Salınımın periyodu kaç saniyedir?",
     hesap=lambda L, m: dict(wn=math.sqrt(1.5 * g / L), T=2 * pi * math.sqrt(2 * L / (3 * g))),
     cevap=("T", "s", 3),
     celdirici=lambda v: [2 * pi * math.sqrt(v["L"] / g), 2 * pi * math.sqrt(3 * v["L"] / (2 * g)), 2 * pi * math.sqrt(v["L"] / (3 * g)),
                          2 * pi * math.sqrt(2 * v["L"] / g), v["wn"]],
     beklenen={"T": 1.638},
     cozum="""Hareket denklemi (küçük $\\theta$): $I_O\\ddot\\theta + mg\\frac{{L}}{{2}}\\theta = 0$, $I_O = \\frac{{1}}{{3}}mL^2$\\
$\\omega_n = \\sqrt{{\\frac{{3g}}{{2L}}}} = {wn:.3f}$ rad/s, $T = 2\\pi/\\omega_n = {T:.3f}$ s""")

# ---------------------------------------------------------------- ZOR
ekle(no=9, zorluk="zor",
     sekil={"cizim": cf.cizim_ym9},
     params={"m": P(35, "kg", 20, 50, 5), "k": P(30, "kN/m", 20, 40, 10), "c": P(600, "N·s/m", 300, 900, 300)},
     metin="Kütlesi $m = {m}$ kg olan bir cisim $k = {k}$ kN/m yay sabitli bir yaya ve $c = {c}$ N·s/m sönüm katsayılı bir sönümleyiciye bağlıdır. Sistemin sönümlü doğal açısal frekansı $\\omega_d$ kaç rad/s'dir?",
     kisit=lambda m, k, c: c < 2 * math.sqrt(k * 1000 * m),
     hesap=lambda m, k, c: dict(wn=math.sqrt(k * 1000 / m), cc=2 * math.sqrt(k * 1000 * m), z=c / (2 * math.sqrt(k * 1000 * m)),
                                wd=math.sqrt(k * 1000 / m) * math.sqrt(1 - (c / (2 * math.sqrt(k * 1000 * m))) ** 2)),
     cevap=("wd", "rad/s", 2),
     celdirici=lambda v: [v["wn"], v["wn"] * math.sqrt(1 + v["z"] ** 2), v["wn"] * (1 - v["z"]), v["wn"] * (1 - v["z"] ** 2), v["wn"] * math.sqrt(1 - v["z"])],
     beklenen={"wd": 27.994},
     cozum="""$\\omega_n = \\sqrt{{k/m}} = {wn:.3f}$ rad/s, $c_{{cr}} = 2\\sqrt{{km}} = {cc:.1f}$ N·s/m\\
$\\zeta = c/c_{{cr}} = {z:.4f}$\\
$\\omega_d = \\omega_n\\sqrt{{1-\\zeta^2}} = {wd:.2f}$ rad/s""")

ekle(no=10, zorluk="zor",
     sekil={"cizim": cf.cizim_ym10},
     params={"m": P(100, "kg", 50, 200, 50), "k": P(40, "kN/m", 20, 80, 20), "F0": P(500, "N", 250, 1000, 250), "w": P(10, "rad/s", 10, 30, 10)},
     kisit=lambda m, k, F0, w: abs(1 - w ** 2 * m / (k * 1000)) > 0.1,
     metin="Kütlesi $m = {m}$ kg olan bir cisim $k = {k}$ kN/m yay sabitli bir yaya bağlıdır (sönüm ihmal edilecek). Cisme $F(t) = {F0}\\sin({w}t)$ N'luk dış kuvvet uygulanıyor. Kararlı hal titreşiminin genliği kaç milimetredir?",
     hesap=lambda m, k, F0, w: dict(wn=math.sqrt(k * 1000 / m), st=F0 / (k * 1000), r=w / math.sqrt(k * 1000 / m),
                                    X=1000 * F0 / (k * 1000) / abs(1 - (w / math.sqrt(k * 1000 / m)) ** 2)),
     cevap=("X", "mm", 2),
     celdirici=lambda v: [1000 * v["st"], 1000 * v["st"] / (1 + v["r"] ** 2), 1000 * v["st"] * abs(1 - v["r"] ** 2),
                          1000 * v["st"] / abs(1 - v["r"]), 1000 * v["F0"] / (v["m"] * v["w"] ** 2)],
     beklenen={"X": 16.667},
     cozum="""$\\omega_n = \\sqrt{{k/m}} = {wn:.3f}$ rad/s, $\\delta_{{st}} = F_0/k = {st:.5f}$ m\\
Frekans oranı $r = \\omega/\\omega_n = {r:.4f}$\\
$X = \\dfrac{{\\delta_{{st}}}}{{|1-r^2|}} = {X:.2f}$ mm""")

ekle(no=11, zorluk="zor",
     sekil={"cizim": cf.cizim_disk_yay},
     params={"m": P(12, "kg", 6, 24, 6), "k": P(300, "N/m", 150, 600, 150)},
     metin="Kütlesi $m = {m}$ kg ve yarıçapı $r$ olan homojen bir disk, yatay zeminde kaymadan yuvarlanabilmektedir. Disk merkezine yatay bir yay ($k = {k}$ N/m) bağlanmıştır (diğer ucu sabit duvardadır). Disk denge konumundan bırakılırsa oluşan titreşimin doğal periyodu kaç saniyedir? ($I_G = \\frac{{1}}{{2}}mr^2$)",
     hesap=lambda m, k: dict(me=1.5 * m, wn=math.sqrt(2 * k / (3 * m)), T=2 * pi * math.sqrt(3 * m / (2 * k))),
     cevap=("T", "s", 3),
     celdirici=lambda v: [2 * pi * math.sqrt(v["m"] / v["k"]), 2 * pi * math.sqrt(2 * v["m"] / (3 * v["k"])), 2 * pi * math.sqrt(v["m"] / (2 * v["k"])),
                          2 * pi * math.sqrt(3 * v["m"] / v["k"]), v["wn"]],
     beklenen={"T": 1.5391},
     cozum="""Kaymadan yuvarlanma: $v_G = r\\omega$, $x = r\\theta$. Enerji: $T = \\frac{{1}}{{2}}mv^2 + \\frac{{1}}{{2}}I_G\\omega^2 = \\frac{{3}}{{4}}m\\dot x^2$, $V = \\frac{{1}}{{2}}kx^2$\\
Eşdeğer kütle $m_e = \\frac{{3}}{{2}}m = {me:.1f}$ kg ⇒ $\\omega_n = \\sqrt{{k/m_e}} = \\sqrt{{2k/3m}} = {wn:.3f}$ rad/s\\
$T = 2\\pi/\\omega_n = {T:.3f}$ s""")


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    kotu = 0
    for s in S:
        p = varsayilan(s)
        try:
            metin, cozum, vals = render(s, p)
        except Exception as e:
            print("HATA", s.id, repr(e)); kotu += 1; continue
        h = [f"{k}: {vals[k]} != {b}" for k, b in s.beklenen.items() if abs(vals[k] - b) > 2e-3 * max(1, abs(b))]
        print(("OK   " if not h else "HATA ") + s.id, *h, f"| cevap={vals[s.cevap[0]]:.4f}")
        kotu += bool(h)
    print("hatalı:", kotu)
