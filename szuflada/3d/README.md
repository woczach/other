# Podnoszona podstawa klawiatury — wersja centralna z tarczą indeksującą

Model FreeCAD 1.1 pod druk na **Bambu A1 mini (180 × 180 × 180)**.
Mechanizm wisi pod blatem; do wspornika przykręcasz **własną deskę** —
4 otwory Ø5,5.

```
3d/
  podnosnik_klawiatury.FCStd   model (złożenie + arkusz Parametry)
  buduj.py                     generator (odtwarza wszystko od zera)
  parametry3d.py               wszystkie wymiary
  obliczenia3d.py              kinematyka, siły, krok
  sprawdz.py                   kolizje + mieszczenie w 180 mm
  podglad.py, kinematyka.png   podglądy
  ramie_wymiary.png            rysunek ramienia (widoki + przekrój)
  eksport/                     STEP złożenia + STEP/STL części
```

## 1. Konstrukcja

- **2 ramiona** (tylne i przednie), oba w osi Y = 0 — jedno ogniwo na ramię.
- Profil **pełny, zaokrąglony 120 × 35 mm** (R9), tuleja **Ø35** na łożyska
  (zlicowana z wysokością belki, więc belka przechodzi gładko w okrągłe końce).
- W belce **3 otwory odchudzające przez wysokość** (stadium 26 × 60) — 19% mniej
  materiału, widoczne z góry i od dołu.
- **Blokada: tarcza indeksująca na ramieniu B** + bolec w ramie.
  Tarcza ma 8 otworów Ø6 na R60; bolec Ø6 wchodzi w nie z boku.
  **Bez dźwigni, korbowodu i listwy** — mniej części, blokada bezpośrednia.
- Łożyska **6801-2RS 12×21×5**: 8 szt. (po 2 na każdy czop) + **2 zapasowe**.

### Dlaczego tarcza, a nie listwa

Poprzednia wersja miała dźwignię + korbowód + listwę. Tarcza na ramieniu robi
to samo prościej: ramię obraca się wokół czopa, a rząd otworów na łuku (R60)
przesuwa się pod nieruchomym bolcem w ramie. Blokada jest **bezpośrednia**
(bolec → tarcza → ramię), więc nie ma luzów ani wodzika.

## 2. Geometria

| | |
|---|---|
| A / B | (0, −70) / (135, −70) |
| L | 122 mm |
| kąt | 26° … 74° |
| skok pionowy | **64 mm** |
| wysuw | **76 mm** |
| blat (z deską 18 mm) | **35 → 99 mm pod spodem blatu** |
| pozycje | **8** (co 6,86°) |
| krok | **12,7 mm (góra) … 3,2 mm (dół)**, średnio 9,1 |
| siła na bolcu | **73 N / 274 N** (ręce 150 N) |
| bolec Ø6 | ścinanie 4,8 MPa |

## 3. Części do druku

| część | szt. | gabaryt [mm] | orientacja | objętość |
|---|---|---|---|---|
| `Ramie_A/B` | 2 | 157 × 160 × 35 | **na płasko najszerszą ścianą** (Y pionowo) | 505 cm³ |
| `Rama` | 1 | 165 × 176 × 87 | na płasko ścianą | 341 cm³ |
| `Wspornik` | 1 | 175 × 176 × 110 | na płasko ścianą | 211 cm³ |
| `Plyta_deski` | 1 | 68 × 176 × 6 | płasko | 71 cm³ |
| `Tarcza` | 1 | 98 × 14 × 95 | płasko | 51 cm³ |
| `Bolec` | 1 | Ø6 × 42 + uchwyt | — (stal) | — |

Razem ok. **1,7 dm³** bryły — przy 3 ściankach i 15–20% wypełnienia
**~0,4–0,5 kg** filamentu. Ramiona to 2/3 masy — drukuj je w pionie tuleją
do góry (kieszenie łożysk pionowe, otwory odchudzające to pionowe tunele,
zero podpór).

**Tarcza:** drukuj płasko. Otwory Ø6 są przelotowe przez 14 mm — czyste.

## 4. Montaż

1. **Rama** do spodu blatu — 6 wkrętów; tylna oś ~250 mm od krawędzi stołu.
2. **Łożyska wklej** w kieszenie ramion (Ø21,15) na **Loctite 638 / epoxy** —
   tuleja ma teraz **Ø35**, więc ścianka za kieszenią to **6,9 mm**; nie wciskaj
   łożyska na siłę, bo pierścień pęknie.
3. **Ramiona** na sworzniach Ø12: sworzeń przez ścianę ramy, łożysko, tuleję
   ramienia, drugie łożysko i drugą ścianę.
4. **Wspornik** na końcach ramion + `Plyta_deski` (2× M6) + Twoja deska (4× M5).
5. **Tarcza** na tulei ramienia B (od strony +Y): nasuń i dokręć **2 wkręty
   dociskowe M5** w pierścieniu. Ustaw tak, żeby przy złożeniu bolec trafiał
   w skrajny otwór.
6. **Bolec** w tulei ramy (sprężyna dociska, uchwyt wyciąga).

### Blokada — obsługa

- Podnosisz deskę ręką → tarcza obraca się razem z ramieniem.
- Puszczasz bolec — sprężyna wsuwa go w najbliższy otwór → **zablokowane**.
- Opuszczasz: ciągniesz bolec na zewnątrz (~15 mm), ustawiasz, puszczasz.

## 5. Edycja

Wszystko w `parametry3d.py`, potem:

```bash
freecadcmd buduj.py
python3 obliczenia3d.py
python3 sprawdz.py
```

## 6. Sprawdzone

- **0 kolizji** w pozycji montażowej i przy 26° / 74° (ramiona i tarcza).
- Wszystkie części ≤ 180 mm.
- `podglad.png` — render; `kinematyka.png` — tarcza i bolec w 3 położeniach.

## 7. BOM

| element | ilość |
|---|---|
| Łożysko 6801-2RS | 8 (+2 zapas) |
| Sworzeń Ø12 × 176 + nakrętki | 4 |
| Wkręt dociskowy M5 (tarcza) | 2 |
| Bolec Ø6 + sprężyna + uchwyt | 1 |
| Śruba M6×20 (płyta ↔ wspornik) | 2 |
| Śruba M5 (deska ↔ płyta) | 4 |
| Wkręt do drewna 4×30 | 6 |
