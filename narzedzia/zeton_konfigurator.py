"""Żetony 3D 1:1 z konfiguratorem sklepu (makieta: docs/konfigurator-makieta/konfigurator-makieta.html).

Geometria jest przeniesiona z funkcji buildToken, textEl i markStyle makiety:
rant 0,5 mm, margines 0,9 mm, promień łuku napisu, odstęp wzór-napis, automatyczne zmniejszanie
wzoru, napis na łuku i poziomo, żeton okrągły i prostokątny. Wzory pochodzą wyłącznie z motifs.json
sklepu (pole 100 x 100 z regułą wypełnienia), czcionki z narzedzia/fonts (Google Fonts, licencja OFL).

Wejście: JSON z przycisku „Kopiuj" w konfiguratorze (obiekt z listą "pozycje" albo pojedyncza pozycja).
Każda pozycja to osobny plik 3MF i PNG z podglądem (podgląd powstaje PRZED 3MF).

Tryby (grubość bazy 2 mm, wysokość reliefu / głębokość 0,6 mm):
  raised  wypukły: wzór, napis i rant wystają 0,6 mm w kolorze „reszty"
  inlay   wpust: dwa kolory, powierzchnia płaska (wzór, napis i rant wpuszczone na 0,6 mm)
  engrave grawer: wgłębienie 0,6 mm w jednym kolorze (rantu nie ma, jak w konfiguratorze)

Uwaga: kerning i ligatury liczy HarfBuzz (jak przeglądarka), a nie przeglądarka, więc rozstaw liter
może minimalnie różnić się od makiety. Wysokość liter to „capH" z konfiguratora: rozmiar czcionki =
capH / 0,72, tak jak w makiecie (rzeczywista wysokość wersalików zależy od czcionki).
"""
from __future__ import annotations

import io
import json
import math
import re
import sys
import textwrap
from functools import lru_cache
from pathlib import Path

import numpy as np
import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import polygonize, unary_union

from siatka3d import granice, kontrola, wyciagnij, zapisz_3mf

KATALOG = Path(__file__).resolve().parent
FONTY_DIR = KATALOG / "fonts"
SKLEP = Path(r"C:\Users\wpluc\Documents\projekty\theendlab\store\packages\configurator-core\data")
BAZA_MM = 2.0          # grubość bazy
RELIEF_MM = 0.6        # wysokość reliefu / głębokość wpustu i grawerunku
RIM, PAD = 0.5, 0.9    # rant i margines (jak w makiecie)
DYSZA_MM = 0.4

# kolejność i parametry jak FONTS w makiecie
FONTY = [
    {"n": "Cinzel Black", "id": "cinzel-black", "plik": "Cinzel-VariableFont_wght.ttf", "waga": 900, "min": 4.5},
    {"n": "Pirata One", "id": "pirata-one", "plik": "PirataOne-Regular.ttf", "waga": 400, "min": 4.5},
    {"n": "Uncial Antiqua", "id": "uncial-antiqua", "plik": "UncialAntiqua-Regular.ttf", "waga": 400, "min": 5},
    {"n": "Saira Stencil One", "id": "saira-stencil-one", "plik": "SairaStencilOne-Regular.ttf", "waga": 400, "min": 3.5},
    {"n": "Black Ops One", "id": "black-ops-one", "plik": "BlackOpsOne-Regular.ttf", "waga": 400, "min": 3.5},
    {"n": "Russo One", "id": "russo-one", "plik": "RussoOne-Regular.ttf", "waga": 400, "min": 3.5},
    {"n": "Orbitron Black", "id": "orbitron-black", "plik": "Orbitron-VariableFont_wght.ttf", "waga": 900, "min": 3.5, "noPL": True},
]
PL_RE = re.compile("[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")
DOMYSLNE = dict(ksztalt="round", d=25.0, w=30.0, l=20.0, base="czarny", accent="zolty", mode="raised", layout="arc",
                motyw=None, text="", font=0, capH=4.5, symSize=10.0, gx=0.0, gy=0.0, arcMode="auto", arcR=6.5,
                spanMode="auto", arcSpan=180.0)


def clamp(v, a, b):
    try:
        v = float(v)
    except (TypeError, ValueError):
        v = a
    if not math.isfinite(v):
        v = a
    return min(b, max(a, v))


def lo(a):
    return math.ceil(a * 10 - 1e-6) / 10


def hi(a):
    return math.floor(a * 10 + 1e-6) / 10


def rng(a, b):
    if a > b:
        a = b = round((a + b) * 5) / 10
    return a, b


def nf(x, d=1):
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


# ---------------------------------------------------------------- wypełnienie (reguła nonzero / evenodd)
def _winding(px, py, c):
    x0, y0 = c[:, 0], c[:, 1]
    x1, y1 = np.roll(x0, -1), np.roll(y0, -1)
    w_gore = (y0 <= py) & (y1 > py)
    w_dol = (y0 > py) & (y1 <= py)
    lewo = (x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)
    return int(np.sum(w_gore & (lewo > 0)) - np.sum(w_dol & (lewo < 0)))


def wypelnij(kontury, regula="nonzero"):
    """Kształt wypełniony według reguły SVG (nonzero / evenodd) z listy konturów (Nx2)."""
    kontury = [np.asarray(c, float) for c in kontury if len(c) >= 3]
    if not kontury:
        return Polygon()
    linie = unary_union([LineString(np.vstack([c, c[:1]])) for c in kontury])
    sciany = list(polygonize(linie))
    zostaw = []
    for s in sciany:
        p = s.representative_point()
        w = [_winding(p.x, p.y, c) for c in kontury]
        if (regula == "evenodd" and sum(abs(x) for x in w) % 2 == 1) or (regula != "evenodd" and sum(w) != 0):
            zostaw.append(s)
    return unary_union(zostaw).buffer(0)


# ---------------------------------------------------------------- wzory z motifs.json
@lru_cache(maxsize=1)
def wzory():
    sciezka = SKLEP / "motifs.json"
    if not sciezka.exists():
        sys.exit(f"Brak {sciezka}: wzory biorę tylko z motifs.json sklepu.")
    return {m["id"]: m for m in json.loads(sciezka.read_text(encoding="utf-8"))}


def _sciezka_na_kontury(d):
    """Ścieżka SVG (M L C Z, współrzędne bezwzględne) → lista konturów w polu 100 x 100."""
    tok = re.findall(r"[MLCZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    kontury, biez, i, cmd = [], [], 0, None
    while i < len(tok):
        t = tok[i]
        if t in "MLCZ" and not re.match(r"-?\d", t):
            cmd = t
            i += 1
            if cmd == "Z":
                if len(biez) >= 3:
                    kontury.append(np.array(biez))
                biez = []
            continue
        if cmd == "M":
            if len(biez) >= 3:
                kontury.append(np.array(biez))
            biez = [(float(tok[i]), float(tok[i + 1]))]
            cmd, i = "L", i + 2
        elif cmd == "L":
            biez.append((float(tok[i]), float(tok[i + 1])))
            i += 2
        elif cmd == "C":
            p0 = biez[-1]
            p1, p2, p3 = [(float(tok[i + k]), float(tok[i + k + 1])) for k in (0, 2, 4)]
            for u in np.linspace(0, 1, 17)[1:]:
                a = (1 - u) ** 3
                b = 3 * (1 - u) ** 2 * u
                c = 3 * (1 - u) * u ** 2
                e = u ** 3
                biez.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
            i += 6
        else:
            i += 1
    if len(biez) >= 3:
        kontury.append(np.array(biez))
    return kontury


@lru_cache(maxsize=None)
def wzor_100(id_):
    m = wzory()[id_]
    return wypelnij(_sciezka_na_kontury(m["d"]), m["rule"])


# ---------------------------------------------------------------- czcionki, kształtowanie tekstu
class _Pen(BasePen):
    def __init__(self, gs):
        super().__init__(gs)
        self.kontury, self._k = [], None

    def _moveTo(self, p):
        self._k = [p]

    def _lineTo(self, p):
        self._k.append(p)

    def _curveToOne(self, a, b, c):
        p0 = self._k[-1]
        for u in np.linspace(0, 1, 11)[1:]:
            w = ((1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u ** 2, u ** 3)
            self._k.append((sum(w[j] * q[0] for j, q in enumerate((p0, a, b, c))),
                            sum(w[j] * q[1] for j, q in enumerate((p0, a, b, c)))))

    def _qCurveToOne(self, a, b):
        p0 = self._k[-1]
        for u in np.linspace(0, 1, 9)[1:]:
            self._k.append(((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * a[0] + u * u * b[0],
                            (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * a[1] + u * u * b[1]))

    def _closePath(self):
        if self._k and len(self._k) >= 3:
            self.kontury.append(np.array(self._k))
        self._k = None

    _endPath = _closePath


@lru_cache(maxsize=None)
def _font(idx):
    f = FONTY[idx]
    sciezka = FONTY_DIR / f["plik"]
    if not sciezka.exists():
        sys.exit(f"Brak czcionki {sciezka}.")
    tt = TTFont(sciezka)
    if "fvar" in tt:
        tt = instantiateVariableFont(tt, {"wght": f["waga"]})
    bufor = io.BytesIO()
    tt.save(bufor)
    dane = bufor.getvalue()
    return TTFont(io.BytesIO(dane)), hb.Font(hb.Face(dane)), tt["head"].unitsPerEm


@lru_cache(maxsize=None)
def _glif(idx, gid):
    tt, _, _ = _font(idx)
    gs = tt.getGlyphSet()
    pen = _Pen(gs)
    gs[tt.getGlyphName(gid)].draw(pen)
    return wypelnij(pen.kontury, "nonzero")


def czcionka_dla(tekst, idx):
    f = FONTY[idx]
    return 5 if (f.get("noPL") and PL_RE.search(tekst)) else idx


def uloz_tekst(tekst, idx, cap_h):
    """Lista (gid, pozycja_pisaka, advance, x_off, y_off) w mm i długość naturalna (jak getComputedTextLength)."""
    _, hbf, upem = _font(idx)
    sk = (cap_h / 0.72) / upem
    buf = hb.Buffer()
    buf.add_str(tekst)
    buf.guess_segment_properties()
    hb.shape(hbf, buf, {"kern": True, "liga": True})
    x, wynik = 0.0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        wynik.append((info.codepoint, x, pos.x_advance * sk, pos.x_offset * sk, pos.y_offset * sk))
        x += pos.x_advance * sk
    return wynik, x, sk


def _glif_lokalny(idx, gid, sk, kx, x_off, y_off):
    """Kształt glifu w układzie SVG (y w dół): początek glifu w (0,0), x skalowane o kx."""
    g = _glif(idx, gid)
    if g.is_empty:
        return g
    g = affinity.scale(g, sk * kx, -sk, origin=(0, 0))
    return affinity.translate(g, x_off * kx, -y_off)


def napis_na_luku(tekst, idx, cap_h, cx, cy, Rb, rozpietosc=None):
    glify, dl, sk = uloz_tekst(tekst, idx, cap_h)
    kx, extra, calk = 1.0, 0.0, dl
    if rozpietosc is not None:  # data-fixed: textLength = Rb * rozpietosc
        tg = Rb * rozpietosc * math.pi / 180
        if tg > 0:
            if dl > tg:
                kx, calk = tg / dl, tg
            else:
                extra, calk = (tg - dl) / max(len(glify) - 1, 1), tg
    else:                       # data-max = 2 pi Rb 0.9
        mx = 2 * math.pi * Rb * 0.9
        if dl > mx > 0:
            kx, calk = mx / dl, mx
    s0 = math.pi * Rb - calk / 2
    czesci = []
    for i, (gid, x, adv, xo, yo) in enumerate(glify):
        a_ = adv * kx + (extra if i < len(glify) - 1 else 0)
        s_mid = s0 + x * kx + i * extra + adv * kx / 2
        alfa = math.pi / 2 + s_mid / Rb
        g = _glif_lokalny(idx, gid, sk, kx, xo, yo)
        if g.is_empty:
            continue
        g = affinity.translate(g, -(adv * kx) / 2, 0)  # środek advance glifu w punkcie ścieżki
        g = affinity.rotate(g, math.degrees(alfa) + 90, origin=(0, 0))
        czesci.append(affinity.translate(g, cx + Rb * math.cos(alfa), cy + Rb * math.sin(alfa)))
    return unary_union(czesci), calk


def napis_poziomo(tekst, idx, cap_h, cx, baza_y, max_w):
    glify, dl, sk = uloz_tekst(tekst, idx, cap_h)
    kx = max_w / dl if dl > max_w > 0 else 1.0
    x0 = cx - dl * kx / 2
    czesci = []
    for gid, x, adv, xo, yo in glify:
        g = _glif_lokalny(idx, gid, sk, kx, xo, yo)
        if not g.is_empty:
            czesci.append(affinity.translate(g, x0 + x * kx, baza_y))
    return unary_union(czesci), dl * kx


# ---------------------------------------------------------------- filamenty
@lru_cache(maxsize=1)
def filamenty():
    sciezka = SKLEP / "pricing.v1.json"
    if not sciezka.exists():
        sys.exit(f"Brak {sciezka}: kolory biorę tylko z konfiguratora.")
    dane = json.loads(sciezka.read_text(encoding="utf-8"))
    return {k["id"]: k["preview"] for k in dane["filamentColors"] if k.get("enabled")}


def kolor(id_):
    f = filamenty()
    if id_ not in f:
        sys.exit(f"Kolor '{id_}' nie jest w konfiguratorze ({', '.join(sorted(f))}).")
    return f[id_]


def _hex(h):
    n = int(h[1:], 16)
    return (n >> 16) & 255, (n >> 8) & 255, n & 255


def ciemniejszy(h, k):
    return tuple(round(x * k) for x in _hex(h))


# ---------------------------------------------------------------- pozycja z konfiguratora
def pozycja_z_json(o):
    if o.get("produkt", "zeton") != "zeton":
        sys.exit("Ta pozycja to miarka, nie żeton (miarki robi miarki.py).")
    if o.get("material", "print3d") != "print3d":
        sys.exit("Ta pozycja jest na HDF (laser). Żetony 3D robię tylko dla materiału print3d.")
    P = dict(DOMYSLNE)
    P["ksztalt"] = "round" if o.get("ksztalt", "round") == "round" else "rect"
    wm = o.get("wymiary_mm", {})
    P["d"], P["w"], P["l"] = wm.get("srednica", 25), wm.get("szerokosc", 30), wm.get("dlugosc", 20)
    P["base"] = o.get("kolor_bazy", "czarny")
    P["mode"] = o.get("tryb", "raised")
    P["accent"] = o.get("kolor_reszty", P["base"])
    g = o.get("grafika", {})
    if g.get("typ") == "wzor":
        P["motyw"] = g.get("id")
    elif g.get("typ") == "wlasne_logo":
        sys.exit("Własne logo nie jest obsługiwane (tylko wzory z motifs.json).")
    n = o.get("napis", {})
    P["text"] = str(n.get("tekst", ""))
    nazwa = n.get("czcionka", "Cinzel Black")
    P["font"] = next((i for i, f in enumerate(FONTY) if nazwa in (f["n"], f["id"])), None)
    if P["font"] is None:
        sys.exit(f"Nieznana czcionka '{nazwa}'.")
    P["capH"] = n.get("wysokosc_liter_mm", P["capH"])
    P["layout"] = o.get("uklad", "arc")
    P["symSize"] = o.get("rozmiar_wzoru_mm", P["symSize"])
    p = o.get("polozenie_wzoru_mm", {})
    P["gx"], P["gy"] = p.get("x", 0), p.get("y", 0)
    luk = o.get("luk", {})
    if luk.get("odsuniecie_od_srodka_mm", "auto") != "auto":
        P["arcMode"], P["arcR"] = "manual", luk["odsuniecie_od_srodka_mm"]
    roz = luk.get("rozpietosc", "auto")
    if roz != "auto":
        P["spanMode"], P["arcSpan"] = "fixed", float(str(roz).replace("°", ""))
    P["_nazwa"] = o.get("nazwa", "")
    P["_lp"] = o.get("lp", 1)
    P["_ilosc"] = o.get("ilosc", 1)
    return P


def wczytaj_json(sciezka):
    dane = json.loads(Path(sciezka).read_text(encoding="utf-8-sig"))
    poz = dane["pozycje"] if isinstance(dane, dict) and "pozycje" in dane else [dane]
    return [pozycja_z_json(dict(o, lp=o.get("lp", i + 1))) for i, o in enumerate(poz)]


# ---------------------------------------------------------------- buildToken
def zbuduj(P):
    """Port buildToken. Zwraca słownik z kształtami 2D (mm, układ SVG: y w dół) i ostrzeżeniami."""
    ostrz = []
    okragly = P["ksztalt"] == "round"
    d, w, l = clamp(P["d"], 15, 100), clamp(P["w"], 10, 100), clamp(P["l"], 10, 100)
    W, H = (d, d) if okragly else (w, l)
    cx, cy, r = W / 2, H / 2, d / 2
    mode = P["mode"]
    kolor(P["base"])
    if mode != "engrave":
        kolor(P["accent"])
    cap_h = clamp(P["capH"], 1.5, 25)
    wzor_id = P["motyw"]
    if wzor_id and wzor_id not in wzory():
        sys.exit(f"Wzór {wzor_id} nie istnieje w motifs.json.")
    ma_wzor = bool(wzor_id)
    tekst = P["text"].strip()
    ma_tekst = bool(tekst)
    uklad = P["layout"] if okragly else "straight"
    min_dim = min(W, H)
    sym = min(clamp(P["symSize"], 4, 80), min_dim - 2 * PAD - 1)
    if sym < P["symSize"] - 0.01 and ma_wzor:
        ostrz.append(("info", f"Rozmiar wzoru zmniejszony do {nf(sym)} mm, żeby zmieścił się na żetonie."))
    idx = czcionka_dla(tekst, P["font"]) if ma_tekst else P["font"]
    if ma_tekst and idx != P["font"]:
        ostrz.append(("info", "Czcionka Orbitron Black nie ma polskich liter, więc napis użyje czcionki Russo One (tak jak w Token Labie)."))

    gap = max(0.8, cap_h * 0.3)
    sym_draw, sym_cy = sym, cy
    napis = Polygon()
    arc_rb = None

    def chord(y):
        dy, R = abs(y - cy), r - PAD
        return 2 * math.sqrt(max(0, R * R - dy * dy)) if okragly else W - 2 * PAD

    if uklad == "arc" and ma_tekst:
        Rb = r - RIM - 0.4 - cap_h - 0.6
        if P["arcMode"] == "manual":
            Rb = clamp(P["arcR"], 2, max(2, r - PAD))
        if Rb < 2:
            ostrz.append(("warn", "Napis na łuku jest za duży dla tego żetonu. Zmniejsz litery albo zwiększ średnicę."))
            Rb = 2
        arc_rb = Rb
        if P["arcMode"] == "manual" and Rb + cap_h > r - RIM - 0.2:
            ostrz.append(("warn", "Napis na łuku wystaje poza rant żetonu. Zmniejsz odsunięcie od środka."))
        if ma_wzor:
            max_s = 2 * (Rb - 0.8)
            if max_s < sym_draw:
                sym_draw = max(2, max_s)
                ostrz.append(("info", f"Wzór zmniejszony do {nf(sym_draw)} mm, żeby nie dotykał napisu na łuku."))
        roz = clamp(P["arcSpan"], 20, 360) if P["spanMode"] == "fixed" else None
        napis, _ = napis_na_luku(tekst, idx, cap_h, cx, cy, Rb, roz)
    elif ma_tekst:
        if ma_wzor:
            total, avail = sym_draw + gap + cap_h, H - 2 * PAD
            if total > avail:
                sym_draw = max(2, avail - gap - cap_h)
                total = sym_draw + gap + cap_h
                ostrz.append(("info", f"Wzór zmniejszony do {nf(sym_draw)} mm, żeby zmieścił się razem z napisem."))
            top = cy - total / 2
            sym_cy = top + sym_draw / 2
            tcy = top + sym_draw + gap + cap_h / 2
            baza_y = tcy + cap_h / 2
            max_w = max(2, chord(tcy + cap_h / 2) - 1)
        else:
            baza_y = cy + cap_h / 2
            max_w = max(2, chord(cy + cap_h / 2) - 1)
        napis, _ = napis_poziomo(tekst, idx, cap_h, cx, baza_y, max_w)

    # wzór: położenie z ograniczeniami jak w makiecie
    wzor = Polygon()
    sx = sy = None
    if ma_wzor:
        g100 = wzor_100(wzor_id)
        x0, y0, x1, y1 = g100.bounds
        ink = dict(l=x0 / 100 * sym_draw, r=(1 - x1 / 100) * sym_draw, t=y0 / 100 * sym_draw, b=(1 - y1 / 100) * sym_draw)
        lim_x = rng(lo(sym_draw / 2 - ink["l"] - cx), hi(W - sym_draw / 2 + ink["r"] - cx))
        lim_y = rng(lo(sym_cy - (H - sym_draw / 2 + ink["b"])), hi(sym_cy - (sym_draw / 2 - ink["t"])))
        gx, gy = clamp(P["gx"], *lim_x), clamp(P["gy"], *lim_y)
        sx, sy = cx + gx, sym_cy - gy
        k = sym_draw / 100
        wzor = affinity.translate(affinity.scale(g100, k, k, origin=(0, 0)), sx - sym_draw / 2, sy - sym_draw / 2)

    # rant i obrys
    if okragly:
        baza = Point(cx, cy).buffer(r, quad_segs=48)
        rant = baza.difference(Point(cx, cy).buffer(r - RIM, quad_segs=48))
    else:
        baza = box(0.8, 0.8, W - 0.8, H - 0.8).buffer(0.8, quad_segs=12)
        sr = box(RIM / 2 + 0.5, RIM / 2 + 0.5, W - RIM / 2 - 0.5, H - RIM / 2 - 0.5).buffer(0.5, quad_segs=12)  # linia środkowa rantu
        rant = sr.buffer(RIM / 2, quad_segs=12).difference(sr.buffer(-RIM / 2, quad_segs=12))

    # ostrzeżenia jak w makiecie + cienkie linie
    if ma_tekst:
        minimum = FONTY[P["font"]]["min"]
        if cap_h < minimum:
            ostrz.append(("warn", f"Litery {nf(cap_h)} mm są niższe niż zalecane minimum {nf(minimum)} mm dla druku 3D (dysza 0,4 mm). Napis może wyjść nieczytelnie."))
    if ma_wzor:
        if sym_draw < 10:
            ostrz.append(("warn", f"Wzór ma {nf(sym_draw)} mm. Drobne szczegóły mogą się nie wydrukować (zalecane od 10 mm)."))
        if not baza.buffer(1e-6).contains(wzor):
            ostrz.append(("warn", "Wzór wystaje poza żeton. Przesuń go albo zmniejsz."))
    obraz = unary_union([wzor, napis])
    if not obraz.is_empty:
        otwarte = obraz.buffer(-DYSZA_MM / 2, join_style="round").buffer(DYSZA_MM / 2, join_style="round")
        stracone = obraz.difference(otwarte)
        czesci = [g for g in getattr(stracone, "geoms", [stracone]) if g.area >= 0.10]
        if czesci:
            lacznie = sum(g.area for g in czesci)
            ostrz.append(("warn", f"Linie cieńsze niż {nf(DYSZA_MM)} mm (dysza): {len(czesci)} miejsc, łącznie {nf(lacznie, 2)} mm kw. Mogą się nie wydrukować albo zlać."))

    relief = unary_union([obraz] + ([rant] if mode != "engrave" else []))
    return dict(W=W, H=H, cx=cx, cy=cy, r=r, okragly=okragly, baza=baza, rant=rant, wzor=wzor, napis=napis,
                relief=relief.intersection(baza), ostrz=ostrz, arc_rb=arc_rb, sym=sym_draw, P=P)


# ---------------------------------------------------------------- podgląd PNG (wygląd z konfiguratora)
PX = 50   # px na mm
SS = 2    # supersampling

_TLO, _SIATKA, _INK = (0xE4, 0xE1, 0xD8), (0xD4, 0xD1, 0xC6), (0x0B, 0x0B, 0x0C)


def _maska(geom, rozmiar, dx=0.0, dy=0.0, ox=4, oy=4):
    """Maska 'L' kształtu (mm, układ SVG) w skali PX*SS; (ox, oy) to przesunięcie widoku w mm.

    Każdy wielokąt (z otworami) rysowany osobno i dodawany do maski, żeby otwór jednego
    (np. rantu) nie kasował wielokątów leżących w jego wnętrzu.
    """
    img = Image.new("L", (rozmiar[0] * SS, rozmiar[1] * SS), 0)

    def px(c, x0, y0):
        return [((x + dx + ox) * PX * SS - x0, (y + dy + oy) * PX * SS - y0) for x, y in c]
    for p in getattr(geom, "geoms", [geom]):
        if p.is_empty or not isinstance(p, Polygon):
            continue
        minx, miny, maxx, maxy = p.bounds
        x0 = int((minx + dx + ox) * PX * SS) - 2
        y0 = int((miny + dy + oy) * PX * SS) - 2
        w = int((maxx - minx) * PX * SS) + 6
        h = int((maxy - miny) * PX * SS) + 6
        tmp = Image.new("L", (w, h), 0)
        dr = ImageDraw.Draw(tmp)
        dr.polygon(px(p.exterior.coords, x0, y0), fill=255)
        for i in p.interiors:
            dr.polygon(px(i.coords, x0, y0), fill=0)
        okno = img.crop((x0, y0, x0 + w, y0 + h))
        img.paste(ImageChops.lighter(okno, tmp), (x0, y0))
    return img.resize(rozmiar, Image.LANCZOS)


def _warstwa(im, maska, rgb, alfa=1.0):
    if alfa < 1:
        maska = maska.point(lambda v: int(v * alfa))
    im.paste(Image.new("RGB", im.size, rgb), (0, 0), maska)


def _cien(im, maska, dx, dy, sigma, alfa):
    """feDropShadow: przesunięta, rozmyta czarna kopia kanału alfa pod kształtem."""
    przes = Image.new("L", maska.size, 0)
    przes.paste(maska, (round(dx * PX), round(dy * PX)))
    przes = przes.filter(ImageFilter.GaussianBlur(sigma * PX))
    _warstwa(im, przes, (0, 0, 0), alfa)


def podglad(Z, sciezka, tytul=""):
    W, H, P = Z["W"], Z["H"], Z["P"]
    tryb = P["mode"]
    cap = [tytul] if tytul else []
    cap += [("! " if t == "warn" else "i ") + m for t, m in Z["ostrz"]]
    zawijane = []
    for l in cap:
        zawijane += textwrap.wrap(l, 84, subsequent_indent="  ") or [""]
    szer, wys_sceny = round((W + 8) * PX), round((H + 14) * PX)
    wys = wys_sceny + (len(zawijane) * 24 + 20 if zawijane else 0)
    im = Image.new("RGB", (szer, wys), _TLO)
    dr = ImageDraw.Draw(im)
    for g in range(0, max(szer, wys), PX * 2):   # siatka jak tło sceny
        dr.line([(g, 0), (g, wys)], fill=_SIATKA, width=1)
        dr.line([(0, g), (szer, g)], fill=_SIATKA, width=1)
    sc = (szer, wys)
    baza_rgb = _hex(kolor(P["base"]))
    m_baza = _maska(Z["baza"], sc)
    _cien(im, m_baza, 0.6, 1.2, 1.1, 0.35)                       # filtr ds
    _warstwa(im, m_baza, baza_rgb)
    obrys = Z["baza"].buffer(0.15).difference(Z["baza"].buffer(-0.15))
    _warstwa(im, _maska(obrys, sc), _INK, 0.35)
    m_rel = _maska(Z["relief"], sc)
    if tryb == "engrave":
        ciemny = ciemniejszy(kolor(P["base"]), 0.5)
        przes = Image.new("L", sc, 0)
        przes.paste(m_rel, (0, round(0.3 * PX)))
        _warstwa(im, przes, (255, 255, 255), 0.38)               # filtr eng: jasna krawędź od dołu
        _warstwa(im, m_rel, ciemny)
    else:
        if tryb == "raised":
            _cien(im, m_rel, 0.25, 0.4, 0.25, 0.5)               # filtr sh
        _warstwa(im, m_rel, _hex(kolor(P["accent"])))
    try:
        czc = ImageFont.truetype(str(FONTY_DIR / "RussoOne-Regular.ttf"), 22)
        mala = ImageFont.truetype(str(FONTY_DIR / "RussoOne-Regular.ttf"), 17)
    except OSError:
        czc = mala = ImageFont.load_default()
    y = round((H + 4 + 7) * PX)                                  # miarka 10 mm (scaleBar)
    x = round(4 * PX)
    dr.line([(x, y), (x + 10 * PX, y)], fill=_INK, width=3)
    for xx in (x, x + 10 * PX):
        dr.line([(xx, y - round(1.2 * PX)), (xx, y + round(1.2 * PX))], fill=_INK, width=3)
    dr.text((x + 10 * PX + 12, y - 12), "10 mm", fill=_INK, font=czc)
    yy = wys_sceny + 8
    for l in zawijane:
        dr.text((12, yy), l, fill=(0x8A, 0x5A, 0x00) if l.startswith("!") else _INK, font=mala)
        yy += 24
    im.save(sciezka)
    return sciezka


# ---------------------------------------------------------------- 3MF
def model_3d(Z, przesuniecie=5.0):
    """Obiekty 3MF (mm, y do góry, narożnik w (przesuniecie, przesuniecie)) dla trybu z pozycji."""
    P, H = Z["P"], Z["H"]

    def uklad(g):
        return affinity.translate(affinity.scale(g, 1, -1, origin=(0, 0)), przesuniecie, H + przesuniecie)
    baza, rel = uklad(Z["baza"]), uklad(Z["relief"])
    t, z = BAZA_MM, RELIEF_MM
    kb, ka = P["base"], P["accent"]
    if P["mode"] == "raised":
        return {f"zeton_baza_{kb}": wyciagnij(baza, 0, t),
                f"zeton_wzor_napis_rant_{ka}": wyciagnij(rel, t, t + z)}
    if P["mode"] == "inlay":
        return {f"zeton_baza_{kb}": wyciagnij(baza, 0, t - z) + wyciagnij(baza.difference(rel), t - z, t),
                f"zeton_wpust_wzor_napis_rant_{ka}": wyciagnij(rel, t - z, t)}
    if P["mode"] == "engrave":
        return {f"zeton_grawer_{kb}": wyciagnij(baza, 0, t - z) + wyciagnij(baza.difference(rel), t - z, t)}
    sys.exit(f"Nieznany tryb '{P['mode']}' (raised, inlay, engrave).")


def _slug(s):
    s = s.lower().translate(str.maketrans("ąćęłńóśźż", "acelnoszz"))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:24] or "bez-napisu"


def uruchom(sciezka_json, katalog, tylko_podglad=False):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    pozycje = wczytaj_json(sciezka_json)
    katalog = Path(katalog)
    katalog.mkdir(parents=True, exist_ok=True)
    for P in pozycje:
        Z = zbuduj(P)
        nazwa = f"{int(P['_lp']):02d}-{P['motyw'] or 'bez-wzoru'}-{_slug(P['text'])}"
        opis = f"{P['_nazwa'] or nazwa} | {P['mode']} | baza {P['base']}" + (f", reszta {P['accent']}" if P["mode"] != "engrave" else "")
        png = podglad(Z, katalog / f"{nazwa}.png", opis)
        print(f"[{P['_lp']}] podgląd: {png}")
        for t, m in Z["ostrz"]:
            print(f"    {'UWAGA' if t == 'warn' else 'info '}: {m}")
        if tylko_podglad:
            continue
        obiekty = model_3d(Z)
        zle = sum(kontrola(b) for b in obiekty.values())
        mn, mx = granice(obiekty)
        plik = katalog / f"{nazwa}.3mf"
        zapisz_3mf(str(plik), obiekty)
        print(f"    3MF: {plik} ({mx[0]-mn[0]:.1f} x {mx[1]-mn[1]:.1f} x {mx[2]-mn[2]:.1f} mm, "
              f"obiekty: {', '.join(obiekty)}; krawędzie nieszczelne: {zle}; ilość w zamówieniu: {P['_ilosc']})")
