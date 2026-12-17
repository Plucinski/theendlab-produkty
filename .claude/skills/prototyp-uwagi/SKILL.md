---
name: prototyp-uwagi
description: Zapisuje wnioski Właściciela po wycięciu lub wydrukowaniu prototypu i poprawia kalibrację albo projekt, żeby błąd nie wrócił. Użyj, gdy Właściciel mówi, co nie pasowało w prototypie.
argument-hint: <P-NNN> <co nie pasowało>
---

Uwagi do prototypu: $ARGUMENTS

1. Znajdź kartę produktu. Zapisz uwagi dosłownie w sekcji „Historia” z datą.
2. Każdą uwagę zaklasyfikuj:
   - **kalibracja** (dotyczy wszystkich produktów: kerf, luz wpustu, przesunięcie nadruku, luz zawiasu) → zmiana w `kalibracja.json` z wpisem w `historia` (stara wartość → nowa, data, produkt, który to wykazał);
   - **projekt** (dotyczy tego produktu lub rodziny) → poprawka w plikach produktu albo w generatorze w `rodziny/`;
   - **pomysł** na później → do sekcji „Pomysły” w karcie.
3. Jeśli liczbowej wartości nie da się wywnioskować z uwagi (np. „za ciasno”), zaproponuj konkretną zmianę (np. luz +0,05 mm) i zapytaj, zanim zapiszesz.
4. Pokaż, które inne produkty w toku zmiana kalibracji obejmie.
5. Status: zostaje `prototyp` (gdy potrzebny kolejny prototyp) albo przechodzi na `zdjęcie` (gdy Właściciel powiedział, że jest dobrze).
6. Commit: `P-NNN: uwagi z prototypu`.
