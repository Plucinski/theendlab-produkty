"""Generator miarki przegubowej (druk 3D, print-in-place) do 3MF.

Miarka to łańcuch modułów. Odległość między osiami sąsiednich przegubów wynosi
dokładnie `modul` (domyślnie 25,4 mm = 1 cal), więc miarka mierzy poprawnie także zgięta.
Zgina się tylko płasko po stole (oś zawiasu pionowa). Moduły parzyste i nieparzyste
to dwa osobne obiekty w 3MF (dwa kolory). Przy każdej osi jest ząbek (V-nacięcie)
na obu krawędziach.

Luz zawiasu NIE ma wartości domyślnej: bierze się go z kalibracja.json
(druk3d.luz_zawiasu_print_in_place_mm) albo z parametru --luz. Dopóki luz nie jest
zmierzony na wydruku, użyj --test z kilkoma luzami i wydrukuj próbki.

Przykłady (z folderu głównego repo):
  narzedzia/.venv/Scripts/python narzedzia/miarki.py --test 0.2,0.3,0.4,0.5 -o tmp/miarka-test.3mf
  narzedzia/.venv/Scripts/python narzedzia/miarki.py --luz 0.3 -o produkty/P-005-.../produkcja/model.3mf
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

from siatka3d import granice, kontrola, przesun_obroc, wyciagnij, zapisz_3mf

KALIBRACJA = Path(__file__).resolve().parent.parent / "kalibracja.json"


def luz_z_kalibracji():
    dane = json.loads(KALIBRACJA.read_text(encoding="utf-8"))
    return dane["druk3d"].get("luz_zawiasu_print_in_place_mm")


def modul(k, P, szer, grub, luz, r_sworzen, p):
    """Warstwy (z0, z1, kształt) jednego modułu o numerze k (oś otworu w k*P, oś sworznia w (k+1)*P)."""
    R = szer / 2
    gc = luz                       # luz poziomy między modułami
    g = luz                        # luz pionowy między językiem a widełkami
    tt = grub - 2 * p - 2 * g      # grubość języka
    if tt < 1.0:
        raise SystemExit(f"Język przegubu ma {tt:.2f} mm (min. 1,0). Zmniejsz luz lub ściankę widełek, zwiększ grubość.")
    ox = k * P
    korpus = box(ox + R + gc, -R, ox + P - R - gc, R)
    sworzen = Point(ox + P, 0).buffer(r_sworzen, quad_segs=16)
    widelki = unary_union([box(ox + P - R - gc - 0.5, -R, ox + P, R), Point(ox + P, 0).buffer(R, quad_segs=24)])
    jezyk = unary_union([Point(ox, 0).buffer(R, quad_segs=24), box(ox, -R, ox + R + gc + 0.5, R)])
    jezyk = jezyk.difference(Point(ox, 0).buffer(r_sworzen + luz, quad_segs=16))

    def zab(x):
        d = 1.0
        return [Polygon([(x - d, R + 0.01), (x + d, R + 0.01), (x, R - d)]),
                Polygon([(x - d, -R - 0.01), (x + d, -R - 0.01), (x, -R + d)])]

    zeby = unary_union(zab(ox) + zab(ox + P))
    z = [0.0, p, p + g, p + g + tt, p + 2 * g + tt, grub]
    return [
        (z[0], z[1], unary_union([korpus, widelki]).difference(zeby)),
        (z[1], z[2], unary_union([korpus, sworzen])),
        (z[2], z[3], unary_union([korpus, jezyk, sworzen]).difference(zeby)),
        (z[3], z[4], unary_union([korpus, sworzen])),
        (z[4], z[5], unary_union([korpus, widelki]).difference(zeby)),
    ], g


def lancuch(liczba, P, szer, grub, luz, r_sworzen, p, dy=0.0):
    """Zwraca {0: [bryły parzystych], 1: [bryły nieparzystych]} i listę warstw do kontroli."""
    kolory = {0: [], 1: []}
    warstwy = []
    for k in range(liczba):
        w, _ = modul(k, P, szer, grub, luz, r_sworzen, p)
        warstwy.append(w)
        for z0, z1, ksztalt in w:
            ksztalt = przesun_obroc(ksztalt, dy=dy)
            kolory[k % 2] += wyciagnij(ksztalt, z0, z1)
    return kolory, warstwy


def sprawdz_luzy(warstwy, luz):
    """Najmniejsza odległość w płaszczyźnie między sąsiednimi modułami w tej samej warstwie."""
    najmniej = 1e9
    for a, b in zip(warstwy, warstwy[1:]):
        for (_, _, sa), (_, _, sb) in zip(a, b):
            najmniej = min(najmniej, sa.distance(sb))
    return najmniej


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cale", type=int, default=10, help="liczba cali (modułów), domyślnie 10")
    ap.add_argument("--modul", type=float, default=25.4, help="odległość między osiami, mm (1 cal = 25,4)")
    ap.add_argument("--szerokosc", type=float, default=12.0)
    ap.add_argument("--grubosc", type=float, default=4.0)
    ap.add_argument("--luz", type=float, help="luz zawiasu, mm (inaczej z kalibracja.json)")
    ap.add_argument("--test", help="lista luzów po przecinku: paski próbne po 3 moduły zamiast miarki")
    ap.add_argument("--promien-sworznia", type=float, default=2.0)
    ap.add_argument("--scianka-widelek", type=float, default=1.0, help="grubość każdych widełek, mm")
    ap.add_argument("--obrot", type=float, default=0.0, help="obrót całej miarki na stole, stopnie (np. 45)")
    ap.add_argument("-o", "--wyjscie", required=True)
    a = ap.parse_args()

    obiekty = {}
    if a.test:
        luzy = [float(x) for x in a.test.split(",")]
        etykieta = "PROBA"
        for i, luz in enumerate(luzy):
            kol, war = lancuch(3, a.modul, a.szerokosc, a.grubosc, luz, a.promien_sworznia, a.scianka_widelek,
                               dy=i * (a.szerokosc + 4))
            for c in (0, 1):
                obiekty.setdefault(f"proba_kolor{'AB'[c]}", []).extend(kol[c])
            print(f"luz {luz:.2f} mm: najmniejsza szczelina w planie {sprawdz_luzy(war, luz):.3f} mm")
    else:
        luz = a.luz if a.luz is not None else luz_z_kalibracji()
        if luz is None:
            sys.exit("Brak luzu zawiasu: kalibracja.json ma null. Podaj --luz albo zrób najpierw wydruk próbny (--test).")
        kol, war = lancuch(a.cale, a.modul, a.szerokosc, a.grubosc, luz, a.promien_sworznia, a.scianka_widelek)
        obiekty = {"miarka_kolorA": kol[0], "miarka_kolorB": kol[1]}
        print(f"luz {luz:.2f} mm: najmniejsza szczelina w planie {sprawdz_luzy(war, luz):.3f} mm")
        print(f"odległość osi: {a.modul} mm, od osi 0 do osi {a.cale}: {a.cale * a.modul:.1f} mm")

    if a.obrot:
        import numpy as np
        mn, mx = granice(obiekty)
        c = ((mn[0] + mx[0]) / 2, (mn[1] + mx[1]) / 2)
        t = np.radians(a.obrot)
        for nazwa, bryly in obiekty.items():
            nowe = []
            for w, tri in bryly:
                w = w.copy()
                x, y = w[:, 0] - c[0], w[:, 1] - c[1]
                w[:, 0] = c[0] + x * np.cos(t) - y * np.sin(t)
                w[:, 1] = c[1] + x * np.sin(t) + y * np.cos(t)
                nowe.append((w, tri))
            obiekty[nazwa] = nowe

    mn, mx = granice(obiekty)
    # przesunięcie do dodatnich współrzędnych
    for nazwa, bryly in obiekty.items():
        for w, _ in bryly:
            w[:, 0] -= mn[0] - 5
            w[:, 1] -= mn[1] - 5
    mn, mx = granice(obiekty)
    zle = sum(kontrola(b) for b in obiekty.values())
    print(f"wymiary: {mx[0]-mn[0]:.1f} x {mx[1]-mn[1]:.1f} x {mx[2]-mn[2]:.1f} mm; "
          f"krawędzie nieszczelne: {zle}")
    Path(a.wyjscie).parent.mkdir(parents=True, exist_ok=True)
    zapisz_3mf(a.wyjscie, obiekty)
    print("zapisano", a.wyjscie)


if __name__ == "__main__":
    main()
