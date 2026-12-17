---
id: P-003
nazwa_robocza: zestaw znaczników stanów w zamykanym pudełku
nazwa_sklepowa: Znaczniki stanów jednostek w zamykanym pudełku (propozycja)
status: karta
rodzina: znaczniki + pudełka
kategoria_sku: TOK
sku: nadawane przy /eksport
kompatybilne_z: [me-sbg]
technologia: "do ustalenia (propozycja: HDF 3 mm, grawer laserowy)"
utworzono: 2026-12-17
---

# P-003 · Zestaw znaczników stanów w zamykanym pudełku

## Pomysł (słowa Właściciela)

> zestaw tokenów od me sbg w zamykanym pudełku, znaczniki używane do gry np prone, 1/2 ruchu, stal w miejscu, nie zdał męstwa, cel czasu

## Produkt

- Nazwa sklepowa (Q-14): „Znaczniki stanów jednostek w zamykanym pudełku”. Nazwy stanów są ogólnymi słowami z gier, nie nazwami własnymi, więc mogą zostać.
- Kategoria w sklepie: `tokeny/tokeny-statusow-i-aktywacji` (istnieje w drzewie)
- Tagi: `me-sbg`
- Technologia: do ustalenia
- Zawartość zestawu: znaczniki kilku rodzajów + pudełko z pokrywką
- Warianty: kolor HDF (surowy, biały, czarny)

## Parametry

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Rodzaje znaczników | leżący, połowa ruchu, stał w miejscu, nie zdał testu męstwa, „cel czasu” (do wyjaśnienia) | Właściciel |
| Liczba sztuk każdego rodzaju | do ustalenia |  |
| Średnica znacznika | do ustalenia (propozycja 25 mm) |  |
| Pudełko | zamykane, wymiary z rozkładu znaczników |  |

## Źródła i inspiracje

- `stare projekty/ploter co2/projekty moje rozne/boxy/box otwierani gorne/`: Twoje pudełko z klapą (DXF), możliwa baza konstrukcji
- `stare projekty/ploter co2/projekty moje rozne/boxy/pudełko 30 x 20 x (5,6 + 2)/`: pudełko na magnesy (tylko CDR)
- `stare projekty/ploter co2/projekty moje rozne/lotr dodatki/kółka znaczniki.cdr`: wcześniejsze znaczniki (CDR)
- `stare projekty/druki 3d/pojemnik na tokeny 25mm i przykrywka.3mf`: alternatywa w druku 3D

## Ryzyka

- Napisy po polsku zawężą sprzedaż za granicą; same piktogramy są uniwersalne, ale muszą być czytelne.
- Pudełko z magnesami podnosi koszt i czas składania.

## Pliki

| Plik | Stan |
| --- | --- |
| produkcja/laser.svg | brak |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: brak typu „zestaw znaczników + pudełko”. Propozycja: suma `token_zestaw_20` (HDF) i `organizer_maly` (HDF) albo nowy typ w cenniku (decyzja w repo sklepu).

## Czeka na Ciebie

1. Co oznacza „cel czasu”? Propozycja: znacznik celu misji z licznikiem tur. Popraw, jeśli to coś innego.
2. Ile sztuk każdego rodzaju? Propozycja: po 6 (razem 30).
3. Technologia znaczników: HDF z grawerem, nadruk UV czy druk 3D? Propozycja: HDF 3 mm z grawerem teraz, wersja UV później.
4. Oznaczenia: piktogram, napis PL, napis EN czy piktogram + krótki napis EN? Propozycja: piktogram + krótki napis EN.
5. Zamknięcie pudełka: wsuwana pokrywa, klapa na zawiasie czy magnesy? Propozycja: wsuwana pokrywa (bez magnesów, najtańsza w składaniu).

## Decyzje

- 

## Historia

- 2026-12-17: karta założona (pilot fazy 1).
- 2026-12-17: skopiowano do `zrodla/pudelko-z-klapa/`: DXF pudełka z klapą.
