---
name: nowy-produkt
description: Zakłada kartę nowego produktu z opisu Właściciela albo z plików wrzuconych do skrzynka/. Użyj, gdy Właściciel podaje nowy pomysł na produkt.
argument-hint: [opis pomysłu lub nazwa pliku w skrzynce]
---

Załóż kartę produktu dla: $ARGUMENTS

1. Przeczytaj `kolejka.md`. Policz produkty w toku (statusy od `karta` do `paczka`). Jeśli jest ich już 10, załóż kartę ze statusem `pomysł`, dopisz ją do sekcji „Pomysły” i powiedz to Właścicielowi wprost.
2. Nadaj kolejny identyfikator `P-NNN` (najwyższy numer w `produkty/` plus 1). Nazwa folderu: `P-NNN-krotka-nazwa` (małe litery, bez polskich znaków, myślniki).
3. Utwórz `produkty/P-NNN-.../` z podfolderami `zrodla/`, `produkcja/`, `wizualizacja/`, `zdjecia/` i plikiem `karta.md` według `szablony/karta.md`.
4. Pliki ze `skrzynka/`, których dotyczy pomysł, przenieś do `zrodla/`. Pliki ze `stare projekty/` tylko kopiuj.
5. Wypełnij kartę:
   - słowa Właściciela dosłownie, w sekcji „Pomysł”;
   - propozycja nazwy sklepowej zgodnej z zasadą Q-14 (generyczna, bez nazw z uniwersów gier);
   - kod kategorii SKU (`TOK`, `MIA`, `MAK`, `ORG` albo nowy kod z uzasadnieniem), tagi systemów, technologia słowami konfiguratora sklepu („HDF 3 mm, grawer laserowy”, „druk 3D”, „druk UV”), rodzina produktu;
   - znane parametry z jednostkami; brakujące jako puste pola;
   - ryzyka (znaki towarowe, techniczne).
6. Wpisz najwyżej 5 pytań w „Czeka na Ciebie”. Każde z proponowaną odpowiedzią domyślną, żeby Właściciel mógł odpisać „ok”.
7. Dopisz produkt do `kolejka.md` (tabela „W toku” albo „Pomysły”).
8. Zrób commit: `nowy produkt P-NNN: <nazwa>`.

Na koniec napisz w 3–5 linijkach, co założyłeś, i pokaż pytania.
