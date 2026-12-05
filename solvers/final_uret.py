"""Final sınavı üretici.

Yapı (14 soru, 100 puan):
  1-4   sözel çoktan seçmeli (tüm dönem, Ü1-8)            4 x 5 p
  5-8   sayısal çoktan seçmeli (Ü6, Ü6, Ü8, Ü8)            4 x 5 p
  9-12  sayısal boşluk doldurma (Ü6, Ü6, Ü8, Ü8)           4 x 5 p
  13    klasik (kolay, Ünite 8 titreşim)                  20 p
  14    klasik (zor, Ünite 7 düzlemsel kinetik)           20 p
Zorluk (test+boşluk, 12 soru): 6 kolay, 6 orta, 0 zor (60 dk için hafifletildi); klasik: 1 kolay (15 dk) + 1 zor (3 şıklı, 20 dk). Konu dağılımı: Ü6 20 p, Ü7 20 p, Ü8 40 p.
Çıktı: ../sinavlar/<ad>/ ; her grup aynı soruları farklı sayılarla ve farklı şık sırasıyla alır.

Kullanım (solvers/ içinden):
    python final_uret.py --grup A,B,C,D --seed 3 --ad final --tarih 12.01.2027
"""
import argparse
import math
import random
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

import klasik_final
import sinav_uret as su
import sozel
import u6
import u8
from core import MD, render, uret

ROOT = su.ROOT
HAVUZ = {6: u6, 8: u8}
AILE = [{(6, 6), (6, 9)}]                       # aynı şekli paylaşan sorulardan biri seçilir
YER_MC = [(6, "kolay"), (6, "orta"), (8, "kolay"), (8, "orta")]
YER_BOS = [(6, "kolay"), (6, "orta"), (8, "kolay"), (8, "orta")]
SOZEL_SAYI = {"kolay": 2, "orta": 2, "zor": 0}
SURE = {"sozel": {"kolay": 0.75, "orta": 1, "zor": 1.5}, "secmeli": {"kolay": 1.5, "orta": 2.5, "zor": 4},
        "bosluk": {"kolay": 2.5, "orta": 3.5, "zor": 5}, "klasik": {"kolay": 15, "zor": 20}}
SURE_PLAN = 60

FORMUL = r"""### Formüller

| | |
| :--- | :--- |
| $\omega = \dot{\theta}, \quad \alpha = \dot{\omega} = \omega\frac{d\omega}{d\theta}$ | $\omega = \omega_0 + \alpha t, \quad \omega^2 = \omega_0^2 + 2\alpha(\theta-\theta_0)$ |
| $v = \omega r, \quad a_t = \alpha r, \quad a_n = \omega^2 r$ | $v_B = v_A + \omega \times r_{B/A}$ |
| $a_B = a_A + \alpha \times r_{B/A} - \omega^2 r_{B/A}$ | $\omega = \frac{v_A}{r_{A/IC}}, \quad v_B = \omega\, r_{B/IC}$ |
| $a_r = \ddot{r} - r\dot{\theta}^2$ | $a_\theta = r\ddot{\theta} + 2\dot{r}\dot{\theta}$ |
| $I = I_G + m d^2, \quad I = m k^2$ | $I_{çubuk,G} = \frac{1}{12}mL^2, \quad I_{disk,G} = \frac{1}{2}mr^2$ |
| $\Sigma F = m a_G$ | $\Sigma M_G = I_G \alpha, \quad \Sigma M_O = I_O \alpha$ |
| $T = \frac{1}{2}m v_G^2 + \frac{1}{2}I_G\omega^2$ | $T_1 + \Sigma U_{1-2} = T_2, \quad V_g = mgh, \quad V_e = \frac{1}{2}ks^2$ |
| $a_G = \alpha r \;\; (\text{kaymadan yuvarlanma})$ | $F_s = \mu N, \quad v = \omega r$ |
| $m\ddot{x} + c\dot{x} + kx = 0$ | $\omega_n = \sqrt{k/m}, \quad f_n = \frac{\omega_n}{2\pi}, \quad T = \frac{2\pi}{\omega_n}$ |
| $x = x_0\cos\omega_n t + \frac{v_0}{\omega_n}\sin\omega_n t$ | $A = \sqrt{x_0^2 + (v_0/\omega_n)^2}$ |
| $c_{cr} = 2\sqrt{km} = 2m\omega_n, \quad \zeta = \frac{c}{c_{cr}}$ | $\omega_d = \omega_n\sqrt{1-\zeta^2}$ |
| $k_{paralel} = k_1 + k_2, \quad \frac{1}{k_{seri}} = \frac{1}{k_1}+\frac{1}{k_2}$ | $X = \frac{F_0/k}{\left|1 - (\omega/\omega_n)^2\right|}$ |
| $\Sigma F = m\ddot{x}, \quad P = F v$ | $\Sigma F_n = m\frac{v^2}{\rho}, \quad I = \int F\,dt = m\Delta v$ |
"""


def varyant_f(s, seed, sekil_dir, etiket, onceki):
    """Çözücüden varyant üretir (md'deki şekle düşmez: sayıları değişen şekil ancak çözücünün kendi çizimidir)."""
    for ek in range(80):
        sonuc = uret(s, seed + 100003 * ek, sekil_dir)
        _, _, vals = render(s, sonuc["params"])
        d = round(vals[s.cevap[0]], 6)
        if (sonuc["params"], d) not in onceki and all(d != k for _, k in onceki):
            break
    onceki.append((sonuc["params"], d))
    img = Path(sonuc["sekil"]) if sonuc.get("sekil") else None
    hedef = None
    if img and img.exists():
        hedef = sekil_dir / f"q{etiket:02d}.png"
        shutil.copy(img, hedef)
        with Image.open(hedef) as im:
            im.convert("RGB").resize((im.width * 2, im.height * 2), Image.LANCZOS).save(hedef, dpi=(300, 300))
        if img.parent == sekil_dir and img != hedef:
            img.unlink()
    return sonuc, vals, hedef


def sec_sayisal(rnd, haric=()):
    kullanilan, aileler, haric = set(), set(), set(haric)

    def al(yer, mc):
        u, z = yer
        # önce hariç tutulanlar dışından; havuz yetmezse (ör. Ü6 kolay yalnız 3 soru) hariç tutulanlardan da seçilir
        for yasak in (kullanilan | haric, kullanilan):
            aday = [s for s in HAVUZ[u].S if s.zorluk == z and s.id not in yasak and (s.celdirici is not None or not mc)
                    and not any((s.unite, s.no) in a and (a & aileler) for a in AILE)]
            if aday:
                break
        s = rnd.choice(aday)
        kullanilan.add(s.id)
        for a in AILE:
            if (s.unite, s.no) in a:
                aileler.add((s.unite, s.no))
        return s
    return [al(y, True) for y in YER_MC], [al(y, False) for y in YER_BOS]


def mc_uret(s, seed, sd, n, onceki, grnd, hedef):
    for deneme in range(25):
        sonuc, vals, img = varyant_f(s, seed + 31 * deneme, sd, n, onceki)
        ak, birim, ond = s.cevap
        ozel = [float(x) for x in s.celdirici(vals)]
        try:
            metinler, dogru = su.siklar(vals[ak], birim, ond, grnd, ozel, hedef)
            return sonuc, vals, img, metinler, dogru
        except RuntimeError:
            onceki.pop()
    raise RuntimeError(f"{s.id}: şık üretilemedi")


def uret_final(args):
    gruplar = [g.strip() for g in args.grup.split(",")]
    rnd = random.Random(args.seed)
    haric = su.haric_idler(args.haric) if args.haric else set()

    sozel_havuz = [q for u in range(1, 9) for q in sozel.parse(u) if len(q["siklar"]) == 5 and f"sözel Ü{q['unite']}-S{q['no']}" not in haric]
    soz, _ = su.sec(sozel_havuz, SOZEL_SAYI, rnd, lambda q: q["unite"])
    soz.sort(key=lambda q: (su.ZORLUK[q["zorluk"]], q["unite"], q["no"]))
    mc, bos = sec_sayisal(rnd)

    cikis = ROOT / "sinavlar" / args.ad
    cikis.mkdir(parents=True, exist_ok=True)
    onceki = {s.id: [] for s in mc + bos}

    def plan(anahtar, ilk=None):
        r = random.Random(f"{args.seed}-plan-{anahtar}")
        sira = [x for x in range(5) if x != ilk]
        r.shuffle(sira)
        sira = ([ilk] if ilk is not None else []) + sira
        return [sira[g % 5] for g in range(len(gruplar))]
    plan_soz = {(q["unite"], q["no"]): plan(f"s{q['unite']}-{q['no']}", q["dogru"]) for q in soz}
    plan_mc = {s.id: plan(s.id) for s in mc}

    ozet = []
    for gi, grup in enumerate(gruplar):
        sd = cikis / f"sekil_{grup}"
        sd.mkdir(parents=True, exist_ok=True)
        grnd = random.Random(f"{args.seed}-{grup}")
        n_test = len(soz) + len(mc)
        sorular = [su.div("Isaret", f"BASLIK|{grup}|{n_test}|" + "|".join(s.cevap[1] for s in bos))]
        anahtar, cozumler = [], []
        n = 0
        for q in soz:
            n += 1
            metinler, dogru = su.sozel_siklar(q, gi > 0, grnd, plan_soz[(q["unite"], q["no"])][gi])
            sorular.append(su.div("SoruMetni", f"**{n}.** {q['metin']}  \n" + "".join(f"{su.HARF[i]}) {m}  \n" for i, m in enumerate(metinler))))
            anahtar.append((n, f"sözel Ü{q['unite']}-S{q['no']}", q["zorluk"], f"{su.HARF[dogru]}) {metinler[dogru]}"))
        for s in mc:
            n += 1
            sonuc, vals, img, metinler, dogru = mc_uret(s, args.seed * 1000 + n + 17 * gi, sd, n, onceki[s.id], grnd, plan_mc[s.id][gi])
            sorular.append(su.div("SoruMetni", f"**{n}.** {sonuc['metin'].strip()}"))
            if img:
                sorular.append(su.sekil_md(grup, img, en=2.5, boy=1.05))
            sorular.extend(su.div("Secenek", f"{su.HARF[i]}\\) {m}") for i, m in enumerate(metinler))
            anahtar.append((n, s.id, s.zorluk, f"{su.HARF[dogru]}) {metinler[dogru]}"))
            cozumler.append(f"**{n}. ({s.id}, {s.zorluk}) — Doğru şık: {su.HARF[dogru]}) {metinler[dogru]}**\n\n{sonuc['cozum'].strip()}\n")
        for s in bos:
            n += 1
            sonuc, vals, img = varyant_f(s, args.seed * 1000 + n + 17 * gi, sd, n, onceki[s.id])
            ak, birim, ond = s.cevap
            d = vals[ak]
            sorular.append(su.div("SoruMetni", f"**{n}.** {sonuc['metin'].strip()}"))
            if img:
                sorular.append(su.sekil_md(grup, img, en=2.5, boy=1.05))
            aralik = su.aralik_metni(d, args.tam, args.yarim, ond, args.mutlak)
            anahtar.append((n, s.id, s.zorluk, f"{su.fmt(d, ond)} {birim}".strip() + f" ({aralik})"))
            cozumler.append(f"**{n}. ({s.id}, {s.zorluk}) — Cevap: {su.fmt(d, ond)} {birim}**  \n({aralik})\n\n{sonuc['cozum'].strip()}\n")

        sorular.append(FORMUL)
        k13, c13 = klasik_final.uret("kolay", grup, cikis, n + 1)
        k14, c14 = klasik_final.uret("zor", grup, cikis, n + 2)
        sayfa = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'
        alt = "\n\n*Çözümünüzü bu sayfaya ve arka yüzüne yazınız; SCD ve kinetik diyagramı çiziniz.*\n"
        sorular.append(su.div("Isaret", "KLASIK") + "\n" + k13 + alt + "\n" + sayfa + "\n" + k14 + alt)
        anahtar.append((n + 1, "klasik Ü8", "kolay", f"{klasik_final.PUAN} puan (çözüm anahtarına bakınız)"))
        anahtar.append((n + 2, "klasik Ü7", "zor", f"{klasik_final.PUAN} puan (çözüm anahtarına bakınız)"))

        md = cikis / f"sinav_{grup}.md"
        md.write_text("\n".join(sorular), encoding="utf-8")
        satirlar = ["| No | Soru | Zorluk | Cevap |", "| :-: | :-- | :-- | :-- |"]
        satirlar += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in anahtar]
        ca = cikis / f"cevap_anahtari_{grup}.md"
        ca.write_text(f"**GRUP {grup} — CEVAP ANAHTARI (FİNAL)**\n\n"
                      f"Puanlar: test ve boşluk doldurma sorularının her biri 5 puan (12 x 5 = 60); klasik sorular 20'şer puan (40). Toplam 100.\n\n"
                      f"Boşluk doldurmalı sorular: ±%{args.tam:g} içinde tam puan, %{args.tam:g}–%{args.yarim:g} arasında yarım puan. "
                      f"|Cevap| < 0.01 ise mutlak hata: ±{args.mutlak:g} tam puan, ±{2 * args.mutlak:g} yarım puan.\n\n"
                      + "\n".join(satirlar) + "\n\n---\n\n" + "\n\n".join(cozumler) + "\n\n---\n\n" + c13 + "\n\n---\n\n" + c14, encoding="utf-8")
        for dosya in (md, ca):
            docx = dosya.with_suffix(".docx")
            r = subprocess.run(["pandoc", str(dosya), "-o", str(docx), f"--reference-doc={su.STIL / 'sinav_stili_referans.docx'}",
                                "--wrap=none", f"--resource-path={cikis}"], capture_output=True)
            if r.returncode == 0 and dosya == md:
                from docx_duzen import duzenle
                duzenle(docx, args.tarih, args.sinav_turu or None)
            elif r.returncode == 0 and args.sinav_turu:      # cevap anahtarı: yalnızca üstbilgideki sınav adı
                from docx import Document
                dk = Document(str(docx))
                for p in dk.sections[0].header.paragraphs:
                    for run in p.runs:
                        run.text = run.text.replace("Vize", args.sinav_turu)
                dk.save(str(docx))
            print(("OK  " if r.returncode == 0 else "HATA"), docx.name, r.stderr.decode("utf-8", "ignore")[:300])
        ozet.append((grup, anahtar))

    # süre tahmini
    satir, toplam = [], 0.0
    for q in soz:
        satir.append(("sözel çoktan seçmeli", f"Ü{q['unite']}-S{q['no']}", q["zorluk"], SURE["sozel"][q["zorluk"]]))
    for s in mc:
        satir.append(("sayısal çoktan seçmeli", s.id, s.zorluk, SURE["secmeli"][s.zorluk]))
    for s in bos:
        satir.append(("sayısal boşluk doldurma", s.id, s.zorluk, SURE["bosluk"][s.zorluk]))
    satir.append(("klasik (Ü8 titreşim)", "klasik", "kolay", SURE["klasik"]["kolay"]))
    satir.append(("klasik (Ü7 kinetik)", "klasik", "zor", SURE["klasik"]["zor"]))
    toplam = sum(x[3] for x in satir)
    hazirlik = 3
    onerilen = math.ceil((toplam + hazirlik) / 5) * 5
    yaz = ["# Final Sınavı — Süre Tahmini", "",
           "Hazırlıklı ve ortalama hızda çalışan bir öğrenci için soru başına tahmini süre (dakika):", "",
           "| Tür | Soru | Zorluk | Süre (dk) |", "| :-- | :-- | :-: | :-: |"]
    yaz += [f"| {a} | {b} | {c} | {d:g} |" for a, b, c, d in satir]
    yaz += ["", f"- Soruların toplamı: **{toplam:g} dk**",
            f"- Optik form doldurma, formül tablosuna bakma, kontrol: **{hazirlik} dk**",
            f"- Toplam (hızlı/hazırlıklı öğrenci): **{toplam + hazirlik:g} dk**",
            f"- Planlanan süre: **{SURE_PLAN} dk** (test+boşluk doldurma 20–25 dk, klasik 35–40 dk); hesaplanan alt sınır yuvarlanarak **{onerilen} dk**", "",
            "Tahmin varsayımları: sözel soru ≈ 1 dk; sayısal çoktan seçmeli kolay 1.5 / orta 2.5 dk; boşluk doldurma kolay 2.5 / orta 3.5 dk "
            "(şık olmadığı için biraz daha uzun); klasik soru kolay ≈ 15 dk, zor (3 şıklı) ≈ 20 dk (SCD/kinetik diyagram çizimi dahil)."]
    (cikis / "sure_tahmini.md").write_text("\n".join(yaz) + "\n", encoding="utf-8")

    ns = len(soz) + len(mc)
    for g, a in ozet:
        print(f"GRUP {g}: " + " ".join(f"{no}{c[0]}" for no, _, _, c in a[:ns]) + "  | boşluk: " +
              ", ".join(c.split(' (')[0] for _, _, _, c in a[ns:ns + len(bos)]))
    print("Sözel:", ", ".join(f"Ü{q['unite']}S{q['no']}({q['zorluk']})" for q in soz))
    print("Sayısal test:", ", ".join(f"{s.id}({s.zorluk})" for s in mc))
    print("Boşluk doldurma:", ", ".join(f"{s.id}({s.zorluk})" for s in bos))
    print(f"Süre: soru toplamı {toplam:g} dk, önerilen {onerilen} dk")
    print("Çıktı:", cikis)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--grup", default="A,B,C,D")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--ad", default="final")
    ap.add_argument("--tarih", default="__.__.2027")
    ap.add_argument("--sinav-turu", default="Final")
    ap.add_argument("--haric", default="", help="başka bir sınav klasörü: oradaki sözel sorular seçilmez")
    ap.add_argument("--tam", type=float, default=5)
    ap.add_argument("--yarim", type=float, default=10)
    ap.add_argument("--mutlak", type=float, default=0.001)
    uret_final(ap.parse_args())
