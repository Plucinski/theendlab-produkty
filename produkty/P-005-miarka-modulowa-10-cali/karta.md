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
| produkcja/model.3mf | brak, generator miarek w fazie 2 |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: brak dokładnego typu („miarka_zestaw” to 3–4 miarki). Propozycja: nowy typ „miarka_przegubowa” w cenniku po pierwszym wydruku (prawdziwy czas druku z Bambu Studio).

## Czeka na Ciebie

1. Zgina się tylko płasko po stole (na boki) czy też w górę i w dół? Propozycja: tylko na boki, płasko.
2. Jak oznaczyć połączenia: nacięcie, wypukły ząbek czy kontrastowy kolor modułów? Propozycja: moduły na przemian w dwóch kolorach + mały ząbek na osi.
3. Szerokość i grubość? Propozycja: 12 × 4 mm.
4. Czy chcesz blokadę kąta (żeby miarka trzymała kształt)? Propozycja: lekki opór zawiasu zamiast blokady.

## Decyzje

- 

## Historia

- 2026-12-17: karta założona (pilot fazy 1).
- 2026-12-17: skopiowano do `zrodla/`: `miarka-calowa-stara.3mf`.
