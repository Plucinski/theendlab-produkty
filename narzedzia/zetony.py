"""Generator żetonów ø25 mm z napisem (druk 3D, dwa kolory) i pudełka z wsuwaną pokrywą, do 3MF.

Żeton: tarcza (kolor A, domyślnie 2 mm) z wystającymi o 0,5 mm (kolor B): napisem po łuku
u góry i obrzeżem. Na środku opcjonalne godło: mucha albo mucha + robak (własne rysunki, `--godlo`). Napis to zwykły tekst
(DejaVu Sans Bold), bez symboli frakcji. Kolory to identyfikatory z listy konfiguratora sklepu
(pricing.v1.json → filamentColors); inne skrypt odrzuca.

Pudełko: n kolumn okrągłych gniazd po `w-kolumnie` żetonów, wsuwana pokrywa w rowkach.
Luz pasowania NIE ma wartości domyślnej: z kalibracja.json (druk3d.luz_pasowania_mm) albo --luz.
Bez luzu skrypt robi same żetony (one luzu nie potrzebują).

Żetony 1:1 z konfiguratora sklepu (silnik w zeton_konfigurator.py; wzory z motifs.json, czcionki z narzedzia/fonts):
  narzedzia/.venv/Scripts/python narzedzia/zetony.py --z-konfiguratora plik.json -o katalog   (podgląd PNG + 3MF na pozycję)
Poniższe opcje (--zestaw, --godlo, --pudelko) to starszy generator P-001.

Przykłady (z folderu głównego repo):
  narzedzia/.venv/Scripts/python narzedzia/zetony.py --zestaw AFFLICTED:12,ENFEEBLED:4 -o tmp/zetony.3mf
  narzedzia/.venv/Scripts/python narzedzia/zetony.py --pudelko --luz 0.3 --kolumny 4 --w-kolumnie 4 -o tmp/pudelko.3mf
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

from siatka3d import granice, kontrola, wyciagnij, zapisz_3mf

REPO = Path(__file__).resolve().parent.parent
KALIBRACJA = REPO / "kalibracja.json"
CENNIK_SKLEPU = Path(r"C:\Users\wpluc\Documents\projekty\theendlab\store\packages\configurator-core\data\pricing.v1.json")


def kolory_konfiguratora():
    if not CENNIK_SKLEPU.exists():
        return None
    dane = json.loads(CENNIK_SKLEPU.read_text(encoding="utf-8"))
    return {k["id"] for k in dane["filamentColors"] if k.get("enabled")}


def _glif(znak, wys_kapitalik):
    """Kształt jednego znaku, baseline na y=0, wyśrodkowany w x; kapitaliki o zadanej wysokości."""
    prop = FontProperties(family="DejaVu Sans", weight="bold")
    ref = TextPath((0, 0), "H", size=10, prop=prop).get_extents().height
    skala = wys_kapitalik / ref
    tp = TextPath((0, 0), znak, size=10, prop=prop)
    wynik = None
    for pts in sorted(tp.to_polygons(closed_only=True), key=lambda p: -abs(Polygon(p).area)):
        p = Polygon(pts).buffer(0)
        wynik = p if wynik is None else wynik.symmetric_difference(p)
    wynik = affinity.scale(wynik, skala, skala, origin=(0, 0))
    x0, _, x1, _ = wynik.bounds
    return affinity.translate(wynik, -(x0 + x1) / 2, 0), x1 - x0


def napis_po_luku(tekst, r_bazowy, wys, odstep_rel=0.28, srodek_kat=90.0):
    """Napis wzdłuż górnego łuku koła (litery stoją na okręgu r_bazowy, głowami na zewnątrz)."""
    glify = [_glif(c, wys) for c in tekst]
    odstep = odstep_rel * wys
    dlugosc = sum(w for _, w in glify) + odstep * (len(glify) - 1)
    kat_calk = dlugosc / r_bazowy * 180 / math.pi
    s = -dlugosc / 2
    czesci = []
    for g, w in glify:
        s_c = s + w / 2
        theta = srodek_kat - (s_c / r_bazowy) * 180 / math.pi
        g = affinity.rotate(g, theta - 90, origin=(0, 0))
        g = affinity.translate(g, r_bazowy * math.cos(math.radians(theta)), r_bazowy * math.sin(math.radians(theta)))
        czesci.append(g)
        s += w + odstep
    return unary_union(czesci), kat_calk


def _elipsa(cx, cy, rx, ry, kat=0.0):
    e = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=24), rx, ry)
    return affinity.translate(affinity.rotate(e, kat, origin=(0, 0)), cx, cy)


def mucha():
    """Mucha z góry (własny rysunek, mm, środek w (0,0), głowa u góry). Kreski min. ok. 0,5 mm."""
    odwlok = _elipsa(0, -2.6, 1.9, 2.8)
    for y in (-1.8, -3.0, -4.2):                                   # prążki odwłoka
        odwlok = odwlok.difference(box(-2.2, y - 0.2, 2.2, y + 0.2))
    tulow = _elipsa(0, 0.7, 1.7, 1.5)
    glowa = unary_union([Point(0, 2.9).buffer(1.2, quad_segs=16), _elipsa(-1.1, 3.2, 0.95, 1.05), _elipsa(1.1, 3.2, 0.95, 1.05)])
    glowa = glowa.difference(unary_union([Point(-1.1, 3.3).buffer(0.3), Point(1.1, 3.3).buffer(0.3)]))  # „błysk” w oczach
    ciało = unary_union([odwlok, tulow, glowa])
    nogi = []
    for sgn in (-1, 1):
        for p0, p1, p2 in (((1.2, 1.7), (3.0, 3.2), (4.4, 2.6)),
                           ((1.5, 0.7), (3.6, 0.9), (4.9, -0.4)),
                           ((1.3, -0.3), (3.0, -1.8), (4.2, -3.4))):
            nogi.append(LineString([(sgn * p0[0], p0[1]), (sgn * p1[0], p1[1]), (sgn * p2[0], p2[1])]).buffer(0.28, quad_segs=4))
    nogi = unary_union(nogi)
    skrzydla = []
    for sgn in (-1, 1):
        sk = _elipsa(sgn * 2.7, -1.6, 1.15, 3.4, kat=sgn * -18)
        sk = sk.difference(ciało.buffer(0.4)).difference(nogi.buffer(0.35))
        sk = sk.difference(LineString([(sgn * 2.2, 0.8), (sgn * 3.6, -4.2)]).buffer(0.17))  # żyłka
        skrzydla.append(sk)
    return unary_union([ciało, nogi] + skrzydla)


def robak():
    """Białawy robak (larwa), 6 segmentów po łagodnej fali, ok. 8 mm długości (głowa po prawej)."""
    promienie = [1.0, 1.05, 1.05, 1.0, 0.9, 0.7]
    czesci = [Point(-3.4 + i * 1.35, 0.5 * math.sin(i * 0.9)).buffer(r, quad_segs=12) for i, r in enumerate(promienie)]
    return affinity.translate(unary_union(czesci), -0.3, 0)


def godlo(nazwa):
    if nazwa == "brak":
        return Polygon()
    if nazwa == "mucha":
        return affinity.translate(mucha(), 0, 0.3)
    if nazwa == "mucha+robak":
        return unary_union([affinity.translate(mucha(), 0, 1.6), affinity.translate(robak(), 0, -8.0)])
    sys.exit(f"Nieznane godło '{nazwa}' (brak, mucha, mucha+robak, wglebienie).")


def zetony(zestaw, D, H, relief, nazwa_godla="brak", odstep=3.0, w_rzedzie=4, szer_obrzeza=0.8, wys_liter=3.2, r_bazowy=8.0,
           wgl_srednica=14.0, wgl_glebokosc=0.6):
    """H = grubość tarczy (np. 2 mm); napis i obrzeże wystają o `relief` (np. 0,5 mm) w kolorze B.

    nazwa_godla == "wglebienie": środek tarczy dostaje puste okrągłe wgłębienie (średnica wgl_srednica,
    głębokość wgl_glebokosc liczona od górnej powierzchni tarczy) pod własny plik Właściciela.
    """
    wglebienie = nazwa_godla == "wglebienie"
    if wglebienie:
        if wgl_srednica / 2 > r_bazowy - 0.8:
            sys.exit(f"Wgłębienie ø{wgl_srednica} mm za duże: napis zaczyna się na r={r_bazowy} mm (zostaw min. 0,8 mm ścianki).")
        if wgl_glebokosc >= H - 0.8:
            sys.exit(f"Wgłębienie {wgl_glebokosc} mm za głębokie dla tarczy {H} mm (zostaw min. 0,8 mm dna).")
    baza, wystajace = [], []
    i = 0
    for tekst, ile in zestaw:
        napis, kat = napis_po_luku(tekst, r_bazowy, wys_liter)
        print(f"napis {tekst}: litery {wys_liter:.1f} mm, łuk {kat:.0f}° (max ok. 240°)")
        if kat > 240:
            sys.exit(f"Napis {tekst} nie mieści się na łuku ({kat:.0f}°). Zmniejsz wysokość liter albo skróć napis.")
        for _ in range(ile):
            cx = (i % w_rzedzie) * (D + odstep) + D / 2
            cy = (i // w_rzedzie) * (D + odstep) + D / 2
            obrzeze = Point(0, 0).buffer(D / 2, quad_segs=32).difference(Point(0, 0).buffer(D / 2 - szer_obrzeza, quad_segs=32))
            relief_2d = unary_union([napis, obrzeze, Polygon() if wglebienie else godlo(nazwa_godla)])
            relief_2d = affinity.translate(relief_2d, cx, cy)
            tarcza = Point(cx, cy).buffer(D / 2, quad_segs=32)
            if wglebienie:
                dziura = Point(cx, cy).buffer(wgl_srednica / 2, quad_segs=48)
                baza += wyciagnij(tarcza, 0, H - wgl_glebokosc) + wyciagnij(tarcza.difference(dziura), H - wgl_glebokosc, H)
            else:
                baza += wyciagnij(tarcza, 0, H)
            wystajace += wyciagnij(relief_2d, H, H + relief)
            i += 1
    return baza, wystajace, i


def pudelko(D, H, n_kol, w_kol, luz, scianka=2.4, podloga=1.5, odstep_gniazd=1.6, grub_pokrywy=2.0,
            rowek=1.2, warga=1.2):
    r = D / 2 + luz
    szer_gniazda = 2 * r
    dl_w = n_kol * szer_gniazda + (n_kol - 1) * odstep_gniazd
    L = dl_w + 2 * scianka
    W = szer_gniazda + 2 * scianka
    h_gniazda = w_kol * H + luz
    obrys = box(0, 0, L, W)
    gniazda = unary_union([Point(scianka + r + i * (szer_gniazda + odstep_gniazd), W / 2).buffer(r, quad_segs=32)
                           for i in range(n_kol)])
    kanal = box(-1, W / 2 - (W / 2 - scianka + rowek), L - scianka, W / 2 + (W / 2 - scianka + rowek))
    okno = box(-1, scianka, L - scianka, W - scianka)
    z1 = podloga
    z2 = z1 + h_gniazda
    z3 = z2 + grub_pokrywy + luz
    z4 = z3 + warga
    korpus = (wyciagnij(obrys, 0, z1) + wyciagnij(obrys.difference(gniazda), z1, z2)
              + wyciagnij(obrys.difference(kanal), z2, z3) + wyciagnij(obrys.difference(okno), z3, z4))
    szer_pokr = (W - 2 * scianka + 2 * rowek) - 2 * luz
    dl_pokr = L - scianka - luz
    pokrywa = box(0, 0, dl_pokr, szer_pokr)
    pokrywa = pokrywa.difference(Point(0, szer_pokr / 2).buffer(4.0, quad_segs=16))  # wcięcie na palec
    pokrywa = affinity.translate(pokrywa, 0, W + 6 + (W - szer_pokr) / 2)
    return korpus, wyciagnij(pokrywa, 0, grub_pokrywy), (L, W, z4)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zestaw", default="AFFLICTED:12,ENFEEBLED:4", help="NAPIS:liczba,NAPIS:liczba")
    ap.add_argument("--srednica", type=float, default=25.0)
    ap.add_argument("--grubosc", type=float, default=2.0, help="grubość tarczy, mm")
    ap.add_argument("--relief", type=float, default=0.5, help="o ile wystają napis i obrzeże, mm")
    ap.add_argument("--kolor-a", default="zielony", help="kolor tarczy (id z konfiguratora)")
    ap.add_argument("--kolor-b", default="zolty", help="kolor napisu i pokrywy (id z konfiguratora)")
    ap.add_argument("--godlo", default="mucha", help="brak | mucha | mucha+robak (własne rysunki) | wglebienie (puste, pod plik Właściciela)")
    ap.add_argument("--wgl-srednica", type=float, default=14.0, help="średnica wgłębienia, mm (tylko --godlo wglebienie)")
    ap.add_argument("--wgl-glebokosc", type=float, default=0.6, help="głębokość wgłębienia od góry tarczy, mm")
    ap.add_argument("--pudelko", action="store_true", help="zamiast żetonów: pudełko z pokrywą")
    ap.add_argument("--kolumny", type=int, default=4)
    ap.add_argument("--w-kolumnie", type=int, default=4)
    ap.add_argument("--luz", type=float, help="luz pasowania, mm (inaczej z kalibracja.json)")
    ap.add_argument("--z-konfiguratora", metavar="PLIK.json", help="JSON z przycisku „Kopiuj” w konfiguratorze: każda pozycja to osobny 3MF + podgląd PNG (-o = katalog)")
    ap.add_argument("--tylko-podglad", action="store_true", help="z --z-konfiguratora: tylko podglądy PNG, bez 3MF")
    ap.add_argument("-o", "--wyjscie", help="plik 3MF (albo katalog dla --z-konfiguratora)")
    a = ap.parse_args()
    if a.z_konfiguratora:
        from zeton_konfigurator import uruchom
        uruchom(a.z_konfiguratora, a.wyjscie or "tmp/konfigurator", a.tylko_podglad)
        return
    if not a.wyjscie:
        ap.error("podaj -o (plik 3MF)")

    dozwolone = kolory_konfiguratora()
    if dozwolone is None:
        print("UWAGA: nie widzę pricing.v1.json sklepu, kolory niesprawdzone.")
    else:
        for k in (a.kolor_a, a.kolor_b):
            if k not in dozwolone:
                sys.exit(f"Kolor '{k}' nie jest w konfiguratorze ({', '.join(sorted(dozwolone))}).")

    if a.pudelko:
        luz = a.luz if a.luz is not None else json.loads(KALIBRACJA.read_text(encoding="utf-8"))["druk3d"].get("luz_pasowania_mm")
        if luz is None:
            sys.exit("Brak luzu pasowania: kalibracja.json ma null. Podaj --luz (wartość robocza) albo zmierz na wydruku.")
        korpus, pokrywa, (L, W, Z) = pudelko(a.srednica, a.grubosc + a.relief, a.kolumny, a.w_kolumnie, luz)
        obiekty = {f"pudelko_korpus_{a.kolor_a}": korpus, f"pudelko_pokrywa_{a.kolor_b}": pokrywa}
        print(f"pudełko {L:.1f} x {W:.1f} x {Z:.1f} mm, luz {luz:.2f} mm, gniazda {a.kolumny} x {a.w_kolumnie} żetonów")
    else:
        zestaw = [(t.split(":")[0], int(t.split(":")[1])) for t in a.zestaw.split(",")]
        baza, napisy, n = zetony(zestaw, a.srednica, a.grubosc, a.relief, a.godlo,
                                    wgl_srednica=a.wgl_srednica, wgl_glebokosc=a.wgl_glebokosc)
        obiekty = {f"zetony_tarcza_{a.kolor_a}": baza, f"zetony_napis_obrzeze_{a.kolor_b}": napisy}
        print(f"żetonów: {n}")

    mn, mx = granice(obiekty)
    for bryly in obiekty.values():
        for w, _ in bryly:
            w[:, 0] -= mn[0] - 5
            w[:, 1] -= mn[1] - 5
    mn, mx = granice(obiekty)
    zle = sum(kontrola(b) for b in obiekty.values())
    print(f"wymiary: {mx[0]-mn[0]:.1f} x {mx[1]-mn[1]:.1f} x {mx[2]-mn[2]:.1f} mm; krawędzie nieszczelne: {zle}")
    Path(a.wyjscie).parent.mkdir(parents=True, exist_ok=True)
    zapisz_3mf(a.wyjscie, obiekty)
    print("zapisano", a.wyjscie)


if __name__ == "__main__":
    main()
