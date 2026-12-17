---
name: paczka
description: Przesuwa kilka produktów z kolejki o jeden krok do przodu, robiąc wszystko, co da się zrobić bez Właściciela. Użyj na koniec dnia albo gdy Właściciel mówi "zrób paczkę".
argument-hint: [liczba produktów, domyślnie 3]
---

Liczba produktów: $ARGUMENTS (jeśli pusto, 3).

1. Przeczytaj `kolejka.md`. Wybierz produkty w toku, które NIE czekają na odpowiedź Właściciela, w kolejności priorytetu z kolejki.
2. Dla każdego zrób następny krok według statusu:
   - `karta` → przygotuj pliki produkcyjne, o ile są wszystkie parametry (inaczej dopisz pytanie i przejdź dalej);
   - `projekt` → wizualizacja lub szkic opisu, jeśli projekt jest już zaakceptowany;
   - `zdjęcie` → obróbka zdjęć z `zdjecia/surowe/`, jeśli są;
   - `treści` → przygotowanie do eksportu (bez nadawania SKU).
3. Nigdy nie przesuwaj produktu przez bramkę, która wymaga zgody Właściciela (`projekt → prototyp`, `treści → paczka`). Zamiast tego dopisz w karcie „Czeka na Ciebie: zatwierdzenie …”.
4. Każdą zmianę zapisz w karcie (sekcja „Historia”, z datą) i zaktualizuj `kolejka.md`.
5. Jeden commit na produkt: `P-NNN: <co zrobione>`.
6. Gdy czegoś nie da się zrobić bez narzędzia, którego jeszcze nie ma w `narzedzia/`, nie improwizuj ręcznie. Zapisz to jako zadanie i powiedz o tym.

Na koniec krótkie podsumowanie: co przesunięte, co zablokowane i dlaczego, sekcja „Czeka na Ciebie”.
