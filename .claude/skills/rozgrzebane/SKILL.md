---
name: rozgrzebane
description: Porządkuje stare, nieskończone projekty Właściciela partiami po 5 - każdy kończymy (do kolejki) albo świadomie zamykamy. Użyj, gdy Właściciel chce przejrzeć stare projekty.
argument-hint: [grupa z inwentarza, np. "boxy", albo puste = następna partia]
---

Grupa: $ARGUMENTS

1. Przeczytaj `inwentarz-starych-projektow.md`. Weź następne 5 pozycji bez decyzji (albo pozycje ze wskazanej grupy).
2. Dla każdej pokaż w 2–3 linijkach: co to jest, w jakim jest stanie (jakie pliki, czy są DXF/SVG, czy tylko CorelDRAW), ryzyko (znaki towarowe, cudzy projekt), Twoja rekomendacja: **kończymy** / **zamykamy** / **do inspiracji**.
3. Poczekaj na decyzję Właściciela. Nie decyduj sam.
4. Po decyzji:
   - kończymy → `/nowy-produkt` ze statusem `pomysł` (albo `karta`, jeśli jest miejsce w limicie), z kopią plików do `zrodla/`;
   - zamykamy → wpis w inwentarzu „zamknięte, powód, data”;
   - do inspiracji → wpis w inwentarzu.
5. Nigdy nie przenoś, nie zmieniaj i nie kasuj plików w `stare projekty/`.
6. Pliki CorelDRAW (`.cdr`) są dla Ciebie nieczytelne. Jeśli do decyzji potrzebny jest podgląd, poproś Właściciela o eksport do SVG lub PDF do `skrzynka/`.
7. Commit: `porządki: stare projekty, partia N`.
