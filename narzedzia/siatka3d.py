"""Wspólne narzędzia do modeli 3D: wyciąganie kształtów 2D w bryły i zapis 3MF.

Każda bryła to wyciągnięty kształt 2D (shapely) między dwiema wysokościami Z.
Zapis 3MF: jeden obiekt na kolor (nazwany), jednostki w mm, bez specyficznych
dla Bambu Studio ustawień (kolory przypisujesz obiektom w programie).
"""
from __future__ import annotations

import zipfile
from collections import Counter

import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import MultiPolygon, Polygon
from shapely.geometry.polygon import orient


def _polygony(ksztalt):
    if ksztalt.is_empty:
        return []
    if isinstance(ksztalt, Polygon):
        return [ksztalt]
    if isinstance(ksztalt, MultiPolygon) or hasattr(ksztalt, "geoms"):
        wynik = []
        for g in ksztalt.geoms:
            wynik += _polygony(g)
        return wynik
    return []


def wyciagnij(ksztalt, z0: float, z1: float):
    """Zwraca listę brył (wierzchołki Nx3, trójkąty Mx3) dla kształtu 2D między z0 i z1."""
    bryly = []
    for p in _polygony(ksztalt.buffer(0)):
        if p.area < 1e-6:
            continue
        p = orient(p.simplify(1e-7), 1.0)  # bez współliniowych punktów ; zewn. CCW, otwory CW
        kontury = [np.array(p.exterior.coords)[:-1]] + [np.array(r.coords)[:-1] for r in p.interiors]
        punkty = np.vstack(kontury)
        # triangulacja Delaunaya z ograniczeniami (GEOS): nie dodaje punktów i dobrze radzi sobie z otworami
        indeks = {(round(x, 9), round(y, 9)): i for i, (x, y) in enumerate(punkty)}
        tri = []
        for t in shapely.constrained_delaunay_triangles(p).geoms:
            ids = [indeks[(round(x, 9), round(y, 9))] for x, y in list(t.exterior.coords)[:3]]
            ax, ay = punkty[ids[0]]; bx, by = punkty[ids[1]]; cx, cy = punkty[ids[2]]
            if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) < 0:
                ids = [ids[0], ids[2], ids[1]]
            tri.append(ids)
        tri = np.array(tri, dtype=np.int64).reshape(-1, 3)
        n = len(punkty)
        wierz = np.vstack([np.c_[punkty, np.full(n, z0)], np.c_[punkty, np.full(n, z1)]])
        trojkaty = [(a, c, b) for a, b, c in tri]            # dół, normalna w dół
        trojkaty += [(a + n, b + n, c + n) for a, b, c in tri]  # góra
        uzyte = set(tri.ravel().tolist())  # ściany boczne tylko po użytych punktach (bez T-złączy)
        start = 0
        for k in kontury:
            m = len(k)
            idx = [start + i for i in range(m) if (start + i) in uzyte]
            for j in range(len(idx)):
                a, b = idx[j], idx[(j + 1) % len(idx)]
                trojkaty += [(a, b, b + n), (a, b + n, a + n)]
            start += m
        bryly.append((wierz, np.array(trojkaty, dtype=np.int64)))
    return bryly


def kontrola(bryly):
    """Sprawdza, czy każda bryła jest szczelna (każda krawędź w dokładnie dwóch trójkątach)."""
    problemy = 0
    for wierz, tri in bryly:
        # sklej wierzchołki o tych samych współrzędnych
        klucze = {}
        mapa = []
        for v in np.round(wierz, 6):
            mapa.append(klucze.setdefault(tuple(v), len(klucze)))
        mapa = np.array(mapa)
        kr = Counter()
        for t in mapa[tri]:
            for i in range(3):
                a, b = int(t[i]), int(t[(i + 1) % 3])
                kr[(a, b)] += 1
        for (a, b), ile in kr.items():
            if ile != 1 or kr.get((b, a), 0) != 1:
                problemy += 1
    return problemy


def przesun_obroc(ksztalt, dx=0.0, dy=0.0, kat=0.0, srodek=(0.0, 0.0)):
    if kat:
        ksztalt = affinity.rotate(ksztalt, kat, origin=srodek)
    return affinity.translate(ksztalt, dx, dy)


def zapisz_3mf(sciezka, obiekty: dict[str, list]):
    """obiekty: {nazwa: [(wierzchołki, trójkąty), ...]}. Zapis do 3MF (mm)."""
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<model unit="millimeter" xml:lang="pl-PL" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
           ' <resources>']
    for idx, (nazwa, bryly) in enumerate(obiekty.items(), start=1):
        xml.append(f'  <object id="{idx}" type="model" name="{nazwa}"><mesh><vertices>')
        przesuniecie = 0
        trojkaty = []
        for wierz, tri in bryly:
            for v in wierz:
                xml.append(f'   <vertex x="{v[0]:.4f}" y="{v[1]:.4f}" z="{v[2]:.4f}"/>')
            trojkaty += [(a + przesuniecie, b + przesuniecie, c + przesuniecie) for a, b, c in tri]
            przesuniecie += len(wierz)
        xml.append('  </vertices><triangles>')
        xml += [f'   <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in trojkaty]
        xml.append('  </triangles></mesh></object>')
    xml.append(' </resources><build>')
    xml += [f'  <item objectid="{i}"/>' for i in range(1, len(obiekty) + 1)]
    xml.append(' </build></model>')
    typy = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(sciezka, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", typy)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", "\n".join(xml))


def granice(obiekty: dict[str, list]):
    wszystkie = np.vstack([w for b in obiekty.values() for w, _ in b])
    return wszystkie.min(axis=0), wszystkie.max(axis=0)
