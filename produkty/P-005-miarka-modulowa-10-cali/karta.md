---
id: P-005
nazwa_robocza: miarka modułowa 10 cali „wąż”
nazwa_sklepowa: Miarka przegubowa 10 cali, druk 3D (propozycja)
status: karta
rodzina: miarki drukowane 3D
kategoria_sku: MIA
sku: nadawane przy /eksport
kompatybilne_z: [wh40k, me-sbg]
technologia: druk 3D
utworzono: 2026-12-17
---

# P-005 · Miarka modułowa 10 cali „wąż”

## Pomysł (słowa Właściciela)

> miarka modułowa 10 cali, kazdy modół ma odcinek 1cala i miarka jest jak waż z brzeguami na łączeniu modulów, druk 3d

## Produkt

- Nazwa sklepowa (Q-14): „Miarka przegubowa 10 cali”
- Kategoria w sklepie: `miarki/miarki-zasiegu`
- Tagi: `wh40k`, `me-sbg` (obie gry mierzą w calach; do potwierdzenia)
- Technologia: druk 3D
- Zawartość zestawu: 1 miarka, 10 modułów po 1 cal
- Warianty: kolorystyka (np. moduły na przemian w dwóch kolorach z listy konfiguratora)

## Parametry

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Długość całkowita | 10 cali = 254 mm | Właściciel |
| Moduł | 1 cal = 25,4 mm | Właściciel |
| Znacznik | na każdym połączeniu modułów | Właściciel |
| Szerokość / grubość | do ustalenia (propozycja 12 × 4 mm) |  |
| Przegub | do ustalenia (propozycja: zawias drukowany w jednym kawałku, print-in-place) |  |

**Kluczowy warunek dokładności:** odległość między osiami sąsiednich przegubów musi wynosić dokładnie 25,4 mm. Wtedy miarka mierzy poprawnie także zgięta. Luz zawiasu trafi do `kalibracja.json` po pierwszym wydruku.

## Źródła i inspiracje

- `stare projekty/druki 3d/miarka_calowa_logo_BAMBU.3mf`: Twoja wcześniejsza miarka calowa do druku (punkt wyjścia: profil, podziałka)

## Ryzyka

- Zawias drukowany w całości potrzebuje sprawdzonego luzu: za mały się zgrzewa, za duży rozjeżdża podziałkę.
- Logo producenta drukarki w starym pliku: nie może trafić na produkt.

## Pliki

| Plik | Stan |
| --- | --- |
| produkcja/miarka-proba-luzu.3mf | paski próbne 3 moduły, luz 0,2 / 0,3 / 0,4 / 0,5 mm (do wydruku i oceny) |
| produkcja/model.3mf | brak: czeka na zmierzony luz (generator `narzedzia/miarki.py` gotowy) |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: brak dokładnego typu („miarka_zestaw” to 3–4 miarki). Propozycja: nowy typ „miarka_przegubowa” w cenniku po pierwszym wydruku (prawdziwy czas druku z Bambu Studio).

## Czeka na Ciebie

1. Wydrukuj `produkcja/miarka-proba-luzu.3mf` (4 paski po 3 moduły, każdy z innym luzem) i napisz, który zawias chodzi lekko, a się nie rozjeżdża. Propozycja: zacznij od 0,3 mm. Kolory dowolne, pliki mają dwa obiekty (A i B): przypisz im dwa filamenty.
2. Rozmiar stołu X2D i P2S: miarka ma 266 mm (254 + po 6 mm na końcach), więc na stole 256 × 256 mm musi leżeć po przekątnej (`--obrot 45`) albo ją dzielimy na dwie połówki po 5 cali. Podaj wymiary stołu. Propozycja: po przekątnej, jeśli się mieści.

## Decyzje

- 2026-12-17: zgina się tylko na boki, płasko po stole.
- 2026-12-17: połączenia oznaczone: moduły na przemian w dwóch kolorach + mały ząbek na osi.
- 2026-12-17: szerokość 12 mm, grubość 4 mm.
- 2026-12-17: bez blokady kąta, lekki opór zawiasu.

## Historia

- 2026-12-17: karta założona (pilot fazy 1).
- 2026-12-17: skopiowano do `zrodla/`: `miarka-calowa-stara.3mf`.
