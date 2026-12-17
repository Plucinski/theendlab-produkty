---
id: P-003
nazwa_robocza: zestaw znaczników stanów w zamykanym pudełku
nazwa_sklepowa: Znaczniki stanów jednostek w zamykanym pudełku (propozycja)
status: karta
rodzina: żetony drukowane 3D ø25 mm (znaczniki + pudełka)
kategoria_sku: TOK
sku: nadawane przy /eksport
kompatybilne_z: [me-sbg]
technologia: druk 3D, 2 kolory do wyboru przez klienta
utworzono: 2026-12-17
---

# P-003 · Zestaw znaczników stanów w zamykanym pudełku

## Pomysł (słowa Właściciela)

> zestaw tokenów od me sbg w zamykanym pudełku, znaczniki używane do gry np prone, 1/2 ruchu, stal w miejscu, nie zdał męstwa, cel czasu

## Produkt

- Nazwa sklepowa (Q-14): „Znaczniki stanów jednostek w zamykanym pudełku”. Nazwy stanów są ogólnymi słowami z gier, nie nazwami własnymi, więc mogą zostać.
- Kategoria w sklepie: `tokeny/tokeny-statusow-i-aktywacji` (istnieje w drzewie)
- Tagi: `me-sbg`
- Technologia: druk 3D, 2 kolory z konfiguratora wybierane przez klienta
- Zawartość zestawu: 5 rodzajów × 6 szt. (30) + pudełko z wsuwaną pokrywą
- Warianty: dowolna para kolorów z konfiguratora

## Parametry

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Rodzaje znaczników | leżący, połowa ruchu, stał w miejscu, nie zdał testu męstwa, „cel czaru” | Właściciel |
| Liczba sztuk każdego rodzaju | 6 (razem 30) | Właściciel |
| Średnica znacznika | 25 mm (propozycja, nie zakwestionowana) |  |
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

1. Pudełko też drukowane 3D (skoro znaczniki są)? Propozycja: tak, wsuwana pokrywa, w tych samych dwóch kolorach.
2. Cena: brak typu w cenniku dla zestawu druk 3D + pudełko. Propozycja: liczymy po pierwszym wydruku z czasu z Bambu Studio.

## Decyzje

- 2026-12-17: piąty rodzaj to „cel czaru” (nie „cel czasu”: poprzednia interpretacja odpada).
- 2026-12-17: po 6 sztuk każdego z 5 rodzajów, razem 30.
- 2026-12-17: **technologia zmieniona na druk 3D** w 2 kolorach wybieranych przez klienta (z listy konfiguratora). Odpada HDF/grawer. Rodzina przechodzi na „żetony ø25 mm (druk 3D)” i może użyć tego samego generatora co P-001.
- 2026-12-17: oznaczenia: piktogram + krótki napis EN.
- 2026-12-17: zamknięcie: wsuwana pokrywa.

## Historia

- 2026-12-17: karta założona (pilot fazy 1).
- 2026-12-17: skopiowano do `zrodla/pudelko-z-klapa/`: DXF pudełka z klapą.
