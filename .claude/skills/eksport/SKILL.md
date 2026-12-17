---
name: eksport
description: Przygotowuje paczkę dla sklepu - plik CSV dla ekranu Import / Eksport CSV i zdjęcia nazwane po SKU - dla produktów zatwierdzonych przez Właściciela. Użyj tylko na wyraźną prośbę Właściciela.
disable-model-invocation: true
argument-hint: [lista P-NNN albo puste = wszystkie w statusie treści z akceptacją]
---

Produkty do eksportu: $ARGUMENTS

1. Weź tylko produkty w statusie `treści`, przy których karta ma zapis „Akceptacja do eksportu: tak” z datą. Pozostałe pomiń i wymień.
2. Zajęte SKU: poproś Właściciela o świeży eksport CSV ze sklepu (Produkty → Import / Eksport CSV → eksport) wrzucony do `skrzynka/`. Bez niego nie nadawaj SKU.
3. Nadaj SKU według `docs/KATALOG.md` w repo sklepu (kolejny wolny `PPPP` w kodzie kategorii, warianty od `001`). Zapisz SKU w karcie.
4. Zbuduj CSV według mapy kolumn z `docs/KATALOG-GENERATOR.md`: separator `;`, UTF-8 z BOM, `status` = `draft`, ceny PLN i EUR ze wzoru, kurs EUR z `tools/katalog/config/ustawienia.json`.
5. Sprawdź tekst według reguł importera (SR-23 w `docs/IMPORT-CSV.md`). Kategorie i tagi muszą istnieć w sklepie. Jeśli potrzebna jest nowa kategoria albo tag, wypisz je jako zadanie dla Właściciela, zanim cokolwiek zaimportuje.
6. Skopiuj zdjęcia jako `KAT-PPPP-WWW.webp` (i `KAT-PPPP.webp` dla zdjęcia ogólnego) do `eksport/RRRR-MM-DD/zdjecia/`. Wersje na białe tło do `eksport/RRRR-MM-DD/marketplace/`.
7. Uruchom subagenta `kontroler` na całej paczce. Przy wyniku „DO POPRAWY” popraw i powtórz.
8. Zapisz `eksport/RRRR-MM-DD/INSTRUKCJA.md`: kolejne kroki importu (najpierw „Sprawdź plik”, czyli dry-run, potem „Importuj”, potem „Zdjęcia po SKU” w trybie właściwym dla zdjęć) i listę nowych kategorii lub tagów do założenia.
9. Status produktów → `paczka`. Commit: `eksport RRRR-MM-DD: N produktów`.
