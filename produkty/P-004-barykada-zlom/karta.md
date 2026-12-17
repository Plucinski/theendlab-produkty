---
id: P-004
nazwa_robocza: mała barykada ze złomu (zielonoskórzy)
nazwa_sklepowa: Mała barykada ze złomu, HDF z nadrukiem (propozycja)
status: karta
rodzina: złomowisko (teren z blach, złomu i rdzy)
kategoria_sku: MAK
sku: nadawane przy /eksport
kompatybilne_z: [wh40k]
technologia: HDF 3 mm, cięcie laserowe + druk UV
utworzono: 2026-12-17
---

# P-004 · Mała barykada ze złomu

## Pomysł (słowa Właściciela)

> mała barykada orków do wh40k, pilotazowy projekt hdf + druk uv

## Produkt

- Nazwa sklepowa (Q-14): „Mała barykada ze złomu”. Słowo „orkowie” jako nazwa frakcji tej gry odpada, styl „prowizorka ze złomu” zostaje.
- Kategoria w sklepie: `makiety/teren-i-bariery`
- Tagi: `wh40k`
- Technologia: HDF 3 mm, cięcie laserowe + druk UV (faktura blachy, rdzy, nitów)
- Zawartość zestawu: 2 segmenty po ok. 100 mm, wys. ok. 40 mm, nadruk dwustronny
- Warianty: do ustalenia

## Rola w planie

**Pilot całego łańcucha laser + UV.** Na tym produkcie sprawdzimy: wspólny arkusz 290 × 410, kolejność druk/cięcie (A/B), spad nadruku, fakturę UV i rendery. Pierwszy produkt rodziny „złomowisko”, więc tekstury z niego posłużą kolejnym produktom.

Kolejność: konstrukcja i prototyp z surowego HDF w fazie 2, nadruk w fazie 3 (gdy drukarka UV stoi na biurku).

## Parametry

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Skala | figurki 28–32 mm |  |
| Długość segmentu | do ustalenia (propozycja ok. 100 mm) |  |
| Wysokość | do ustalenia (propozycja ok. 40 mm, osłona dla piechoty) |  |
| Konstrukcja | 2–3 warstwy HDF + podstawka, łączenie na wpusty |  |
| Nadruk | rdza, blacha falista, nity, pasy ostrzegawcze; bez glifów i symboli frakcji |  |

## Ryzyka

- **Znaki towarowe:** żadnych glifów, czaszek ani symboli tej frakcji z gry. Styl tylko ogólny: złom, rdza, prowizorka.
- Pierwszy produkt z UV: kolejność druk/cięcie i ustawienia tuszu na HDF są jeszcze nieznane (`kalibracja.json`).

## Pliki

| Plik | Stan |
| --- | --- |
| produkcja/laser.svg | brak, faza 2 |
| produkcja/uv-kolor.png, uv-faktura.png | brak, faza 3 |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: `teren_maly` (HDF). Cennik nie ma jeszcze stawki za druk UV w tym typie (jest stawka `uv` za minutę), więc minuty UV dopiszemy po kalibracji.

## Czeka na Ciebie

1. Szkic (`skrzynka/p-004.jpeg`) zawiera flagę i tablicę z czaszką w stylu frakcji z gry. Tych elementów nie robimy (Q-14). Zostają: blachy faliste, dwuteowniki i belki, beczki, worki z piaskiem, koło, rury, siatka, drut, skrzynia. Które 4–5 motywów na pierwszy prototyp? Propozycja: blacha falista, dwuteownik, beczka, worki z piaskiem.

## Decyzje

- 2026-12-17: szkic dodany (`skrzynka/p-004.jpeg`): 2 moduły po 10 cm (razem 20 cm), wysokość ok. 4 cm, głębokość ok. 3 cm, podstawka HDF, figurka ok. 3 cm dla skali.
- 2026-12-17: 2 segmenty po ok. 100 mm.
- 2026-12-17: wysokość osłony ok. 40 mm.
- 2026-12-17: **nadruk dwustronny** (zmiana względem propozycji). Skutek: druk UV na obu stronach każdej części, czyli dwa przejścia na arkusz (obrót HDF, dokładne bazowanie). Zapisać w `kalibracja.json` kolejność druk/cięcie po teście.

## Historia

- 2026-12-17: karta założona (pilot fazy 1, pilot łańcucha laser + UV).
