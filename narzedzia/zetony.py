"""Generator żetonów ø25 mm z napisem (druk 3D, dwa kolory) i pudełka z wsuwaną pokrywą, do 3MF.

Żeton: tarcza w kolorze A z wpuszczonym napisem w kolorze B (napis równo z powierzchnią,
więc żetony ładnie się układają w stosy). Napis to zwykły tekst (czcionka DejaVu Sans Bold),
bez żadnych symboli. Kolory to identyfikatory z listy konfiguratora sklepu
(pricing.v1.json → filamentColors); inne skrypt odrzuca.

Pudełko: n kolumn okrągłych gniazd po `w-kolumnie` żetonów, wsuwana pokrywa w rowkach.
Luz pasowania NIE ma wartości domyślnej: z kalibracja.json (druk3d.luz_pasowania_mm) albo --luz.
Bez luzu skrypt robi same żetony (one luzu nie potrzebują).

Przykłady (z folderu głównego repo):
  narzedzia/.venv/Scripts/python narzedzia/zetony.py --zestaw AFFLICTED:12,ENFEEBLED:4 -o tmp/zetony.3mf
  narzedzia/.venv/Scripts/python narzedzia/zetony.py --pudelko --luz 0.3 --kolumny 4 --w-kolumnie 4 -o tmp/pudelko.3mf
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Point, Polygon, box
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


def napis_ksztalt(tekst, max_szer, max_wys):
    """Kształt 2D napisu, wyśrodkowany w (0,0), dopasowany do pola max_szer × max_wys."""
    tp = TextPath((0, 0), tekst, size=10, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    wynik = None
    for pts in sorted(tp.to_polygons(closed_only=True), key=lambda p: -abs(Polygon(p).area)):
        p = Polygon(pts).buffer(0)
        wynik = p if wynik is None else wynik.symmetric_difference(p)
    x0, y0, x1, y1 = wynik.bounds
    s = min(max_szer / (x1 - x0), max_wys / (y1 - y0))
    wynik = affinity.scale(wynik, s, s, origin=(0, 0))
    x0, y0, x1, y1 = wynik.bounds
    return affinity.translate(wynik, -(x0 + x1) / 2, -(y0 + y1) / 2), (y1 - y0)


def zetony(zestaw, D, H, glebokosc, odstep=3.0, w_rzedzie=4):
    baza, napisy = [], []
    i = 0
    for tekst, ile in zestaw:
        ksztalt, wys = napis_ksztalt(tekst, 0.82 * D, 0.28 * D)
        print(f"napis {tekst}: wysokość liter {wys:.2f} mm (grubość kreski ok. {wys * 0.19:.2f} mm)")
        for _ in range(ile):
            cx = (i % w_rzedzie) * (D + odstep) + D / 2
            cy = (i // w_rzedzie) * (D + odstep) + D / 2
            n = affinity.translate(ksztalt, cx, cy)
            tarcza = Point(cx, cy).buffer(D / 2, quad_segs=32)
            baza += wyciagnij(tarcza, 0, H - glebokosc)                       # pełna warstwa pod napisem
            baza += wyciagnij(tarcza.difference(n), H - glebokosc, H)        # tarcza z wpuszczonym napisem
            napisy += wyciagnij(n, H - glebokosc, H)
            i += 1
    return baza, napisy, i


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
    ap.add_argument("--grubosc", type=float, default=3.0)
    ap.add_argument("--glebokosc-napisu", type=float, default=0.8)
    ap.add_argument("--kolor-a", default="czarny", help="kolor tarczy (id z konfiguratora)")
    ap.add_argument("--kolor-b", default="zielony", help="kolor napisu i pokrywy (id z konfiguratora)")
    ap.add_argument("--pudelko", action="store_true", help="zamiast żetonów: pudełko z pokrywą")
    ap.add_argument("--kolumny", type=int, default=4)
    ap.add_argument("--w-kolumnie", type=int, default=4)
    ap.add_argument("--luz", type=float, help="luz pasowania, mm (inaczej z kalibracja.json)")
    ap.add_argument("-o", "--wyjscie", required=True)
    a = ap.parse_args()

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
        korpus, pokrywa, (L, W, Z) = pudelko(a.srednica, a.grubosc, a.kolumny, a.w_kolumnie, luz)
        obiekty = {f"pudelko_korpus_{a.kolor_a}": korpus, f"pudelko_pokrywa_{a.kolor_b}": pokrywa}
        print(f"pudełko {L:.1f} x {W:.1f} x {Z:.1f} mm, luz {luz:.2f} mm, gniazda {a.kolumny} x {a.w_kolumnie} żetonów")
    else:
        zestaw = [(t.split(":")[0], int(t.split(":")[1])) for t in a.zestaw.split(",")]
        baza, napisy, n = zetony(zestaw, a.srednica, a.grubosc, a.glebokosc_napisu)
        obiekty = {f"zetony_tarcza_{a.kolor_a}": baza, f"zetony_napis_{a.kolor_b}": napisy}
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
