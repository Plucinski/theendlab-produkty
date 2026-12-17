---
id: P-002
nazwa_robocza: domek pasujący do murów miasta-twierdzy
nazwa_sklepowa: Kamienny dom miejski do miasta-twierdzy, zestaw HDF do złożenia (propozycja)
status: karta
rodzina: miasto-twierdza (mury, brama, wieże, domy)
kategoria_sku: MAK
sku: nadawane przy /eksport
kompatybilne_z: [me-sbg]
technologia: HDF 3 mm, cięcie laserowe
utworzono: 2026-12-17
---

# P-002 · Domek pasujący do murów miasta-twierdzy

## Pomysł (słowa Właściciela)

> nowy domek do me sbg pasujacy do murów i domku minas tririth z projektów starych, projekt i wycinanaie z surowego hdf do samodzielnego złożenia i obrobienia materiałami

## Produkt

- Nazwa sklepowa (Q-14): generyczna, np. „Kamienny dom miejski, zestaw HDF do złożenia”. Słowa „Minas Tirith” nie mogą się pojawić nigdzie poza naszymi notatkami.
- Kategoria w sklepie: `makiety/…` (np. „Budynki” jako nowa podkategoria do założenia)
- Tagi: `me-sbg`
- Technologia: HDF 3 mm, cięcie laserowe, surowy, do samodzielnego złożenia i wykończenia (malowanie, faktura)
- Zawartość zestawu: wycięte arkusze + instrukcja składania
- Warianty: do ustalenia (np. 1 i 2 kondygnacje)

## Parametry

Wymiary systemu murów odczytane z plików DXF w `stare projekty/ploter co2/MT/` (mm):

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Wysokość muru | 180 | `Mur 12,5 cm/pliki/bok.dxf`, `a Mur 25 cm/bok.dxf` |
| Grubość muru (głębokość) | 80 | `bok.dxf`, `gora dol.dxf` |
| Moduł długości muru | 125 i 250 | `tyl przod.dxf`, `foront.dxf` |
| Wysokość blanków | ok. 75 | `blanki przod.dxf` |
| Wieża: rzut i wysokość | ok. 86 × 94, bok 265 | `MT/wieza/*.dxf` |
| Grubość HDF | 3 (nominalnie) | `kalibracja.json` |

Wniosek: domek powinien trzymać siatkę 125 mm i wysokości zgodne z murem (np. okap na 180 mm), żeby stał w linii z murami.

## Źródła i inspiracje

- `stare projekty/ploter co2/MT/`: Twój system murów, bramy i wież (DXF + CorelDRAW). Własny projekt, można z niego korzystać.
- `stare projekty/ploter co2/MT/MT plan.cdr`, `osgiliat.cdr`: plany w CorelDRAW, dla mnie nieczytelne bez eksportu.
- `stare projekty/ploter co2/MT/PDFy od zoltana/`: **cudzy szablon, nie używamy** (najwyżej do inspiracji).

## Ryzyka

- Znaki towarowe: nazwa i opis bez nazw miejsc z uniwersum, styl architektury może być inspirowany, ale nie kopiujemy cudzych projektów.
- Nie widzę jeszcze „domku” w starych plikach: są mury, brama, wieże i łuki. Jeśli istnieje, jest pewnie w pliku CDR.

## Pliki

| Plik | Stan |
| --- | --- |
| produkcja/laser.svg | brak, po decyzjach poniżej |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: `teren_duzy` (HDF) albo `teren_sredni`, zależnie od wielkości. Docelowo wycena z długości cięcia (faza 2).

## Czeka na Ciebie

1. Wyeksportuj do SVG albo DXF istniejący „domek” (jeśli jest) i `MT plan.cdr`, wrzuć do `skrzynka/`. Propozycja: eksport w skali 1:1, w mm.
2. Ile kondygnacji? Propozycja: parter + piętro, wysokość ścian do okapu 180 mm jak mur.
3. Dach: płaski z blankami (jak mury) czy dwuspadowy? Propozycja: płaski z blankami, zdejmowany, żeby wstawić figurki do środka.
4. Rzut: 125 × 125 mm czy 125 × 250 mm? Propozycja: 125 × 125 (jeden moduł muru).
5. Drzwi i okna: otwierane czy tylko wycięte otwory? Propozycja: wycięte otwory + osobne drzwi z grawerem desek do przyklejenia.

## Decyzje

- 

## Historia

- 2026-12-17: karta założona (pilot fazy 1); wymiary systemu murów odczytane z DXF.
- 2026-12-17: skopiowano do `zrodla/mury-dxf/`: DXF muru 12,5 cm i 25 cm (wzorzec wymiarów).
