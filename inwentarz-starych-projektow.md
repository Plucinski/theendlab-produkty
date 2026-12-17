# Inwentarz starych projektów

Przegląd folderu `stare projekty/` z 2026-12-17: 679 plików, 457 MB, głównie CorelDRAW (`.cdr`, 251 szt.), DXF (160), JPG (162), SVG (45). Folder jest tylko do odczytu i poza gitem.

Pliki `.cdr` są dla agenta nieczytelne. Projekt, który mamy kontynuować, trzeba wyeksportować do SVG lub DXF (skala 1:1, mm) i wrzucić do `skrzynka/`.

Decyzje zapadają partiami po 5 komendą `/rozgrzebane`. Kolumna „Rekomendacja” to propozycja agenta, nie decyzja.

## Własne projekty: kandydaci na produkty

| Grupa | Ścieżka | Stan plików | Rekomendacja | Uwagi | Decyzja |
| --- | --- | --- | --- | --- | --- |
| System murów miasta-twierdzy: mur 12,5 i 25 cm, mur z wybiegiem, brama, wieża, wieża przy bramie, łuki | `ploter co2/MT/` | DXF + CDR, wymiary czytelne (mur 180 mm wys., 80 mm gł., moduł 125 mm) | **kończymy jako rodzina** | największy gotowy zasób; nazwa wyłącznie generyczna; `wieza sarumana/` to kopia `MT/wieza/` (te same pliki) | |
| Balista | `ploter co2/projekty moje rozne/balista/` | SVG + CDR, „gotowy projekt” | kończymy | szybki produkt, nazwa generyczna | |
| Pudełko z klapą (otwieranie górne) | `…/boxy/box otwierani gorne/` | DXF + CDR | kończymy (baza dla P-003) | | |
| Pudełko z otwieraniem bocznym | `…/boxy/box otwarcie boczne/` | DXF + CDR | do decyzji | | |
| Pudełka 30 × 20 (na magnesy, z gąbką) | `…/boxy/pudełko 30 x 20 …/` | tylko CDR | do decyzji | organizer transportowy | |
| Pudełka na duże modele (smok, latająca bestia, słoń bojowy) | `…/boxy/balrog`, `nazgul`, `słoń` | DXF + CDR, jest instrukcja PDF | do decyzji | jako generyczne „pudełko transportowe na duży model”; grawery z postaciami odpadają | |
| Stojak na farby | `…/boxy/Stojak  na  farbki/` | CDR | do decyzji | akcesorium dla każdego gracza, bez ryzyka nazw | |
| Insert do gry planszowej | `…/boxy/twilight imperium/` | CDR + XLSX | do inspiracji | produkt pod cudzą grę: ta sama zasada Q-14 | |
| Podstawka na 8 modeli 25 mm, podstawki 60 mm | `…/projekty moje rozne/` | CDR | kończymy | proste akcesoria do tacek ruchu | |
| Podstawki z deskami (pomosty) | `…/podstawki lotr/` | CDR + zdjęcia + parametry lasera | do decyzji | nazwa generyczna „deski pomostu” | |
| Znaczniki zasięgu, kółka-znaczniki, strefa kontroli | `…/lotr dodatki/`, `control zone.cdr` | CDR | kończymy (żetony i miarki) | | |
| Chata stepowa | `…/chata rohanska/` | CDR + SVG głowy konia | do decyzji | motyw i nazwa muszą być generyczne | |
| Rydwan, akcesoria do rydwanu, podstawka pod smoka | `…/lotr dodatki/`, `zabawki do rydwanu.cdr` | CDR | do decyzji | nazwy generyczne | |
| Planszetki bohaterów | `…/planszetki/` | CDR | do decyzji | pliki z imionami postaci: tylko wersja bez imion i grafik postaci | |
| Wkład do torby transportowej | `torba/` | DXF + SVG + zdjęcia | do decyzji | gotowy, sprawdzony projekt | |
| Żetony 25 mm, pojemnik na żetony 25 mm, miarka calowa | `druki 3d/` | 3MF | używamy w P-001, P-003, P-005 | nazwa i motyw jednej z frakcji w pliku żetonów odpadają | |
| Avenger | `ploter co2/avenger/` | CDR + SVG + zdjęcia | do sprawdzenia | nie wiem, co to jest; jeśli to postać lub pojazd z cudzej marki, odpada | |

## Materiały obce: nie używamy w produktach

| Ścieżka | Co to jest | Zasada |
| --- | --- | --- |
| `ploter co2/projekty z neta/` | pobrane projekty (pudełka, Big Ben, zamek, młyn, skarbonka) | cudza własność; `Sewing_craft_or_shop_expanding_box` ma licencję CC BY 3.0 (wolno sprzedawać z podaniem autora), reszta bez licencji: nie sprzedajemy |
| `ploter co2/MT/PDFy od zoltana/` | szablon blanków bastionu od innej osoby | tylko inspiracja |
| `ploter co2/rozne grafiki lotrowe/` | grafiki postaci i symboli z uniwersów gier i filmów | nie trafiają na produkty (znaki towarowe i prawa autorskie) |
| `TEL/jak malować ogien.jpg`, `TEL/flaga en.jpg` | materiały pomocnicze | nie dotyczy |

## Zasoby marki

| Ścieżka | Co to jest | Co robimy |
| --- | --- | --- |
| `TEL/logo the end lab.svg`, `TEL/logo the end lab 2 SVG.svg`, `TEL/logo/logo svg.svg` | logo The End Lab w SVG | skopiowane do `marka/` |
| `TEL/logo/*.cdr`, `TEL/the end lab CDR.cdr` | źródła logo w CorelDRAW | zostają w starych projektach |

## Dane techniczne znalezione przy okazji

- `ploter co2/projekty moje rozne/podstawki lotr/parametry.txt`: ustawienia lasera (sęki 25/7, deski 20/30, cięcie 8/60, prędkość/moc). Przepisane do `kalibracja.json`; materiał do potwierdzenia.
