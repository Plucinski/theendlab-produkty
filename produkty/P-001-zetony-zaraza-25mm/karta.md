---
id: P-001
nazwa_robocza: żetony 25 mm, motyw zarazy
nazwa_sklepowa: Żetony zarazy ø25 mm, zestaw (propozycja)
status: karta
rodzina: żetony drukowane 3D ø25 mm
kategoria_sku: TOK
sku: nadawane przy /eksport
kompatybilne_z: [wh40k]
technologia: druk 3D
utworzono: 2026-12-17
---

# P-001 · Żetony 25 mm, motyw zarazy

## Pomysł (słowa Właściciela)

> zestaw tokenów 25mm dla nurgla druk 3d

## Produkt

- Nazwa sklepowa (Q-14): „Żetony zarazy ø25 mm” albo „Żetony rozkładu ø25 mm”. Bez nazwy frakcji.
- Kategoria w sklepie: najgłębsza pasująca w gałęzi `tokeny/` (do ustalenia po decyzji, do czego służą żetony).
- Tagi: `wh40k`
- Technologia: druk 3D, kolory tylko z listy konfiguratora (zielony militarny, różowy, czarny, żółty, niebieski, czerwony)
- Zawartość zestawu: 12 × „afflicted” + 4 × „enfeebled” (napisy EN) + opcjonalnie pudełko 4 × 4
- Warianty: kolorystyka i liczba sztuk (np. 5 / 10)

## Parametry

| Parametr | Wartość | Źródło |
| --- | --- | --- |
| Średnica | 25 mm | Właściciel |
| Grubość | do ustalenia (propozycja 3 mm) |  |
| Liczba sztuk | do ustalenia |  |
| Motyw | zaraza, rozkład: muchy, bąble, rdza, kapiący szlam | interpretacja, do potwierdzenia |

## Źródła i inspiracje

- `stare projekty/druki 3d/6 tokenow coustodes 25mm.3mf`: istniejący żeton 25 mm do druku, punkt wyjścia dla geometrii (bez motywu: nazwa i symbol tamtej frakcji odpadają)
- `stare projekty/druki 3d/pojemnik na tokeny 25mm i przykrywka.3mf`: pojemnik pasujący do żetonów 25 mm, możliwy dodatek do zestawu

## Ryzyka

- **Znaki towarowe:** żadnego symbolu trzech kół ani innych znaków tej frakcji. Motyw musi być generyczny (zaraza, rozkład), inaczej produkt nie może trafić do sklepu.
- Kolory: zgniła zieleń i brąz, które pasowałyby do motywu, nie są dziś na liście konfiguratora. Zielony militarny jest najbliższy; inny filament wymaga decyzji Właściciela.

## Pliki

| Plik | Stan |
| --- | --- |
| produkcja/model-zetony.3mf | 16 żetonów (12 + 4), do sprawdzenia w Bambu Studio; dwa obiekty: tarcza czarna, napis zielony |
| pudełko 4 × 4 | czeka na luz pasowania (`zetony.py --pudelko`) |
| wizualizacja/ | brak |
| zdjecia/ | brak |
| opis.md | brak |

## Cena (robocza, ze wzoru)

Typ z `cennik.json`: `token_zestaw_10` albo `token_zestaw_5` (druk 3D), zależnie od zawartości. Obliczenie po ustaleniu liczby sztuk.

## Czeka na Ciebie

0. Otwórz `produkcja/model-zetony.3mf` w Bambu Studio i oceń czytelność napisów: litery mają tylko ok. 2,4–2,6 mm wysokości, kreska ok. 0,5 mm (limit szerokości żetonu ø25). Jeśli za drobne, propozycja: skrócić napisy do „AFFL.”/„ENFE.” albo pogrubić literę kosztem odstępów.
0b. Luz pasowania pudełka: potrzebuję go z wydruku próbnego (brak w `kalibracja.json`). Propozycja: wydrukuj pudełko z `--luz 0.3` jako próbę i napisz, czy żetony wchodzą.
1. Zapięcie pudełka: wsuwana pokrywa jak w P-003 czy zatrzask? Propozycja: wsuwana pokrywa (jedna rodzina pudełek).
2. Napisy na żetonach po angielsku: „AFFLICTED” i „ENFEEBLED”. To zwykłe słowa, więc mogą zostać (jak stany w P-003), ale nie dodajemy żadnych symboli frakcji. Zgoda?
3. Które żetony który kolor? Propozycja: żeton czarny, napis i obrzeże zielone militarne; odwrócony wariant do wyboru przez klienta.

## Decyzje

- 2026-12-17: zestaw to 12 żetonów „afflicted” + 4 „enfeebled” = 16 sztuk, z napisem.
- 2026-12-17: pudełko z zapięciem w tym samym stylu, 4 kolumny po 4 żetony (16 miejsc, pasuje do zestawu).
- 2026-12-17: kolory: czarny i zielony militarny (oba z konfiguratora).
- 2026-12-17: reszta jak w propozycjach: dwukolorowy druk na X2D, wariant „z pojemnikiem”, bez nowych kolorów filamentu.
- Uwaga Q-14: nazwa frakcji z notatki Właściciela nie trafia do nazwy, opisu ani plików. Nazwa sklepowa: „Żetony zarazy ø25 mm, zestaw 16 szt.”

## Historia

- 2026-12-17: karta założona (pilot fazy 1).
- 2026-12-17: skopiowano do `zrodla/`: `zeton-25mm-stary.3mf`, `pojemnik-25mm-stary.3mf`.
