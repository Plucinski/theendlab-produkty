# Narzędzia

Skrypty warsztatu (Python). Plan:

| Narzędzie | Faza | Do czego |
| --- | --- | --- |
| `zdjecia` | 1 | zdjęcie z telefonu → karta firmowa 2000 × 2000 + wersja na białym tle |
| `eksport_csv` | 1 | wiersze CSV w formacie importera sklepu + kontrola znaków |
| `cena` | 1 | cena ze wzoru `cennik.json` sklepu |
| `grzebien` | 2 | grzebień testowy do kalibracji kerfu i luzu wpustów |
| `zetony.py` | 2, gotowy | żetony ø25 z napisem + pudełko z wsuwaną pokrywą (3MF, parametry w `--help`) |
| `miarki.py` | 2, gotowy | miarka przegubowa, osie co 25,4 mm; tryb `--test` robi paski próbne luzu (3MF) |
| `siatka3d.py` | 2, gotowy | wspólna biblioteka: wyciąganie kształtów w bryły, kontrola szczelności, zapis 3MF |
| `arkusz` | 2 | rozkład części na arkuszu 290 × 410 mm, długość cięcia do wyceny |
| `uv` | 3 | pliki `uv-kolor.png` i `uv-faktura.png` z konturów części |
| `render` | 4 | składanie modelu i rendery w Blenderze |

Środowisko Pythona: `narzedzia/.venv` (poza gitem). Odtworzenie: `python -m venv narzedzia/.venv`, potem `narzedzia/.venv/Scripts/pip install -r narzedzia/requirements.txt`. Python 3.12 zainstalowany 2026-12-17 przez winget (dla użytkownika).

Zasada skryptów 3D: luzów (zawias, pasowanie) nie ma w kodzie. Brak wartości w `kalibracja.json` i brak `--luz` = skrypt odmawia pracy.
