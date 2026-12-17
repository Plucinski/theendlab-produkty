# Warsztat produktowy The End Lab: instrukcja dla Ciebie

To jest Twój warsztat: tu powstają produkty, zanim trafią do sklepu. Pracuje w nim Claude Code jako kierownik produkcji. Zasady, których się trzyma, są w `CLAUDE.md` (możesz je czytać i zmieniać razem z nim).

## Pierwsze uruchomienie (raz)

1. Otwórz aplikację **Claude** na komputerze i przejdź do zakładki **Code**.
2. Rozpocznij nową sesję lokalną i wskaż folder `C:\Users\wpluc\Documents\projekty\theendlab-produkty`.
3. Przy pierwszym otwarciu Claude Code zapyta, czy ufasz temu folderowi. Zaakceptuj. Dopiero wtedy działa podgląd repo sklepu (tylko do odczytu) i zakazy z `.claude/settings.json`.
4. Wklej pierwsze polecenie:

```
Przeczytaj CLAUDE.md i README.md. Skopiuj całą zawartość folderu konfiguracja-claude do folderu .claude (zachowaj podfoldery), a potem usuń folder konfiguracja-claude. Zainicjuj repozytorium git w tym folderze i zrób pierwszy commit (z pominięciem tego, co jest w .gitignore). Potem poprowadź mnie krok po kroku przez założenie prywatnego repo theendlab-produkty na GitHubie i wypchnięcie go.
```

Claude Code poprosi o zgodę na zapis w `.claude`: to normalne, bo ten folder jest chroniony. Zgódź się.

5. Zamknij sesję i otwórz nową w tym samym folderze (dopiero wtedy Claude Code wczyta komendy i ustawienia). Wpisz `/status`.

Jeśli coś na ekranie wygląda inaczej niż tu, zrób zrzut ekranu i zapytaj Claude w tej samej zakładce.

## Codzienna praca (2–3 h)

1. `/status 2h`: co czeka na Ciebie i plan na dziś (2 minuty)
2. Odpowiadasz na pytania z kart (wystarczy „ok” przy propozycji)
3. Praca przy maszynach z gotowych plików: cięcie, druk, składanie, zdjęcia
4. `/prototyp-uwagi P-004 wpust za ciasny o pół milimetra` po każdym prototypie
5. `/paczka` na koniec dnia: agent przygotowuje kolejną porcję

Nowy pomysł: wrzuć pliki do `skrzynka/` i napisz `/nowy-produkt <opis>`.

## Gdzie co jest

| Folder lub plik | Co tam jest |
| --- | --- |
| `kolejka.md` | wszystkie produkty i ich statusy |
| `produkty/P-NNN-…/karta.md` | wszystko o jednym produkcie, w tym pytania do Ciebie |
| `skrzynka/` | Twoje wrzutki |
| `kalibracja.json` | ustawienia maszyn i materiałów |
| `inwentarz-starych-projektow.md` | przegląd starych projektów |
| `eksport/` | paczki dla sklepu z instrukcją importu |
| `stare projekty/` | Twoje oryginały, agent ich nie zmienia |

## Bezpieczeństwo

- Agent nie może zmieniać repo sklepu ani starych projektów (zakaz w `.claude/settings.json`).
- Do sklepu nic nie trafia bez Ciebie: import robisz Ty, z podglądem (dry-run).
- Na maszyny nic nie idzie automatycznie: zawsze otwierasz plik w programie maszyny i sam klikasz start.
